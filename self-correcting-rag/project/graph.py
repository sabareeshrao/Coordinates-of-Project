"""Adaptive + corrective + self-RAG graph; all loops have global counters."""
from langgraph.graph import StateGraph, START, END
from config import MIN_RELEVANT, MAX_RETRIEVAL_REWRITES, MAX_ANSWER_REWRITES, MAX_REGENERATIONS, MAX_WEB_SEARCHES
from schemas import State, RouteQuery, GradeBatch, RewriteQuery, Draft, GradeHallucination, GradeAnswer, REFUSAL
from citations import render

DIRECT = {"hi","hello","hey","what can you do?","help"}


def event(state, label, **updates):
    return {"path":[*state.get("path",[]),label],**updates}


def next_node(state):
    return state["next_node"]


class Nodes:
    def __init__(self, config, models, retrieve, web):
        self.config,self.models,self.retrieve,self.web=config,models,retrieve,web

    def router(self,state):
        decision=self.models.structured(RouteQuery,"Route questions about NIST AI RMF, RMF and security controls to vectorstore; other factual questions to web; greetings only to direct.",{"question":state["question"]})
        route=decision.datasource if decision else "vectorstore"
        if route=="direct" and state["question"].strip().lower() not in DIRECT:
            route="vectorstore"
        if route=="web" and not (self.config.allow_web and state["consent"]):
            route="vectorstore"
        return event(state,"route:"+route,route=route,next_node={"vectorstore":"retrieve","web":"web","direct":"direct"}[route])

    def retrieval(self,state):
        evidence=self.retrieve(state["query"])
        return event(state,f"retrieve:{len(evidence)}",evidence=evidence,relevant=[],source_kind="document",next_node="grade")

    def grade(self,state):
        evidence=state["evidence"]
        response=self.models.structured(GradeBatch,"Grade every evidence ID once for relevance to the ORIGINAL question. Return boolean relevance for each.",{"question":state["question"],"evidence":evidence}) if evidence else None
        valid={e["id"] for e in evidence}
        grades=response.grades if response else []
        if len(grades)!=len(valid) or {g.id for g in grades}!=valid:
            grades=[]
        relevant_ids={g.id for g in grades if g.relevant}
        relevant=[e for e in evidence if e["id"] in relevant_ids]
        if len(relevant)>=MIN_RELEVANT:
            target="generate"
        elif state["source_kind"]=="document" and state["retrieval_rewrites"]<MAX_RETRIEVAL_REWRITES:
            target="rewrite"
        elif state["source_kind"]=="document" and self.config.allow_web and state["consent"] and state["web_searches"]<MAX_WEB_SEARCHES:
            target="web"
        else:
            target="refuse"
        return event(state,f"grade:{len(relevant)}/{len(evidence)}",relevant=relevant,grades=[*state.get("grades",[]),
            {"query":state["query"],"evidence":evidence,"grades":[g.model_dump() for g in grades]}],
            next_node=target,rewrite_kind="retrieval",reason="weak evidence" if target=="refuse" else "")

    def rewrite(self,state):
        kind=state["rewrite_kind"]
        counter="answer_rewrites" if kind=="answer" else "retrieval_rewrites"
        limit=MAX_ANSWER_REWRITES if kind=="answer" else MAX_RETRIEVAL_REWRITES
        if state[counter]>=limit:
            return event(state,"rewrite:limit",next_node="refuse",reason="rewrite budget")
        result=self.models.structured(RewriteQuery,"Rewrite for document retrieval; expand relevant acronyms and use corpus terminology. Preserve original intent.",
            {"question":state["question"],"query":state["query"],"feedback":state.get("feedback","")})
        query=result.query.strip() if result else ""
        updates={counter:state[counter]+1}
        if not query or query.casefold() in {q.casefold() for q in state["queries"]}:
            target="web" if self.config.allow_web and state["consent"] and state["web_searches"]<MAX_WEB_SEARCHES else "refuse"
            return event(state,"rewrite:unchanged",**updates,next_node=target,reason="no useful rewrite")
        return event(state,"rewrite:"+kind,**updates,query=query,queries=[*state["queries"],query],next_node="retrieve")

    def web_search(self,state):
        if not self.config.allow_web or not state["consent"] or state["web_searches"]>=MAX_WEB_SEARCHES:
            return event(state,"web:blocked",next_node="refuse",reason="web not permitted")
        try:
            evidence=self.web(state["question"],state["consent"])
        except Exception:
            return event(state,"web:failed",web_searches=state["web_searches"]+1,next_node="refuse",reason="web unavailable")
        return event(state,f"web:{len(evidence)}",web_searches=state["web_searches"]+1,evidence=evidence,
                     relevant=[],source_kind="web",next_node="grade")

    def generate(self,state):
        draft=self.models.structured(Draft,"Answer only using evidence. Each claim needs supporting evidence IDs. Do not write citations or URLs yourself. Refuse if insufficient.",
            {"question":state["question"],"evidence":state["relevant"],"feedback":state.get("feedback","")})
        if draft is None or draft.refused:
            return event(state,"generate:refused",next_node="refuse",reason="generation refused")
        answer,citations=render(draft,state["relevant"])
        if not citations:
            return self.reject(state,"invalid evidence IDs or citation markup")
        return event(state,"generate",draft=draft.model_dump(),answer=answer,citations=citations,next_node="ground")

    def reject(self,state,feedback):
        if state["regenerations"]>=MAX_REGENERATIONS:
            return event(state,"grounded:no:limit",next_node="refuse",reason="grounding budget exhausted",grounded=False,feedback=feedback)
        return event(state,"grounded:no:regenerate",regenerations=state["regenerations"]+1,feedback=feedback,
                     grounded=False,next_node="generate")

    def ground(self,state):
        result=self.models.structured(GradeHallucination,"Check every claim against its cited evidence, including contradictions and overgeneralization. Return unsupported claims.",
            {"draft":state["draft"],"evidence":state["citations"]})
        if not result or not result.grounded or result.unsupported_claims:
            return self.reject(state,"; ".join(result.unsupported_claims) if result else "unparseable grounding verdict")
        return event(state,"grounded:yes",grounded=True,next_node="useful")

    def useful(self,state):
        result=self.models.structured(GradeAnswer,"Does the answer fully address the original question? Reject missing parts and off-topic answers.",
            {"question":state["question"],"answer":state["answer"]})
        if result and result.useful:
            return event(state,"useful:yes",useful=True,refused=False,reason="verified",next_node="end")
        if state["answer_rewrites"]>=MAX_ANSWER_REWRITES:
            return event(state,"useful:no:limit",next_node="refuse",reason="answer correction budget exhausted")
        return event(state,"useful:no",useful=False,feedback=result.reason if result else "unparseable usefulness verdict",rewrite_kind="answer",next_node="rewrite")

    def direct(self,state):
        return event(state,"direct",answer="I can answer questions about the indexed NIST documents, with citations.",citations=[],refused=False,reason="non-factual direct response",next_node="end")

    def refuse(self,state):
        return event(state,"refuse",answer=REFUSAL,citations=[],draft={},refused=True,next_node="end")


def build_graph(config, models, retrieve, web):
    nodes=Nodes(config,models,retrieve,web)
    graph=StateGraph(State)
    mapping={"router":nodes.router,"retrieve":nodes.retrieval,"grade":nodes.grade,"rewrite":nodes.rewrite,
             "web":nodes.web_search,"generate":nodes.generate,"ground":nodes.ground,"useful":nodes.useful,
             "direct":nodes.direct,"refuse":nodes.refuse}
    for name,func in mapping.items():
        graph.add_node(name,func)
    graph.add_edge(START,"router")
    routes={"router":["retrieve","web","direct"],"retrieve":["grade"],
            "grade":["generate","rewrite","web","refuse"],"rewrite":["retrieve","web","refuse"],
            "web":["grade","refuse"],"generate":["ground","generate","refuse"],
            "ground":["generate","useful","refuse"],"useful":["end","rewrite","refuse"],
            "direct":["end"],"refuse":["end"]}
    for name,targets in routes.items():
        graph.add_conditional_edges(name,next_node,{target:END if target=="end" else target for target in targets})
    return graph.compile()
