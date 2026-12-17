"""Streamlit local, synthetic-only evidence review; no alternate scoring code."""
import os
import streamlit as st
import pandas as pd

from batch_pipeline import MAX_DOCUMENTS, MAX_BATCH_BYTES, MAX_BYTES, bounded_input, run_batch, InputDocument
from batch_run import demo_inputs, services
from extraction import ProviderFault
from exports import comparison_rows, comparison_csv, scorecard_markdown, scorecards_zip

st.set_page_config(page_title="Resume ↔ JD | Evidence review",page_icon="📄",layout="wide")

def uploaded_inputs(job,resumes):
    if job is None or not resumes: raise ValueError("missing_uploads")
    if len(resumes)>MAX_DOCUMENTS: raise ValueError("document_count_limit")
    if sum(f.size for f in [job,*resumes])>MAX_BATCH_BYTES: raise ValueError("aggregate_file_limit")
    def read(upload):
        if upload.size>MAX_BYTES: return InputDocument("",b"","file_too_large")
        return bounded_input(upload.name,upload.getvalue())
    return read(job),[read(f) for f in resumes]

def invalidate_review():
    """Never display results for inputs or authorization that have changed."""
    st.session_state.pop("review_batch",None)
    st.session_state.pop("inspect_review",None)

def clear():
    invalidate_review()
    st.session_state["upload_generation"]=st.session_state.get("upload_generation",0)+1

def render(batch):
    st.subheader("Evidence reviews")
    st.caption("Input order • Unknown is not zero • No hiring recommendations")
    a,b,c,d=st.columns(4)
    a.metric("Documents",len(batch.items))
    b.metric("Completed evidence reviews",sum(i.scorecard.processing.status=="completed" for i in batch.items))
    c.metric("Review required",sum(i.scorecard.processing.status=="flagged" for i in batch.items))
    d.metric("File / processing failures",sum(i.scorecard.processing.status=="failed" for i in batch.items))
    st.write(f"JD status: **{batch.job_status}** · Batch elapsed: {batch.elapsed_seconds:.2f} s")
    if batch.job_flags: st.warning("JD notices: "+", ".join(batch.job_flags))
    if batch.rate_limit_observed: st.warning("Provider rate limit observed. New requests stopped; already admitted calls could finish.")
    if batch.cancelled: st.warning("Review cancelled. Unfinished assessments were withheld.")
    rows=comparison_rows(batch)
    columns=["Review ID","Synthetic source","Status","Observed must-have","Unknown must-have","Evidence score",
             "Extraction attempts","Validation retries","Service calls","Estimated USD"]
    event=st.dataframe(pd.DataFrame(rows)[columns],hide_index=True,width="stretch",
                 key=f"comparison_{st.session_state.get('review_generation',0)}",on_select="rerun",selection_mode="single-row",
                 column_config={"Evidence score":st.column_config.NumberColumn(format="%.4f",help="Illustrative evidence coverage; not suitability")})
    st.caption("Blank score or cost = unknown/unavailable. Select a table row or use the document selector (clear the row selection to use the selector).")
    selected_rows=event.selection.rows
    selected=st.selectbox("Inspect document",options=[i.review_id for i in batch.items],key="inspect_review",disabled=bool(selected_rows))
    if selected_rows and 0<=selected_rows[0]<len(batch.items):
        selected=batch.items[selected_rows[0]].review_id
    item=next(i for i in batch.items if i.review_id==selected)
    cols=st.columns(3)
    cols[0].download_button("Comparison CSV",comparison_csv(batch),file_name="comparison.csv",mime="text/csv",width="stretch",on_click="ignore")
    cols[1].download_button("All scorecards (ZIP)",scorecards_zip(batch),file_name="scorecards.zip",mime="application/zip",width="stretch",on_click="ignore")
    cols[2].download_button("Selected Markdown",scorecard_markdown(item,batch),file_name=item.review_id+".md",mime="text/markdown",width="stretch",on_click="ignore")
    st.divider()
    st.markdown(scorecard_markdown(item,batch),unsafe_allow_html=False)

st.title("Resume ↔ Job Description Matcher")
st.write("Review documented technical evidence against a job description. For individual self-assessment and synthetic development review—not employment decisions.")
with st.container(border=True):
    st.subheader("Review setup")
    mode=st.radio("Review mode",["Single-candidate self-assessment","Synthetic comparison"],horizontal=True,index=1,on_change=invalidate_review)
    source=st.radio("Source",["Built-in synthetic demo","Local uploads"],horizontal=True,on_change=invalidate_review)
    single=mode.startswith("Single")
    generation=st.session_state.get("upload_generation",0)
    live=False
    if source=="Local uploads":
        st.info("Only exact registered synthetic fixtures can reach extraction or scoring services. Private, altered or unsupported documents remain local and review-required. File picker names are local to this session and never exported.")
        job_upload=st.file_uploader("Job description",type=["pdf","docx","txt"],key=f"jd_{generation}",on_change=invalidate_review)
        resume_upload=st.file_uploader("Resume(s)",type=["pdf","docx","txt"],accept_multiple_files=not single,key=f"resumes_{generation}_{single}",on_change=invalidate_review)
        st.caption("PDF, DOCX, TXT · 8 MB per file · 50 resumes / 64 MB aggregate; safe local inspection only for unregistered files.")
        if os.environ.get("OPENAI_API_KEY"):
            live=st.checkbox("Authorize live provider calls on exact shipped synthetic fixtures",value=False,on_change=invalidate_review)
            st.caption("Provider key stays in the server process. Live costs are unknown unless actual usage and pricing are available.")
        else: st.caption("Offline synthetic service; live provider not configured.")
    else:
        st.caption("Offline demo: actual file parsing, scripted structured extraction and rubric. Includes deliberate retry, unknown evidence and file/layout flags in comparison mode.")
    buttons=st.columns([2,1])
    run=buttons[0].button("Run evidence review",type="primary",width="stretch")
    buttons[1].button("Clear review",on_click=clear,width="stretch")
    if run:
        st.session_state.pop("review_batch",None)
        st.session_state.pop("inspect_review",None)
        st.session_state["review_generation"]=st.session_state.get("review_generation",0)+1
        try:
            if source=="Built-in synthetic demo":
                jd,docs=demo_inputs(single)
            else:
                resumes=([resume_upload] if resume_upload else []) if single else resume_upload
                jd,docs=uploaded_inputs(job_upload,resumes)
            with st.spinner("Parsing, checking source evidence and assembling reviews…"):
                ex,rubric,price=services(live,exercise_retry=source=="Built-in synthetic demo")
                st.session_state["review_batch"]=run_batch(jd,docs,ex,rubric,price=price)
        except (ValueError,ProviderFault,OSError,StopIteration):
            st.error("Review could not start. Check the JD, resume count, file limits, generated fixtures and authorized provider configuration.")
        except Exception:
            st.error("Review failed safely. No raw document or provider error is displayed.")
if "review_batch" in st.session_state:
    render(st.session_state["review_batch"])
