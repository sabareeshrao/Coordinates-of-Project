"""Credential-free component checks."""
from pathlib import Path
from types import SimpleNamespace
from reportlab.pdfgen import canvas
from fastapi.testclient import TestClient
from llama_index.core.schema import TextNode,NodeWithScore
from schemas import Draft,Claim,REFUSAL,Answer
from ingest import strip_repeated_edges,load_pages,chunk_pages
from dataset import load_questions
from answer import QA,render
from experiments import calibrate,hit_rate
from api import create_app
from summarize import avg,percentile


def test_dataset():
    rows=load_questions(Path("evals/qa.jsonl"))
    assert len(rows)==30


def test_ingestion(tmp_path):
    p=tmp_path/"sample.pdf"
    c=canvas.Canvas(str(p))
    for i in range(4):
        c.drawString(50,800,"Repeated header")
        c.drawString(50,750,f"Unique page content number {i}, with enough words for extraction.")
        c.drawString(50,50,"Repeated footer")
        c.showPage()
    c.save()
    pages,skipped=load_pages(tmp_path)
    assert len(pages)==4 and not skipped
    assert "Repeated header" not in pages[0].text
    nodes=chunk_pages(pages,256)
    assert {n.metadata["page"] for n in nodes}=={1,2,3,4}
    assert len({n.node_id for n in nodes})==len(nodes)


def test_header_cleanup():
    pages=["Shared header\nBody "+str(i)+"\nShared footer" for i in range(5)]
    assert strip_repeated_edges(pages)==["Body "+str(i) for i in range(5)]


def test_citations():
    evidence=[{"id":1,"file":"a.pdf","page":3,"snippet":"Actual passage"}]
    good=Draft(refused=False,claims=[Claim(text="A fact.",evidence_ids=[1])])
    text,cites=render(good,evidence)
    assert "[a.pdf p.3]" in text and cites[0].page==3
    bad=Draft(refused=False,claims=[Claim(text="A fact.",evidence_ids=[99])])
    assert render(bad,evidence)==(REFUSAL,[])


def test_refusal_before_generation():
    node=NodeWithScore(node=TextNode(text="text",metadata={"file_name":"a.pdf","page":1}),score=-2)
    retrieval=SimpleNamespace(search=lambda *args:([node],{}))
    class NoGenerate:
        def generate(self,*args):
            raise AssertionError("Must refuse without calling LLM")
    result,_=QA(retrieval,NoGenerate(),0).ask("Question")
    assert result.refused and result.metrics["cost_usd"]==0


def test_calibration():
    threshold=calibrate([(2,True),(3,True),(-2,False),(-1,False)])
    assert -1<threshold<=2


def test_api():
    class Engine:
        def ask(self,question):
            return Answer(answer=REFUSAL,citations=[],latency_ms=1,refused=True),[]
    with TestClient(create_app(Engine())) as client:
        assert client.get("/health").status_code==200
        assert client.post("/ask",json={"question":"test"}).json()["refused"]
        assert client.post("/ask",json={"question":" "}).status_code==422


def test_statistics():
    assert avg([None,2,4])==3
    assert avg([None]) is None
    assert percentile([1,2,3,4],.95)==4


def test_hit_rate():
    q=load_questions(Path("evals/qa.jsonl"))[0]
    n=NodeWithScore(node=TextNode(text="evidence",metadata={"file_name":q.file,"page":q.page}),score=1)
    assert hit_rate([n],q)==1

def test_local_qdrant_and_bm25(tmp_path):
    from llama_index.core.embeddings import MockEmbedding
    from qdrant_client import QdrantClient
    from config import Config
    from store import Store
    from retrieve import Retriever
    data=tmp_path/"data"
    data.mkdir()
    c=canvas.Canvas(str(data/"sample.pdf"))
    for line in ["Alpha quantum equipment code A123 and instructions.", "Beta network equipment code B999 and instructions."]:
        c.drawString(50,750,line)
        c.showPage()
    c.save()
    cfg=Config(data,tmp_path/"indexes","unused","mock","mock","mock",256,None)
    client=QdrantClient(path=str(tmp_path/"qdrant"), force_disable_check_same_thread=True)
    store=Store(cfg,embedding=MockEmbedding(embed_dim=8),client=client)
    index,nodes,meta=store.open(256,build=True)
    assert meta["nodes"]==2 and meta["dimension"]==8
    index,nodes,_=store.open(256)
    retrieved,_=Retriever(index,nodes,"unused").search("A123","hybrid")
    assert retrieved and any("A123" in n.node.text for n in retrieved)
    assert all(n.node.metadata["page"] in (1,2) for n in retrieved)
    client.close()
