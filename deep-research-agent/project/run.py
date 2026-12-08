"""CLI and shared streaming runner; failed reports are never published."""
import argparse
import json
import os
import time
import uuid
from contextlib import contextmanager
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.checkpoint.sqlite import SqliteSaver
from settings import Settings
from services import Services
from graph import build_graph


@contextmanager
def checkpoint(path=None):
    if path:
        os.environ.setdefault("LANGGRAPH_STRICT_MSGPACK", "true")
        with SqliteSaver.from_conn_string(path) as saver:
            yield saver
    else:
        yield InMemorySaver()


def execute(question, services, saver, thread_id=None, resume=False, progress=lambda message: None):
    thread_id = thread_id or str(uuid.uuid4())
    graph = build_graph(services, saver)
    config = {"configurable": {"thread_id": thread_id}, "recursion_limit": 30, "max_concurrency": services.settings.max_concurrency}
    snapshot = graph.get_state(config)
    if resume:
        if not snapshot.values:
            raise ValueError("No checkpoint for that thread")
        if not snapshot.next:
            raise ValueError("Thread already finished; use inspect instead")
        initial = None
    else:
        if snapshot.values:
            raise ValueError("Thread already exists; use resume or a new thread")
        if not question or not question.strip():
            raise ValueError("A research question is required")
        initial = {"question": question.strip(), "findings": [], "sources": {}, "errors": [], "report": "", "verdict": "pending", "round": 0, "rewrites": 0}
    start = time.perf_counter()
    for update in graph.stream(initial, config=config, stream_mode="updates"):
        for node, value in update.items():
            if not isinstance(value, dict):
                continue
            if node == "planner":
                progress(f"Planned {len(value['sub_questions'])} sub-questions")
                for i, question in enumerate(value["sub_questions"], 1):
                    progress(f"  {i}. {question}")
            elif node == "research":
                progress(f"Research branch returned {len(value.get('findings', []))} grounded findings")
            elif node == "reflector":
                progress(f"Found {len(value.get('sub_questions', []))} gaps; " + ("searching again" if value.get("sub_questions") else "writing report"))
            elif node == "verify":
                progress("Citation verification: " + value.get("verdict", "unknown"))
            else:
                progress(node.capitalize() + " complete")
    state = graph.get_state(config).values
    metrics = {**state.get("metrics", {}), **services.usage_summary(), "latency_seconds": round(time.perf_counter() - start, 3), "resumed_partial_usage": resume}
    return {"thread_id": thread_id, "verdict": state.get("verdict"), "report": state["report"] if state.get("verdict") == "passed" else "", "sources": state.get("sources", {}), "errors": state.get("errors", []), "metrics": metrics}


def inspect(services, saver, thread_id):
    state = build_graph(services, saver).get_state({"configurable": {"thread_id": thread_id}})
    if not state.values:
        raise ValueError("Unknown thread")
    return {"thread_id": thread_id, "next": list(state.next), "verdict": state.values.get("verdict"), "metrics": state.values.get("metrics"), "report": state.values.get("report") if state.values.get("verdict") == "passed" else ""}


def main():
    parser = argparse.ArgumentParser(description="Deep Research Agent")
    parser.add_argument("question", nargs="?")
    parser.add_argument("--db", default="research.sqlite")
    parser.add_argument("--thread-id")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--inspect", action="store_true")
    args = parser.parse_args()
    if (args.resume or args.inspect) and not args.thread_id:
        parser.error("--thread-id required for resume/inspect")
    services = Services(Settings.from_env())
    with checkpoint(args.db) as saver:
        if args.inspect:
            result = inspect(services, saver, args.thread_id)
        else:
            tid = args.thread_id or str(uuid.uuid4())
            print("Thread ID:", tid, flush=True)
            result = execute(args.question, services, saver, tid, args.resume, lambda m: print(m, flush=True))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
