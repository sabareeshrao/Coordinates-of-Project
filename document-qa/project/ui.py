"""Streamlit client for the document Q&A API."""
import os
import httpx
import streamlit as st


def main():
    st.set_page_config(page_title="Document Q&A")
    st.title("Document Q&A")
    st.caption("Hybrid retrieval · reranking · page citations")
    question=st.text_area("Ask a question about the indexed documents",max_chars=2000)
    if st.button("Ask",disabled=not question.strip()):
        try:
            with st.spinner("Retrieving evidence and generating an answer"):
                response=httpx.post(os.getenv("API_URL","http://localhost:8000")+"/ask",json={"question":question},timeout=120)
                response.raise_for_status()
                result=response.json()
            st.markdown(result["answer"])
            st.caption(f"Latency: {result['latency_ms']:.0f} ms")
            for c in result["citations"]:
                with st.expander(f"{c['file']} · PDF page {c['page']}"):
                    st.text(c["snippet"])
        except httpx.HTTPError:
            st.error("API unavailable. Check configuration and the index.")


if __name__=="__main__":
    main()
