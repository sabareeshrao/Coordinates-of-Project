"""Streamlit front end; calls only the authenticated natural-language endpoint."""

import base64
import streamlit as st

from api_models import QueryResponse
from result_frame import display_frame, to_result_frame
from ui_client import ApiClientError, call_query

DEMO_QUESTION = "Which 5 genres made the most revenue in the most recent year in the data, and how does that compare with the year before?"


def show_response(response: QueryResponse) -> None:
    attempts, latency = st.columns(2)
    attempts.metric("Generation attempts", response.attempts)
    latency.metric("Server latency", f"{response.latency_ms / 1000:.2f} s")
    if response.status == "clarification_required":
        st.warning("Clarification needed")
        st.text(response.clarification)
        st.caption("Edit the question above to include the requested metric or date window, then submit again.")
        return
    if response.status == "refused":
        st.warning(response.refusal.message)
        return
    if response.status == "error":
        st.error(response.error.message)
        return
    st.subheader("Answer")
    st.text(response.answer)
    if response.assumptions:
        with st.expander("Metric and date definitions supplied to the generator"):
            for note in response.assumptions:
                st.text(note)
    st.subheader("Result")
    st.caption(f"{len(response.rows)} rows returned · Maximum {response.row_cap} rows")
    if response.truncated:
        st.warning("The row cap was reached; additional rows may exist.")
    result = to_result_frame({"columns": response.columns, "rows": response.rows, "truncated": response.truncated})
    st.dataframe(display_frame(result), hide_index=True, width="stretch")
    if response.chart:
        st.subheader("Chart")
        st.image(base64.b64decode(response.chart.image_png_base64, validate=True), width="stretch")
    with st.expander("Validated SQL"):
        st.code(response.sql, language="sql")


def main():
    st.set_page_config(page_title="Chinook Analytics", page_icon="📊", layout="wide")
    st.title("Chinook Analytics")
    st.caption("Ask questions about the music-store sample database. Queries are validated and read-only.")
    with st.form("analytics_query"):
        question = st.text_area("Analytics question", value=DEMO_QUESTION, max_chars=4000, height=104)
        api_key = st.text_input("Analytics API key", type="password", max_chars=4096, help="The local API key configured by the operator.")
        submitted = st.form_submit_button("Run query", type="primary")
    if submitted:
        st.session_state.pop("analytics_response", None)
        try:
            with st.spinner("Querying the verified database…"):
                st.session_state["analytics_response"] = call_query(question, api_key).model_dump()
        except ApiClientError as exc:
            st.error(str(exc))
    if "analytics_response" in st.session_state:
        try:
            show_response(QueryResponse.model_validate(st.session_state["analytics_response"]))
        except (ValueError, TypeError):
            st.session_state.pop("analytics_response", None)
            st.error("The saved response could not be displayed safely.")


if __name__ == "__main__":
    main()
