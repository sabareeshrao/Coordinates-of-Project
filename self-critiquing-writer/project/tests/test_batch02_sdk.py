"""Actual locked SDK wire paths, with dummy credentials and no remote connection."""
import json
import httpx
import pytest
import requests
from technical_writer.contracts import Units
from technical_writer.providers import ProviderGateway, SearchRequest, _OpenAIModels, _TavilySearch
from technical_writer.budget import ModelSpec
from technical_writer.prompts import RoleRequest
from technical_writer.fixtures import model_fixture
from technical_writer.registry import load_pinned_registry

@pytest.fixture
def actor():
    t=load_pinned_registry()["T01"];g=ProviderGateway.offline(t)
    s=g.search(SearchRequest(task=t,query="vector indexes",round=0))
    return RoleRequest(task=t,role="actor",round=0,evidence=s.records)

@pytest.mark.parametrize("variant",["valid","wrong_model","missing_usage","malformed_args","wrong_tool","truncated"])
def test_real_langchain_openai_wire(actor,variant):
    spec=ModelSpec(role="actor",model="gpt-fixture-2026-01-01",max_input_tokens=12000,max_output_tokens=500)
    payload=model_fixture(actor); captured=[]
    def handler(request):
        captured.append(json.loads(request.content))
        assert str(request.url)=="https://api.openai.com/v1/chat/completions"
        assert request.headers["authorization"]=="Bearer dummy-not-a-real-key"
        response={"id":"chatcmpl-fixture","object":"chat.completion","created":1,"model":spec.model if variant!="wrong_model" else "gpt-other",
            "choices":[{"index":0,"message":{"role":"assistant","content":None,"tool_calls":[{"id":"call_demo","type":"function",
                "function":{"name":"DraftWire" if variant!="wrong_tool" else "UnapprovedTool","arguments":json.dumps(payload) if variant!="malformed_args" else "{"}}]},
                "finish_reason":"tool_calls" if variant!="truncated" else "length"}]}
        if variant!="missing_usage":response["usage"]={"prompt_tokens":120,"completion_tokens":30,"total_tokens":150}
        return httpx.Response(200,json=response)
    adapter=_OpenAIModels("dummy-not-a-real-key",http_transport=httpx.MockTransport(handler))
    result=adapter.complete(actor,spec,5)
    assert len(captured)==1
    assert captured[0]["max_completion_tokens"]==500 and captured[0]["temperature"]==0
    assert captured[0]["tools"][0]["function"]["strict"] is True
    assert captured[0]["tool_choice"]["function"]["name"]=="DraftWire"
    if variant=="valid":
        assert result.payload==payload and result.usage==Units(input_tokens=120,output_tokens=30)
    elif variant=="wrong_model":
        assert result.payload is None and result.usage is None
    elif variant=="missing_usage":
        assert result.usage is None
    else:
        assert result.payload is None and result.usage==Units(input_tokens=120,output_tokens=30)

def test_real_tavily_sdk_wire_and_redirect_control(monkeypatch,actor):
    captures=[]
    def post(self,url,**kwargs):
        assert url=="https://api.tavily.com/search"
        assert self.trust_env is False
        assert self.headers["Authorization"]=="Bearer dummy-tavily-not-real"
        assert kwargs["allow_redirects"] is False and kwargs["stream"] is True
        captures.append(json.loads(kwargs["data"]))
        r=requests.Response();r.status_code=200
        r._content=json.dumps({"results":[],"usage":{"credits":1}}).encode();r._content_consumed=True
        return r
    monkeypatch.setattr(requests.Session,"post",post)
    adapter=_TavilySearch("dummy-tavily-not-real")
    req=SearchRequest(task=actor.task,query="vector indexes",round=0,max_results=2)
    result=adapter.search(req,4)
    assert len(captures)==1 and result.usage==Units(search_credits=1)
    query=captures[0];assert query["search_depth"]=="basic" and query["auto_parameters"] is False
    assert query["include_domains_mode"]=="restrict" and query["include_domains"]==list(actor.task.allowed_domains)
    assert query["include_usage"] is True and query["max_results"]==2
    assert query["include_answer"] is False and query["include_raw_content"] is False and query["cache_fallback"] is False
