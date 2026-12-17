"""Append-only offline five-tool ledger with immutable directed dependency snapshots."""
from __future__ import annotations

import json
from pathlib import Path

from pydantic import Field, model_validator

from data_contracts import (ApprovedEvidence, CalculatedMetric, Contract, Digest, Identity,
    Observation, ToolName, canonical_json, digest_text, stable_id, require_id)
from historical_tools import FinancialHistory, HistoricalTools, PriceAlignment, PriceHistory, align_price_history
from news_tools import NewsResult, NewsTools
from numeric_calc import CalcResult, PATTERN, evaluate
from peer_tools import PeerReport, PeerTools
from provider_adapters import FixtureAdapter
from provider_contracts import ProviderRequest
from provider_gateway import ProviderGateway, ProviderResult

MAX_TOOLS=128
Output=FinancialHistory | PriceHistory | PeerReport | NewsResult | CalcResult
OUTPUT_TYPES={"get_financials":FinancialHistory,"get_price_history":PriceHistory,
              "get_peers_metrics":PeerReport,"search_news":NewsResult,"python_calc":CalcResult}

def bundle_hash(bundle):
    return digest_text(canonical_json(bundle.model_dump(mode="json"))+"\n")

def pinned_bundle_hash():
    return json.loads((Path(__file__).resolve().parent/"fixtures"/"manifest.json").read_text())["files"]["bundle.json"]

def values_from(output):
    """All typed source/derived facts; a missing observation still has an identity."""
    pairs=[]
    def add(value,key):
        if value is not None:
            pairs.append((getattr(value,key),value))
    if isinstance(output,FinancialHistory):
        for statement in output.statements:
            for o in statement.observations: add(o,"observation_id")
        add(output.business,"business_id")
    elif isinstance(output,PriceHistory):
        for o in output.observations: add(o,"observation_id")
        for a in output.actions: add(a,"action_id")
    elif isinstance(output,PeerReport):
        for issuer in (output.target,*output.peers):
            add(issuer.business,"business_id")
            for o in issuer.observations: add(o,"observation_id")
            for measure in issuer.measures: add(measure.calculation,"calculation_id")
    elif isinstance(output,NewsResult):
        for item in output.articles:
            add(item.article,"news_id"); add(item.approval,"evidence_id")
    elif isinstance(output,CalcResult):
        add(output.calculation,"calculation_id")
    result={}
    for key,value in pairs:
        if key in result and result[key]!=value:
            raise ValueError("Conflicting value identity")
        result[key]=value
    return result

class ToolRecord(Contract):
    tool_id: Identity
    ordinal: int = Field(ge=1,le=MAX_TOOLS)
    dataset_sha256: Digest
    tool: ToolName
    requests: tuple[ProviderRequest,...] = Field(max_length=4)
    transports: tuple[ProviderResult,...] = Field(max_length=4)
    output: Output

    @model_validator(mode="after")
    def shape(self):
        if not isinstance(self.output,OUTPUT_TYPES[self.tool]):
            raise ValueError("Tool output kind mismatch")
        if self.requests!=tuple(t.audit.request for t in self.transports):
            raise ValueError("Normalized arguments and transports disagree")
        if any(r.provider!="fixture" for r in self.requests):
            raise ValueError("Public numeric registry admits fictional sources only")
        if self.tool=="python_calc": audits=()
        elif self.tool=="get_peers_metrics": audits=tuple(i.audit for i in (self.output.target,*self.output.peers))
        else: audits=(self.output.audit,)
        if audits!=tuple(t.audit for t in self.transports):
            raise ValueError("Invoked tool output does not bind actual request audits")
        fields=self.model_dump(mode="json",exclude={"tool_id"})
        require_id(self.tool_id,stable_id("tool",fields))
        return self

    @classmethod
    def create(cls,ordinal,dataset_sha256,tool,transports,output):
        fields=dict(ordinal=ordinal,dataset_sha256=dataset_sha256,tool=tool,
            requests=[t.audit.request.model_dump(mode="json") for t in transports],
            transports=[t.model_dump(mode="json") for t in transports],output=output.model_dump(mode="json"))
        return cls.model_validate_json(canonical_json(dict(fields,tool_id=stable_id("tool",fields))))

class AlignmentRecord(Contract):
    alignment_id: Identity
    target_tool_id: Identity
    benchmark_tool_id: Identity
    result: PriceAlignment

    @model_validator(mode="after")
    def shape(self):
        require_id(self.alignment_id,stable_id("alignment",self.target_tool_id,self.benchmark_tool_id,
            self.result.model_dump(mode="json")))
        return self

    @classmethod
    def create(cls,target,benchmark):
        if not isinstance(target.output,PriceHistory) or not isinstance(benchmark.output,PriceHistory):
            raise ValueError("Alignment needs two historical price tools")
        result=align_price_history(target.output,benchmark.output)
        return cls(alignment_id=stable_id("alignment",target.tool_id,benchmark.tool_id,result.model_dump(mode="json")),
            target_tool_id=target.tool_id,benchmark_tool_id=benchmark.tool_id,result=result)

class RegistrySnapshot(Contract):
    schema_version: str = "1.0"
    dataset_sha256: Digest
    tools: tuple[ToolRecord,...] = Field(max_length=MAX_TOOLS)
    alignments: tuple[AlignmentRecord,...] = Field(max_length=MAX_TOOLS)
    nodes: tuple[Identity,...]
    # Consumer -> dependency; each relationship is independently reconstructed.
    edges: tuple[tuple[Identity,Identity,str],...]

    @model_validator(mode="after")
    def shape(self):
        if self.schema_version!="1.0" or tuple(r.ordinal for r in self.tools)!=tuple(range(1,len(self.tools)+1)):
            raise ValueError("Invalid ledger version/ordering")
        if any(r.dataset_sha256!=self.dataset_sha256 for r in self.tools):
            raise ValueError("Mixed snapshot datasets")
        if len({r.tool_id for r in self.tools})!=len(self.tools) or len({a.alignment_id for a in self.alignments})!=len(self.alignments):
            raise ValueError("Duplicate registry identity")
        nodes=set(self.nodes)
        if tuple(sorted(nodes))!=self.nodes or tuple(sorted(set(self.edges)))!=self.edges:
            raise ValueError("Duplicate or unordered graph inventory")
        # Kahn traversal (iterative, no recursion-depth failure).
        incoming={n:0 for n in nodes}; deps={n:[] for n in nodes}
        for a,b,_ in self.edges:
            if a not in nodes or b not in nodes:
                raise ValueError("Orphan graph edge")
            deps[a].append(b); incoming[b]+=1
        queue=[n for n,count in incoming.items() if count==0]
        count=0
        while queue:
            n=queue.pop(); count+=1
            for b in deps[n]:
                incoming[b]-=1
                if incoming[b]==0: queue.append(b)
        if count!=len(nodes):
            raise ValueError("Cyclic dependency graph")
        return self

def use_id(tool_id,record_id):
    return stable_id("use",tool_id,record_id)

def graph(bundle,tools,alignments):
    """Canonical source-to-consumer DAG; repeated cache observations have separate use nodes."""
    nodes=set(); edges=set()
    original_prov={p.provenance_id:p for p in bundle.provenance}
    by_tool={r.tool_id:r for r in tools}
    value_maps={r.tool_id:values_from(r.output) for r in tools}
    def edge(a,b,kind):
        nodes.update((a,b)); edges.add((a,b,kind))
    def source_provenance(record):
        p=original_prov[record.provenance_id]
        edge(record.provenance_id,p.payload_id,"original_artifact")
        edge(p.payload_id,p.source_id,"source")
        edge(record.provenance_id,p.source_id,"attributed_source")
    for tool in tools:
        tid=tool.tool_id; nodes.add(tid)
        for transport in tool.transports:
            a=transport.audit
            edge(tid,a.call_id,"transport")
            edge(a.call_id,a.provenance_id,"invocation_provenance")
            edge(a.provenance_id,a.source_id,"requested_source")
            for attempt in a.attempts: edge(a.call_id,attempt.attempt_id,"attempt")
            if transport.capture:
                c=transport.capture
                edge(a.provenance_id,c.capture_id,"captured_or_cached")
                edge(c.capture_id,c.original_payload_id,"original_artifact")
                edge(c.original_payload_id,a.source_id,"source")
        values=value_maps[tid]
        for key,value in values.items():
            use=use_id(tid,key)
            edge(use,tid,"emitted_by"); edge(use,key,"uses_record")
            if hasattr(value,"provenance_id"):
                source_provenance(value); edge(key,value.provenance_id,"observation_provenance")
                matches=[t.audit.call_id for t in tool.transports if
                         t.capture is not None and t.capture.original_payload_id==original_prov[value.provenance_id].payload_id]
                if len(matches)!=1: raise ValueError("No unique originating tool transport")
                edge(use,matches[0],"admitted_by_transport")
            if isinstance(value,ApprovedEvidence):
                if value.record_id not in values: raise ValueError("Orphan evidence")
                edge(key,value.record_id,"approved_record")
            if isinstance(value,CalculatedMetric):
                for ref in value.inputs:
                    edge(key,ref.record_id,ref.role)
                    if not isinstance(tool.output,CalcResult):
                        if ref.record_id not in values: raise ValueError("Orphan peer input")
                        edge(use,use_id(tid,ref.record_id),"peer_operand_use")
        if isinstance(tool.output,PeerReport):
            for issuer in (tool.output.target,*tool.output.peers):
                for measure in issuer.measures:
                    if measure.calculation is None:
                        failure=stable_id("failure",tid,issuer.ticker.security_id,measure.metric)
                        edge(failure,tid,"failed_peer_measure")
                        for key in (measure.numerator_id,measure.denominator_id):
                            if key in values: edge(failure,use_id(tid,key),"known_operand")
        if isinstance(tool.output,CalcResult) and tool.output.request:
            result=tool.output; req=result.request
            _,a,b=PATTERN.fullmatch(req.expression).groups()
            for producer,key in zip(req.input_tool_ids,(a,b),strict=True):
                if producer in by_tool and by_tool[producer].ordinal<tool.ordinal:
                    edge(tid,producer,"requested_producer")
                    if key in value_maps[producer]:
                        edge(tid,use_id(producer,key),"operand_use")
            if any(a.alignment_id==req.alignment_id for a in alignments):
                edge(tid,req.alignment_id,"aligned_window")
            for key in result.annual_chain:
                edge(tid,use_id(req.input_tool_ids[0],key),"annual_interval_evidence")
    for a in alignments:
        edge(a.alignment_id,a.target_tool_id,"target_series")
        edge(a.alignment_id,a.benchmark_tool_id,"benchmark_series")
        for pair in a.result.pairs:
            edge(a.alignment_id,use_id(a.target_tool_id,pair.target_observation_id),"aligned_target_date")
            edge(a.alignment_id,use_id(a.benchmark_tool_id,pair.benchmark_observation_id),"aligned_benchmark_date")
    # Every use must refer to an actually emitted record; every derived input must exist.
    known_values={key for values in value_maps.values() for key in values}
    known_uses={use_id(tid,key) for tid,values in value_maps.items() for key in values}
    if any(n.startswith("use_") and n not in known_uses or
           n.startswith(("obs_","calc_")) and n not in known_values for n in nodes):
        raise ValueError("Orphan value or operand use")
    return tuple(sorted(nodes)),tuple(sorted(edges))

class RecordingGateway:
    def __init__(self,gateway):
        self.gateway=gateway; self.results=[]
        self.policy=gateway.policy
        self.fixture=gateway.fixture
    def execute(self,request,cancel=None,call_id=None):
        result=self.gateway.execute(request,cancel=cancel,call_id=call_id)
        self.results.append(result)
        return result

class ToolSuite:
    """Single-run synchronous fixture tool surface. No agent/model or live fallback."""
    def __init__(self,gateway=None):
        gateway=gateway or ProviderGateway()
        if gateway.policy.mode!="offline" or gateway.policy.live_authorized:
            raise ValueError("Numeric registry is currently offline-only")
        if gateway.fixture is None: gateway.fixture=FixtureAdapter.from_generated()
        self.bundle=gateway.fixture.bundle
        self.dataset_sha256=bundle_hash(self.bundle)
        if self.dataset_sha256!=pinned_bundle_hash():
            raise ValueError("Registry requires the exact pinned fictional dataset")
        self._gateway=RecordingGateway(gateway)
        self._historical=HistoricalTools(self._gateway)
        self._peer=PeerTools(self._gateway)
        self._news=NewsTools(self._gateway)
        self._tools=(); self._alignments=()

    @property
    def tools(self): return self._tools
    @property
    def alignments(self): return self._alignments

    def _admit(self,tool,invoke):
        if len(self.tools)>=MAX_TOOLS: raise ValueError("Tool ledger limit")
        self._gateway.results.clear()
        output=invoke()
        record=ToolRecord.create(len(self.tools)+1,self.dataset_sha256,tool,tuple(self._gateway.results),output)
        self._tools=(*self.tools,record)
        return record

    def get_financials(self,*args,**kwargs):
        return self._admit("get_financials",lambda:self._historical.get_financials(*args,**kwargs))
    def get_price_history(self,*args,**kwargs):
        return self._admit("get_price_history",lambda:self._historical.get_price_history(*args,**kwargs))
    def get_peers_metrics(self,*args,**kwargs):
        return self._admit("get_peers_metrics",lambda:self._peer.get_peers_metrics(*args,**kwargs))
    def search_news(self,*args,**kwargs):
        return self._admit("search_news",lambda:self._news.search_news(*args,**kwargs))
    def create_alignment(self,target_tool_id,benchmark_tool_id):
        by_tool={r.tool_id:r for r in self.tools}
        if target_tool_id not in by_tool or benchmark_tool_id not in by_tool:
            raise ValueError("Unknown alignment producer")
        record=AlignmentRecord.create(by_tool[target_tool_id],by_tool[benchmark_tool_id])
        if record not in self.alignments:
            if len(self.alignments)>=MAX_TOOLS: raise ValueError("Alignment ledger limit")
            self._alignments=(*self.alignments,record)
        return record
    def python_calc(self,expression):
        return self._admit("python_calc",lambda:evaluate(expression,{r.tool_id:r for r in self.tools},
            {a.alignment_id:a for a in self.alignments},self.bundle,values_from))
    def snapshot(self):
        nodes,edges=graph(self.bundle,self.tools,self.alignments)
        return RegistrySnapshot(dataset_sha256=self.dataset_sha256,tools=self.tools,alignments=self.alignments,
            nodes=nodes,edges=edges)
