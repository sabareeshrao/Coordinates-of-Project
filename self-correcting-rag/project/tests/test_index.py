"""Test cache and retrieval with deterministic local fake embeddings."""
from reportlab.pdfgen import canvas
from langchain_core.embeddings import Embeddings
from config import Config
from vectorstore import open_index, retrieve


class FakeEmbedding(Embeddings):
    def embed_documents(self,texts):
        return [self.embed_query(t) for t in texts]
    def embed_query(self,text):
        return [1.0, float("risk" in text.lower()), 0.5]


def test_cache(tmp_path):
    data=tmp_path/"data"
    data.mkdir()
    c=canvas.Canvas(str(data/"sample.pdf"))
    c.drawString(20,700,"Risk management information for this test.")
    c.showPage()
    c.save()
    cfg=Config(data=data,indexes=tmp_path/"index")
    store=open_index(cfg,FakeEmbedding(),digest="test")
    assert len(store.store)==1
    loaded=open_index(cfg,FakeEmbedding(),digest="test")
    assert retrieve(loaded,"risk")[0]["page"]==1
