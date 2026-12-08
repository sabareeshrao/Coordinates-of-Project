"""Streamlit interface for the local research application."""
import uuid
import streamlit as st
from settings import Settings
from services import Services
from run import checkpoint, execute


def main():
    st.set_page_config(page_title="Deep Research Agent", layout="wide")
    st.title("Deep Research Agent")
    st.caption("Parallel research • bounded reflection • verified citations")
    question = st.text_area("Research question")
    thread = st.text_input("Checkpoint thread ID (optional; enter to resume)")
    resume = st.checkbox("Resume an interrupted thread")
    if st.button("Run research", type="primary", disabled=not question.strip() and not (resume and thread)):
        if resume and not thread.strip():
            st.error("Enter the checkpoint thread ID to resume.")
            return
        tid = thread.strip() or str(uuid.uuid4())
        st.session_state.pop("research_result", None)
        st.write("Thread ID:", tid)
        log = st.empty()
        messages = []
        def progress(message):
            messages.append(message)
            log.code("\n".join(messages), language=None)
        try:
            with checkpoint("research.sqlite") as saver:
                st.session_state["research_result"] = execute(question, Services(Settings.from_env()), saver, tid, resume, progress)
        except Exception as exc:
            st.error(f"Run stopped ({type(exc).__name__}). Check local logs/configuration; resume the thread if it has a checkpoint.")
    result = st.session_state.get("research_result")
    if not result:
        return
    if result["verdict"] == "passed":
        st.markdown(result["report"])
        st.download_button("Download Markdown", result["report"], "research-report.md", "text/markdown")
    else:
        st.warning("Report withheld: citation verification did not pass.")
        st.write(result["errors"])
    with st.expander("Sources"):
        for n, source in result["sources"].items():
            st.write(f"[{n}] {source['title']}", source["url"])
            for item in source["evidence"]:
                st.text(item["snippet"])
    st.json(result["metrics"])


if __name__ == "__main__":
    main()
