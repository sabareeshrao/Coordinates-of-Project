"""Network policy: no cloud tracing, explicit web consent and a narrow query filter."""
import os
import re

from config import Config


def disable_tracing():
    # Must run before model construction. Do not set a cloud tracing endpoint.
    os.environ["LANGSMITH_TRACING"] = "false"
    os.environ["LANGCHAIN_TRACING_V2"] = "false"
    os.environ["LANGCHAIN_TRACING"] = "false"
    os.environ["STREAMLIT_BROWSER_GATHER_USAGE_STATS"] = "false"


def redact_query(question):
    text = re.sub(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b", "[redacted]", question)
    text = re.sub(r"\b\d{3}-\d{2}-\d{4}\b|\b(?:\d[ -]?){10,19}\b", "[redacted]", text)
    text = re.sub(r"(?i)\b(?:password|secret|api[_ -]?key|token)\s*[:=]\s*\S+", "[redacted]", text)
    return text


def approved_query(config: Config, question, consent):
    if not config.allow_web or not consent:
        raise PermissionError("Web access requires configuration and per-run consent")
    redacted = redact_query(question)
    # Refuse instead of transmitting a question that matched a sensitive pattern.
    if redacted != question or "[redacted]" in redacted:
        raise PermissionError("Potentially sensitive query blocked")
    return redacted[:1000]
