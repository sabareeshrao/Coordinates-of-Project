"""Local UI; explicit opt-in for external providers and web search."""
from dataclasses import replace
import streamlit as st
from config import Config
from run import execute
from vectorstore import open_index, model_digest
from ingest import corpus_identity


@st.cache_resource
def cached_index(config, identity):
    return open_index(config)


def main():
    st.set_page_config(page_title="Self-Correcting RAG")
    st.title("Self-Correcting RAG")
    cfg=Config.load()
    backend=st.selectbox("Model backend",["local","api"],index=0 if cfg.backend=="local" else 1)
    web=st.checkbox("Allow this question to be sent to web search",value=False,disabled=not cfg.allow_web)
    cfg=replace(cfg,backend=backend,allow_web=web)
    st.caption("Local privacy mode" if cfg.private else "External provider or search enabled")
    question=st.text_area("Question",max_chars=2000)
    api_consent=backend!="api" or st.checkbox("I permit sending this question and retrieved excerpts to the API provider",value=False)
    if st.button("Ask",disabled=not question.strip() or not api_consent):
        log=st.empty()
        path=[]
        def progress(event):
            path.append(event)
            log.code("\n".join(path))
        try:
            identity={**corpus_identity(cfg),"embedding_digest":model_digest(cfg)}
            result=execute(question,cfg,store=cached_index(cfg,identity),consent=web,progress=progress)
            st.markdown(result.answer)
            for source in result.citations:
                with st.expander(source["file"]+(f" p.{source['page']}" if source["page"] else "")):
                    st.text(source["snippet"])
                    if source["url"]:
                        st.text(source["url"])
            st.caption(f"{result.backend} · {result.metrics['latency_ms']:.0f} ms · {result.metrics['model_calls']} model calls")
            with st.expander("Trace and grades"):
                st.json(result.model_dump())
            st.download_button("Download result",result.model_dump_json(indent=2),"result.json")
        except Exception as exc:
            st.error("Runtime unavailable: "+type(exc).__name__)


if __name__=="__main__":
    main()
