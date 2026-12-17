"""Provider interfaces, fail-closed admission, offline and real SDK adapters.

Live network is possible only through explicitly admitted exact operation digests.
This module is not an OS sandbox; trusted operator code must protect the process.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from datetime import date, datetime, timezone
from typing import Protocol, Callable, Literal
from pydantic import Field, model_validator
from .contracts import Contract, Task, Mode, Round, Digest, Seq, Units, digest
from .budget import BudgetError, ProviderFailure, ModelSpec, RolePlan, PriceBook, UsageLedger
from .evidence import EvidenceRegistry, GroundingError, make_evidence, validate_query
from .fixtures import search_fixture, model_fixture
from .prompts import RoleRequest, SCHEMAS, PROMPT_VERSION, convert_output, wire_schema, request_prompt_version
from .registry import load_pinned_registry
from .settings import RunSettings, preflight

class AdmissionError(RuntimeError):
    """Safe rejection before provider dispatch."""

class SearchRequest(Contract):
    task: Task
    query: str
    round: Round
    max_results: int = Field(default=5, ge=1, le=5)

class OperationApproval(Contract):
    kind: Literal["model","search","embedding"]
    request_digest: Digest

class LiveApproval(Contract):
    task_fingerprint: Digest
    role_plan_digest: Digest
    price_book_digest: Digest
    budget_digest: Digest
    approved_cost_cents: int = Field(ge=1, le=200)
    operations: Seq[OperationApproval] = Field(min_length=1, max_length=48)

    @model_validator(mode="after")
    def unique_operations(self):
        if len({(o.kind,o.request_digest) for o in self.operations})!=len(self.operations):
            raise ValueError("duplicate operation approval")
        return self

    def permits(self, kind, fingerprint):
        return any(x.kind == kind and x.request_digest == fingerprint for x in self.operations)

def model_fingerprint(request: RoleRequest, spec: ModelSpec):
    return digest({"task":request.task.fingerprint(),"role":request.role,"prompt_version":request_prompt_version(request),
                   "messages":request.messages(),"schema":wire_schema(request).model_json_schema(),
                   "spec":spec.model_dump(mode="json"),"provider":"openai-chat-completions","temperature":0,
                   "method":"function_calling","strict":True,"service_tier":"default","store":False})

def search_fingerprint(request: SearchRequest):
    return digest({"task":request.task.fingerprint(),"query":validate_query(request.query),"round":request.round,
        "max_results":request.max_results,"domains":request.task.allowed_domains,"provider":"tavily",
        "depth":"basic","topic":"general","include_usage":True,"include_answer":False,"include_raw_content":False,
        "include_images":False,"include_domains_mode":"restrict","auto_parameters":False,
        "include_favicon":False,"cache_fallback":False,"fetch_timeout":10})

@dataclass(frozen=True)
class TransportResponse:
    payload: object
    usage: Units | None

class ModelTransport(Protocol):
    def complete(self, request: RoleRequest, spec: ModelSpec, timeout: float) -> TransportResponse: ...

class SearchTransport(Protocol):
    def search(self, request: SearchRequest, timeout: float) -> TransportResponse: ...

class OfflineModels:
    def complete(self, request, spec, timeout):
        value=model_fixture(request)
        # Scripted counters are solely exercise/test values, never provider metering.
        return TransportResponse(value, Units(input_tokens=100,output_tokens=40))

class OfflineSearch:
    def search(self, request, timeout):
        return TransportResponse(search_fixture(request.task,request.query,request.max_results),Units(search_credits=1))

def _usage(raw):
    if not isinstance(raw,dict):
        return None
    i,o,t=(raw.get(k) for k in ("input_tokens","output_tokens","total_tokens"))
    if any(type(x) is not int or x<0 for x in (i,o,t)) or i+o!=t:
        return None
    return Units(input_tokens=i,output_tokens=o)

def _credits(raw):
    if not isinstance(raw,dict) or type(raw.get("credits")) is not int or raw["credits"]<1:
        return None
    return Units(search_credits=raw["credits"])

def _translate(exc):
    from openai import APIConnectionError, APITimeoutError
    import requests
    status=getattr(exc,"status_code",None)
    if status is None:
        status=getattr(getattr(exc,"response",None),"status_code",None)
    # Tavily SDK typed errors are classified without using their exception text.
    name=type(exc).__name__
    transient=isinstance(exc,(TimeoutError,APITimeoutError,APIConnectionError,requests.exceptions.Timeout,requests.exceptions.ConnectionError)) or (
        type(status) is int and (status in (408,429) or 500<=status<=599)) or name in ("RateLimitError","UsageLimitExceededError","InternalServerError")
    # Quota errors are not transient; stop rather than retrying a known exhausted quota.
    if name in ("UsageLimitExceededError","InvalidAPIKeyError","UnauthorizedError"):
        transient=False
    return ProviderFailure("provider_transient" if transient else "provider_failure",transient=transient)

class _OpenAIModels:
    """Use real locked LangChain ChatOpenAI and its strict tool schema."""

    def __init__(self, api_key: str, *, http_transport=None):
        if not api_key.strip():
            raise AdmissionError("empty_openai_key")
        self._key=api_key
        # Test-only HTTPX transport injection, not exposed via live factory.
        self._transport=http_transport

    def complete(self,request,spec,timeout):
        import httpx
        from langchain_openai import ChatOpenAI
        from langsmith import tracing_context
        schema=wire_schema(request)
        try:
            with httpx.Client(transport=self._transport,trust_env=False,follow_redirects=False,timeout=timeout) as client:
                model=ChatOpenAI(model=spec.model,api_key=self._key,base_url="https://api.openai.com/v1",
                    max_retries=0,timeout=timeout,temperature=0,max_completion_tokens=spec.max_output_tokens,
                    use_responses_api=False,streaming=False,service_tier="default",store=False,
                    cache=False,http_client=client)
                structured=model.with_structured_output(schema,method="function_calling",strict=True,include_raw=True)
                with tracing_context(enabled=False):
                    result=structured.invoke(list(request.messages()))
        except Exception as exc:
            raise _translate(exc) from None
        if not isinstance(result,dict):
            return TransportResponse(None,None)
        raw=result.get("raw")
        usage=_usage(getattr(raw,"usage_metadata",None))
        metadata=getattr(raw,"response_metadata",{})
        # Reject aliases/unexpected priced model response, refusal/truncation, invalid calls.
        if metadata.get("model_name") != spec.model or metadata.get("service_tier","default") not in ("default",None):
            # Wrong model/pricing basis: actual cost is unknown, hold reservation and halt.
            return TransportResponse(None,None)
        calls=getattr(raw,"tool_calls",None)
        if result.get("parsing_error") is not None or getattr(raw,"invalid_tool_calls",None) or getattr(raw,"content",None) not in ("",None,[]) or getattr(raw,"additional_kwargs",{}).get("refusal") or not isinstance(calls,list) or len(calls)!=1:
            return TransportResponse(None,usage)
        if metadata.get("finish_reason")!="tool_calls" or calls[0].get("name")!=schema.__name__:
            return TransportResponse(None,usage)
        # Independently validate original parsed tool arguments, not coerced values.
        payload=calls[0].get("args")
        return TransportResponse(payload,usage)

class _TavilySearch:
    """Locked SDK with explicit no-keyless endpoint, no redirects/retry/proxy."""

    def __init__(self, api_key: str, *, session_factory=None):
        if not api_key.strip():
            raise AdmissionError("empty_tavily_key")
        self._key=api_key
        self._session_factory=session_factory

    def search(self,request,timeout):
        import requests
        from tavily import TavilyClient

        class RestrictedSession(requests.Session):
            def post(self,url,**kwargs):
                if url!="https://api.tavily.com/search":
                    raise AdmissionError("unapproved_search_endpoint")
                kwargs["allow_redirects"]=False
                # Streaming + bound the decompressed HTTP body before JSON parsing.
                kwargs["stream"]=True
                response=super().post(url,**kwargs)
                try:
                    chunks=[]
                    size=0
                    for chunk in response.iter_content(chunk_size=8192):
                        size+=len(chunk)
                        if size>256_000:
                            raise ProviderFailure("search_response_too_large")
                        chunks.append(chunk)
                    response._content=b"".join(chunks)
                    response._content_consumed=True
                    return response
                finally:
                    response.close()

        try:
            with (self._session_factory() if self._session_factory else RestrictedSession()) as session:
                session.trust_env=False
                session.mount("https://",requests.adapters.HTTPAdapter(max_retries=0))
                client=TavilyClient(api_key=self._key,api_base_url="https://api.tavily.com",
                    proxies={"http":None,"https":None},session=session)
                result=client.search(query=request.query,search_depth="basic",topic="general",
                    include_domains=list(request.task.allowed_domains),include_domains_mode="restrict",
                    max_results=request.max_results,include_usage=True,include_answer=False,
                    include_raw_content=False,include_images=False,auto_parameters=False,
                    include_favicon=False,cache_fallback=False,fetch_timeout=min(10,timeout),timeout=timeout)
        except ProviderFailure:
            raise
        except Exception as exc:
            raise _translate(exc) from None
        return TransportResponse(result,_credits(result.get("usage")) if isinstance(result,dict) else None)


def convert_sources(request: SearchRequest, payload, mode):
    if not isinstance(payload,dict) or not isinstance(payload.get("results"),list) or len(payload["results"])>request.max_results:
        raise GroundingError("malformed or oversized search results")
    registry=EvidenceRegistry(request.task,"scripted_fixture" if mode=="offline" else "tavily_retrieval")
    rejected=0
    duplicate=0
    seen_sources=set()
    for row in payload["results"]:
        try:
            if not isinstance(row,dict):
                raise GroundingError("malformed search row")
            record=make_evidence(request.task,request.query,row.get("url"),row.get("title"),row.get("content"),registry.origin)
            if record.source_id in seen_sources:
                duplicate+=1
                continue
            registry.add(record)
            seen_sources.add(record.source_id)
        except (ValueError,TypeError):
            rejected+=1
    # Empty or wholly invalid results are visible and never treated as evidence.
    return SearchOutcome(records=registry.records,rejected=rejected,
        duplicates=duplicate,empty=not registry.records)

from .contracts import Evidence
class SearchOutcome(Contract):
    records: Seq[Evidence]
    rejected: int = Field(ge=0)
    duplicates: int = Field(ge=0)
    empty: bool

_GATEWAY_FACTORY=object()

class ProviderGateway:
    """One gateway per exact task/run, reusable in the future graph."""

    def __init__(self, task, settings, roles, ledger, model_transport, search_transport, approval=None, *, embedding_transport=None, _factory=None):
        if _factory is not _GATEWAY_FACTORY:
            raise AdmissionError("use_offline_or_live_factory")
        self.task=task
        self.settings=settings
        self.roles=roles
        self.ledger=ledger
        self._models=model_transport
        self._search=search_transport
        self._embeddings=embedding_transport
        self.approval=approval
        self._judge_only_digest=None
        self._evidence_registry=EvidenceRegistry(task,"scripted_fixture" if settings.mode=="offline" else "tavily_retrieval")

    @classmethod
    def offline(cls, task: Task, settings: RunSettings | None=None, *, graph_fixtures: bool=False, memory_fixtures: bool=False, experiment_fixtures: bool=False):
        settings=settings or RunSettings()
        if settings.mode!="offline":
            raise AdmissionError("offline_factory_rejects_live_mode")
        _verify_task(task)
        if experiment_fixtures and (memory_fixtures or graph_fixtures):
            raise AdmissionError("ambiguous_offline_fixture_selection")
        if experiment_fixtures:
            from .experiment_fixtures import ExperimentOfflineModels
            from .graph_fixtures import GraphOfflineSearch
            models, search = ExperimentOfflineModels(), GraphOfflineSearch()
        elif memory_fixtures:
            from .memory_fixtures import MemoryOfflineModels
            from .graph_fixtures import GraphOfflineSearch
            models, search = MemoryOfflineModels(), GraphOfflineSearch()
        elif graph_fixtures:
            from .graph_fixtures import GraphOfflineModels, GraphOfflineSearch
            models, search = GraphOfflineModels(), GraphOfflineSearch()
        else:
            models, search = OfflineModels(), OfflineSearch()
        from .embeddings import OfflineEmbeddings
        return cls(task,settings,RolePlan.offline(),UsageLedger("offline",settings.budget),models,search,
                   embedding_transport=OfflineEmbeddings(),_factory=_GATEWAY_FACTORY)

    @classmethod
    def live(cls,task,settings,roles,pricing,approval,environment):
        _verify_task(task)
        if settings.mode!="live" or settings.task_id!=task.id or settings.task_fingerprint!=task.fingerprint():
            raise AdmissionError("live_task_not_pinned")
        # Bind approval to task, prices, roles, budgets and cap. No arbitrary runtime switches.
        if (approval.task_fingerprint!=task.fingerprint() or approval.role_plan_digest!=digest(roles) or
            approval.price_book_digest!=digest(pricing) or approval.budget_digest!=digest(settings.budget) or
            approval.approved_cost_cents!=settings.approved_cost_cents or not settings.authorize_live):
            raise AdmissionError("reviewed_live_approval_mismatch")
        if any(not s.model.startswith("gpt-") for s in roles.specs):
            raise AdmissionError("unapproved_live_model_family")
        pricing.validate_current(roles,datetime.now(timezone.utc).date())
        result=preflight(settings,environment)
        if result.status!="configuration_ready":
            raise AdmissionError("live_configuration_pending")
        _assert_safe_provider_environment(environment)
        _assert_safe_provider_environment()
        from .embeddings import _OpenAIEmbeddings
        return cls(task,settings,roles,UsageLedger("live",settings.budget,cap_cents=settings.approved_cost_cents,pricing=pricing),
                   _OpenAIModels(environment["OPENAI_API_KEY"]),_TavilySearch(environment["TAVILY_API_KEY"]),approval,embedding_transport=_OpenAIEmbeddings(environment["OPENAI_API_KEY"]),_factory=_GATEWAY_FACTORY)

    @property
    def evidence_records(self):
        return self._evidence_registry.records

    def attribution(self,draft):
        return self._evidence_registry.attribution(draft)

    def _admit(self,kind,fingerprint,task):
        if task.fingerprint()!=self.task.fingerprint():
            raise AdmissionError("cross_task_request")
        if self.settings.mode=="live":
            if self.approval is None or not self.approval.permits(kind,fingerprint):
                raise AdmissionError("exact_request_not_reviewed")
            self.ledger.pricing.validate_current(self.roles,datetime.now(timezone.utc).date())
            _assert_safe_provider_environment()

    def _attempt(self,kind,role,model,fingerprint,units,invoke,validate,round=None):
        for retry in range(self.settings.budget.max_retries_per_operation+1):
            if self.settings.mode=="live":
                _assert_safe_provider_environment()
            reservation=self.ledger.reserve(kind,role,model,fingerprint,units,round)
            try:
                response=invoke(reservation.timeout)
            except ProviderFailure as exc:
                entry=self.ledger.finish(reservation,"transient_error" if exc.transient else "permanent_error",None)
                if entry.status=="deadline":
                    raise BudgetError("task_or_request_deadline") from None
                if exc.transient and retry<self.settings.budget.max_retries_per_operation:
                    continue
                raise ProviderFailure(exc.code) from None
            except Exception:
                self.ledger.finish(reservation,"permanent_error",None)
                raise ProviderFailure("provider_failure") from None
            if not isinstance(response,TransportResponse) or not isinstance(response.usage,Units) or (kind=="search" and (response.usage.input_tokens or response.usage.output_tokens or response.usage.embedding_tokens or response.usage.search_credits<1)) or (kind=="model" and (response.usage.search_credits or response.usage.embedding_tokens)) or (kind=="embedding" and (not response.usage.embedding_tokens or response.usage.input_tokens or response.usage.output_tokens or response.usage.search_credits)):
                self.ledger.finish(reservation,"unknown_usage",None)
                raise ProviderFailure("usage_missing_or_unpriced")
            try:
                data=validate(response.payload)
                status="ok"
            except Exception:
                data=None
                status="invalid_output"
            entry=self.ledger.finish(reservation,status,response.usage)
            if entry.status in ("budget_overrun","deadline"):
                raise BudgetError(entry.status)
            if status!="ok":
                raise ProviderFailure("invalid_structured_output_or_search") from None
            return data
        raise AssertionError("unreachable")

    def model(self, request: RoleRequest):
        # Verify provenance arm independently of user-constructed request.
        origin="scripted_fixture" if self.settings.mode=="offline" else "tavily_retrieval"
        if any(e.origin!=origin for e in request.evidence):
            raise AdmissionError("wrong_evidence_provenance")
        known={e.evidence_id:e for e in self._evidence_registry.records}
        if any(known.get(e.evidence_id)!=e for e in request.evidence):
            raise AdmissionError("evidence_not_retrieved_by_this_gateway")
        if request.round>self.settings.budget.max_revisions or request.max_words>self.settings.budget.max_draft_words or request.max_queries>self.settings.budget.searches_per_revision:
            raise AdmissionError("role_request_limits_exceeded")
        if request.role=="lesson_extractor" and request.task.split!="acquisition":
            raise AdmissionError("held_out_lesson_extraction_not_allowed")
        spec=self.roles.for_role(request.role)
        fingerprint=model_fingerprint(request,spec)
        if self._judge_only_digest is not None and (request.role!="judge" or fingerprint!=self._judge_only_digest):
            raise AdmissionError("judge_gateway_exact_blind_case_only")
        if request.judge_protocol=="independent_v1" and self._judge_only_digest is None:
            raise AdmissionError("independent_judge_requires_isolated_gateway")
        self._admit("model",fingerprint,request.task)
        # Conservative input reservation from UTF-8 byte bound plus schema and protocol margin.
        size=sum(len(t.encode("utf-8")) for pair in request.messages() for t in pair)+len(json.dumps(wire_schema(request).model_json_schema(),ensure_ascii=False).encode("utf-8"))+1024
        if size>spec.max_input_tokens:
            raise BudgetError("role_input_reservation_limit")
        units=Units(input_tokens=size,output_tokens=spec.max_output_tokens)
        return self._attempt("model",request.role,spec.model,fingerprint,units,
            lambda timeout:self._models.complete(request,spec,timeout),lambda payload:convert_output(request,payload))

    def embed(self, request):
        if self._judge_only_digest is not None:
            raise AdmissionError("judge_gateway_cannot_embed")
        from .embeddings import EmbeddingRequest, embedding_fingerprint, validate_batch
        request = EmbeddingRequest.model_validate(request)
        if request.spec.mode != self.settings.mode or self._embeddings is None:
            raise AdmissionError("embedding_mode_mismatch")
        if request.purpose == "lesson_rules" and self.task.split != "acquisition":
            raise AdmissionError("held_out_embedding_write_not_allowed")
        fingerprint = embedding_fingerprint(request)
        self._admit("embedding", fingerprint, request.task)
        # Byte upper-bound reservation; scripted or actual provider tokens metered.
        units = Units(embedding_tokens=sum(len(t.encode("utf-8")) for t in request.texts))
        return self._attempt("embedding", None, request.spec.model, fingerprint, units,
            lambda timeout: self._embeddings.embed(request, timeout), lambda raw: validate_batch(raw, request))

    def search(self,request:SearchRequest):
        if self._judge_only_digest is not None:
            raise AdmissionError("judge_gateway_cannot_search")
        validate_query(request.query)
        if request.round>self.settings.budget.max_revisions or request.max_results>self.settings.budget.max_results_per_search:
            raise AdmissionError("search_request_limits_exceeded")
        fingerprint=search_fingerprint(request)
        self._admit("search",fingerprint,request.task)
        outcome=self._attempt("search",None,None,fingerprint,Units(search_credits=1),
            lambda timeout:self._search.search(request,timeout),lambda payload:convert_sources(request,payload,self.settings.mode),request.round)
        # Keep first exact excerpt provenance stable across queries and record
        # newly retrieved snippets. Return the canonical registered objects.
        for record in outcome.records:
            self._evidence_registry.add(record)
        canonical={e.evidence_id:e for e in self._evidence_registry.records}
        return outcome.model_copy(update={"records":tuple(canonical[e.evidence_id] for e in outcome.records)})


def _verify_task(task):
    pinned=load_pinned_registry().get(task.id)
    if pinned is None or pinned.fingerprint()!=task.fingerprint():
        raise AdmissionError("task_does_not_match_reviewed_registry")


def _assert_safe_provider_environment(environment=None):
    import os
    env=environment if environment is not None else os.environ
    for name in ("OPENAI_BASE_URL","OPENAI_API_BASE","OPENAI_PROXY","OPENAI_ORG_ID","OPENAI_PROJECT_ID",
        "TAVILY_BASE_URL","TAVILY_HTTP_PROXY","TAVILY_HTTPS_PROXY","TAVILY_PROJECT","TAVILY_ORG_ID",
        "LANGSMITH_ENDPOINT","LANGCHAIN_ENDPOINT","LANGSMITH_API_KEY","LANGCHAIN_API_KEY"):
        if env.get(name,"").strip():
            raise AdmissionError("provider_environment_override")
    for name in ("LANGSMITH_TRACING","LANGCHAIN_TRACING_V2","LANGCHAIN_TRACING"):
        if env.get(name,"").strip().lower() not in ("","0","false","no","off"):
            raise AdmissionError("external_tracing_not_disabled")
