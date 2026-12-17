"""Smoke actual locked API availability without creating provider clients."""

import importlib.metadata
from io import BytesIO
from typing import TypedDict

import pytest


@pytest.mark.parametrize("package", [
    "langgraph", "langchain", "langchain-openai", "tavily-python", "pydantic",
    "matplotlib", "python-dotenv", "streamlit",
])
def test_stack_installed(package):
    assert importlib.metadata.version(package)


def test_actual_langgraph_compile_and_conditional_routing():
    from langgraph.graph import END, START, StateGraph

    class State(TypedDict):
        value: int

    def increment(state: State):
        return {"value": state["value"] + 1}

    graph = StateGraph(State)
    graph.add_node("increment", increment)
    graph.add_edge(START, "increment")
    graph.add_conditional_edges("increment", lambda state: "again" if state["value"] < 2 else "done",
                                {"again": "increment", "done": END})
    run = graph.compile()
    assert run.invoke({"value": 0})["value"] == 2
    assert run.invoke({"value": 3})["value"] == 4


def test_provider_interfaces_import_without_clients():
    from langchain_openai import ChatOpenAI, OpenAIEmbeddings
    from langgraph.store.memory import InMemoryStore
    from tavily import TavilyClient
    from dotenv import load_dotenv
    import streamlit

    assert callable(ChatOpenAI.with_structured_output)
    assert callable(OpenAIEmbeddings.embed_documents)
    assert callable(InMemoryStore.search)
    assert callable(TavilyClient.search)
    assert callable(load_dotenv) and callable(streamlit.write)


def test_matplotlib_offline_render():
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure

    fig = Figure()
    canvas = FigureCanvasAgg(fig)
    fig.add_subplot(111).plot([0, 1], [0, 1])
    output = BytesIO()
    canvas.print_png(output)
    assert output.getvalue().startswith(b"\x89PNG\r\n\x1a\n")
