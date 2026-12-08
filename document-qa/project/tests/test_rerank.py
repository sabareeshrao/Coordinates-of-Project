"""Exercise the rerank and generation boundaries without downloading a model."""
from types import SimpleNamespace
from llama_index.core.schema import TextNode, NodeWithScore
from retrieve import Retriever
from answer import QA
from schemas import Draft, Claim


def test_rerank_top_five():
    nodes=[NodeWithScore(node=TextNode(id_=str(i),text=f"passage {i}",metadata={"file_name":"x.pdf","page":i+1}),score=i) for i in range(25)]
    r=Retriever.__new__(Retriever)
    r.hybrid=SimpleNamespace(retrieve=lambda _:nodes)
    class FakeReranker:
        def postprocess_nodes(self, items, query_bundle):
            assert len(items)==20
            return sorted(items,key=lambda n:n.score,reverse=True)[:5]
    r.reranker=FakeReranker()
    ranked,timing=r.search("query","hybrid_rerank")
    assert [n.score for n in ranked]==[19,18,17,16,15]
    assert timing["rerank_ms"]>=0


def test_grounded_answer():
    node=NodeWithScore(node=TextNode(text="The limit is 20.",metadata={"file_name":"x.pdf","page":3}),score=2)
    retriever=SimpleNamespace(search=lambda *args:([node],{}))
    generator=SimpleNamespace(generate=lambda *args:(Draft(refused=False,claims=[Claim(text="The limit is 20.",evidence_ids=[1])]),{"input_tokens":10,"output_tokens":5}))
    result,contexts=QA(retriever,generator,0).ask("What is the limit?")
    assert not result.refused and result.citations[0].page==3
    assert "[x.pdf p.3]" in result.answer
    assert result.metrics["input_tokens"]==10
