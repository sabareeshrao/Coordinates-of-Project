"""Batch 1 installation and archive smoke checks, not application logic."""
from importlib import import_module, metadata
from io import BytesIO
import inspect
from pathlib import Path
import tomllib
from typing import TypedDict

import pytest

from verify_baseline import verify

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(autouse=True)
def no_provider_requests(monkeypatch):
    # No credentials or Python socket connections are needed for these checks.
    import socket

    def blocked(*args, **kwargs):
        raise AssertionError("Network access is not permitted in installation smoke tests")

    monkeypatch.setattr(socket.socket, "connect", blocked)
    monkeypatch.setattr(socket, "create_connection", blocked)
    for name in ("OPENAI_API_KEY", "TAVILY_API_KEY", "LANGSMITH_API_KEY", "LANGCHAIN_API_KEY"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("LANGSMITH_TRACING", "false")
    monkeypatch.setenv("LANGCHAIN_TRACING_V2", "false")


@pytest.mark.parametrize(("module", "distribution"), [
    ("langgraph.graph", "langgraph"),
    ("langchain.agents", "langchain"),
    ("langchain_openai", "langchain-openai"),
    ("openai", "openai"),
    ("pydantic", "pydantic"),
    ("yfinance", "yfinance"),
    ("pandas", "pandas"),
    ("matplotlib", "matplotlib"),
    ("tavily", "tavily-python"),
    ("jinja2", "jinja2"),
    ("dotenv", "python-dotenv"),
    ("streamlit", "streamlit"),
    ("reportlab", "reportlab"),
    ("pypdf", "pypdf"),
    ("pytest", "pytest"),
])
def test_required_imports(module, distribution):
    assert import_module(module) is not None
    assert metadata.version(distribution)


def test_supported_api_shapes():
    from langchain.agents import create_agent
    from langchain_openai import ChatOpenAI
    from tavily import TavilyClient
    import yfinance as yf

    assert {"tools", "middleware", "response_format"} <= set(inspect.signature(create_agent).parameters)
    assert "schema" in inspect.signature(ChatOpenAI.with_structured_output).parameters
    assert callable(yf.Ticker.history)
    assert "freq" in inspect.signature(yf.Ticker.get_income_stmt).parameters
    assert callable(yf.Ticker.get_info)
    assert {"query", "topic", "max_results", "timeout"} <= set(inspect.signature(TavilyClient.search).parameters)


def test_graph_library_local_smoke():
    from langgraph.graph import StateGraph, START, END

    class SmokeState(TypedDict):
        value: str

    def echo(state: SmokeState):
        return {"value": state["value"]}

    graph = StateGraph(SmokeState)
    graph.add_node("echo", echo)
    graph.add_edge(START, "echo")
    graph.add_edge("echo", END)
    assert graph.compile().invoke({"value": "environment smoke only"}) == {"value": "environment smoke only"}


def test_pdf_library_local_smoke():
    from reportlab.pdfgen import canvas
    from pypdf import PdfReader

    stream = BytesIO()
    document = canvas.Canvas(stream)
    document.drawString(40, 700, "Environment smoke only")
    document.showPage()
    document.save()
    stream.seek(0)
    assert "Environment smoke only" in PdfReader(stream).pages[0].extract_text()


def test_archive_and_offline_defaults():
    assert verify() == 6
    config = tomllib.loads((ROOT / "config/defaults.toml").read_text())
    assert config["mode"] == "offline"
    assert config["live_authorized"] is False
    assert config["public_data"] == "fictional_only"
    assert config["publish_raw_provider_payloads"] is False
    assert config["provider_trace"] is False
    env = (ROOT / ".env.example").read_text()
    assert "OPENAI_API_KEY=\n" in env
    assert "TAVILY_API_KEY=\n" in env
