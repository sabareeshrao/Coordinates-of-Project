"""Build a fresh run budget, stream safe trace events, return only terminal answers."""
import argparse
import json
from time import perf_counter
from config import Config, RECURSION_LIMIT
from models import Models
from privacy import approved_query
from graph import build_graph
from vectorstore import open_index, retrieve
from web_search import search_web
from schemas import Result, REFUSAL


def execute(question, config, store=None, models=None, retrieval=None, web=None, consent=False, progress=None):
    question=question.strip()
    if not question or len(question)>2000:
        raise ValueError("Question must contain 1–2000 characters")
    start=perf_counter()
    models=models if models is not None else Models(config)
    if retrieval is None:
        store=store if store is not None else open_index(config)
        retrieval=lambda query:retrieve(store,query)
    if web is None:
        def web(q,c):
            approved_query(config,q,c)
            models.web_calls+=1
            return search_web(config,q,c)
    graph=build_graph(config,models,retrieval,web)
    initial={"question":question,"query":question,"queries":[question],"path":[],"grades":[],"consent":consent,
             "retrieval_rewrites":0,"answer_rewrites":0,"regenerations":0,"web_searches":0,"reason":""}
    state=initial
    timings=[]
    execution_error=None
    last=perf_counter()
    try:
        for update in graph.stream(initial,config={"recursion_limit":RECURSION_LIMIT},stream_mode="updates"):
            for node,delta in update.items():
                state={**state,**delta}
                now=perf_counter()
                timings.append({"node":node,"ms":(now-last)*1000})
                last=now
                if progress:
                    progress(state["path"][-1])
    except Exception as exc:
        execution_error=type(exc).__name__
        state={**state,"path":[*state["path"],"error:"+type(exc).__name__],"reason":type(exc).__name__,"refused":True}
    accepted=state.get("next_node")=="end" and not state.get("refused",True) and (state.get("reason")=="verified" or state.get("reason")=="non-factual direct response")
    usage=models.metrics()
    if not accepted and usage.get("failed_structured_calls",0) and execution_error is None:
        execution_error="UnresolvedStructuredOutput"
    metrics={**usage,"execution_error":execution_error,"latency_ms":(perf_counter()-start)*1000,"node_timings":timings,
             **{k:state[k] for k in ("retrieval_rewrites","answer_rewrites","regenerations","web_searches")},
             "correction_triggered":any(state[k] for k in ("retrieval_rewrites","answer_rewrites","regenerations","web_searches")),
             "grounded":accepted and state.get("grounded",False),"useful":accepted and state.get("useful",False)}
    return Result(answer=state["answer"] if accepted else REFUSAL,citations=state.get("citations",[]) if accepted else [],
                  path=state["path"],queries=state["queries"],grades=state["grades"],refused=not accepted,
                  reason=state.get("reason") or "not verified",backend=config.backend,metrics=metrics)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("question",nargs="?")
    parser.add_argument("--build",action="store_true")
    parser.add_argument("--allow-web-for-question",action="store_true")
    parser.add_argument("--diagram",action="store_true")
    args=parser.parse_args()
    cfg=Config.load()
    if args.diagram:
        print(build_graph(cfg,None,None,None).get_graph().draw_mermaid())
    elif args.build:
        print("Indexed",len(open_index(cfg).store),"chunks")
    elif args.question:
        print(execute(args.question,cfg,consent=args.allow_web_for_question).model_dump_json(indent=2))
    else:
        parser.error("Provide a question or --build or --diagram")


if __name__=="__main__":
    main()
