"""Provider-free deterministic probe of contracts/all tasks; not the Batch 03 graph."""
from __future__ import annotations
import json
import socket
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"src"))
from technical_writer.contracts import digest
from technical_writer.fixtures import CORPUS_SHA256
from technical_writer.registry import load_pinned_registry
from technical_writer.providers import ProviderGateway, SearchRequest
from technical_writer.prompts import RoleRequest, PROMPT_VERSION

def deny_network(event,args):
    if event in {"socket.connect","socket.connect_ex","socket.getaddrinfo","socket.gethostbyname","socket.gethostbyname_ex"}:
        raise RuntimeError("Batch 02 probe forbids network")
def main():
    sys.addaudithook(deny_network)
    rows=[]
    for task in load_pinned_registry().values():
        g=ProviderGateway.offline(task)
        search=g.search(SearchRequest(task=task,query="technical documentation",round=0))
        assert len(search.records)==1
        draft=g.model(RoleRequest(task=task,role="actor",round=0,evidence=search.records))
        critique=g.model(RoleRequest(task=task,role="critic",round=0,evidence=search.records,draft=draft))
        more=g.search(SearchRequest(task=task,query=critique.search_queries[0],round=1))
        # Duplicate excerpt should maintain first retrieval provenance.
        assert more.records==search.records
        revision=g.model(RoleRequest(task=task,role="revisor",round=1,evidence=g.evidence_records,draft=draft,critique=critique))
        judge=g.model(RoleRequest(task=task,role="judge",round=1,evidence=g.evidence_records,draft=revision.draft))
        lessons=()
        if task.split=="acquisition":
            lessons=g.model(RoleRequest(task=task,role="lesson_extractor",round=0,evidence=search.records,draft=draft,critique=critique))
        usage=g.ledger.summary()
        assert usage.provider_attempts==0 and usage.configured_live_cost_microusd is None
        attr=g.attribution(revision.draft)
        rows.append({"task_id":task.id,"split":task.split,"draft_round":draft.round,"revision_round":revision.draft.round,
            "draft_fingerprint":draft.fingerprint,"revision_fingerprint":revision.draft.fingerprint,
            "critic_scripted_score":str(critique.overall),"judge_scripted_score":str(judge.scores.overall),
            "attribution_count":len(attr),"candidate_evidence_ids":[e.evidence_id for e in g.evidence_records],
            "change_count":len(revision.changes),"lesson_candidate_count":len(lessons),
            "model_attempts":usage.attempts_model,"search_attempts":usage.attempts_search,
            "scripted_units":usage.scripted.model_dump(mode="json"),"provider_attempts":usage.provider_attempts,
            "configured_live_cost_microusd":usage.configured_live_cost_microusd})
    total={key:sum(r[key] for r in rows) for key in ("model_attempts","search_attempts","attribution_count","change_count","lesson_candidate_count","provider_attempts")}
    print(json.dumps({"schema_version":1,"status":"pass","provenance":"scripted_fixtures_not_measured_quality",
        "scope":"manual role contract probe, not graph or persisted memory","prompt_version":PROMPT_VERSION,
        "corpus_sha256":CORPUS_SHA256,"tasks":rows,"totals":total,"real_provider_cost":None,"human_calibration":"Pending"},indent=2))
if __name__=="__main__":main()
