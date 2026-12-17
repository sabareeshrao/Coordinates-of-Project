"""Read-only retrieval, graph injection and acquisition-only learning."""
from __future__ import annotations

from typing import Literal
from pydantic import Field, model_validator
from .budget import BudgetError, ProviderFailure
from .contracts import Contract, Digest, Lesson, Seq, UsageSummary
from .embeddings import EmbeddingRequest, cosine, task_query
from .graph import GraphResult, run_writer
from .lesson_extraction import ExtractionResult, extract_lessons
from .lesson_schema import Review
from .memory_store import JsonLessonStore, MemorySnapshot, StoreError, UpdateResult
from .providers import AdmissionError, ProviderGateway
from .registry import load_pinned_registry
from .settings import RunSettings


class RetrievedLesson(Contract):
    memory_id: str
    lesson: Lesson
    score: float = Field(ge=-1.0,le=1.0)
    scope: Literal["global","family"]


class MemoryRun(Contract):
    graph: GraphResult
    enabled: bool
    snapshot_digest: Digest | None
    after_digest: Digest | None
    retrieved: Seq[RetrievedLesson] = Field(max_length=5)
    extraction: ExtractionResult | None
    updates: Seq[UpdateResult] = Field(max_length=3)
    learning_status: str
    usage: UsageSummary

    @model_validator(mode="after")
    def integrity(self):
        if tuple(h.lesson for h in self.retrieved)!=self.graph.injected_lessons:
            raise ValueError("retrieval and actor injection mismatch")
        if not self.enabled and (self.snapshot_digest is not None or self.after_digest is not None or
                self.retrieved or self.extraction is not None or self.updates or self.usage.attempts_embedding):
            raise ValueError("memory off must be isolated")
        if self.usage.mode!=self.graph.report.mode or self.usage.entries[:len(self.graph.report.usage.entries)]!=self.graph.report.usage.entries:
            raise ValueError("graph and full usage mismatch")
        return self


def retrieve(gateway:ProviderGateway,snapshot:MemorySnapshot,*,limit=5):
    if type(limit) is not int or not 0<=limit<=5:
        raise ValueError("retrieval limit must be 0–5")
    snapshot=MemorySnapshot.model_validate(snapshot)
    if snapshot.config.embedding.mode!=gateway.settings.mode:
        raise AdmissionError("memory_embedding_mode_mismatch")
    eligible=[l for l in snapshot.lessons if l.review.status=="approved" and
              (l.scope=="global" or l.family==gateway.task.family)]
    if not eligible or not limit: return ()
    vec,=gateway.embed(EmbeddingRequest(task=gateway.task,spec=snapshot.config.embedding,
                                       purpose="task_query",texts=(task_query(gateway.task),)))
    scored=[(cosine(vec,l.vector),l) for l in eligible]
    scored.sort(key=lambda pair:(-pair[0],-pair[1].support_count,pair[1].id))
    return tuple(RetrievedLesson(memory_id=l.id,lesson=l.as_lesson(),score=score,scope=l.scope)
                 for score,l in scored if score>=snapshot.config.retrieval_floor)[:limit]


def run_with_memory(gateway:ProviderGateway,*,store:JsonLessonStore|None=None,
                    enabled:bool=False,learn:bool=False,frozen:MemorySnapshot|None=None,
                    fixture_review:bool=False):
    """One run. OFF never reads the store or embeds/extracts.
    Held-out tasks read only immutable snapshots; no frozen-snapshot learning.
    """
    if not enabled:
        if learn or frozen is not None or fixture_review:
            raise AdmissionError("memory_off_forbids_learning_or_snapshot")
        graph=run_writer(gateway)
        return MemoryRun(graph=graph,enabled=False,snapshot_digest=None,after_digest=None,retrieved=(),
                         extraction=None,updates=(),learning_status="memory_off",usage=gateway.ledger.summary())
    if gateway.task.split=="held_out" and (learn or frozen is None):
        raise AdmissionError("held_out_requires_frozen_read_only_memory")
    if (frozen is None and store is None) or (learn and (frozen is not None or store is None)):
        raise AdmissionError("memory_requires_store_or_frozen_snapshot")
    if fixture_review and (not learn or gateway.settings.mode!="offline"):
        raise AdmissionError("fixture_review_is_offline_learning_only")
    if frozen is not None:
        snapshot=MemorySnapshot.model_validate(frozen)
        if store is not None and store.config!=snapshot.config:
            raise AdmissionError("snapshot_namespace_or_config_mismatch")
    else:
        if store.config.embedding.mode!=gateway.settings.mode:
            raise AdmissionError("memory_embedding_mode_mismatch")
        snapshot=store.inspect()
    hits=retrieve(gateway,snapshot)
    graph=run_writer(gateway,lessons=tuple(hit.lesson for hit in hits))
    updates=[]
    extraction=None
    after=snapshot.fingerprint
    status="read_only"
    if learn:
        try:
            extraction=extract_lessons(gateway,graph)
            status=extraction.status
            if extraction.candidates:
                # Embed all validated candidate rules before any mutation.
                vectors=gateway.embed(EmbeddingRequest(task=gateway.task,spec=store.config.embedding,
                    purpose="lesson_rules",texts=tuple(c.rule for c in extraction.candidates)))
                for candidate,vector in zip(extraction.candidates,vectors,strict=True):
                    if fixture_review:
                        from .memory_fixtures import fixture_review as rule_review
                        scope,review=rule_review(candidate)
                    else:
                        scope,review="family",Review()
                    update=store.upsert(candidate,vector,scope=scope,review=review)
                    updates.append(update)
                    after=update.snapshot_digest
                status="stored_or_review_pending"
        except (BudgetError,ProviderFailure,AdmissionError,StoreError) as exc:
            status=("budget_guard" if isinstance(exc,BudgetError) else "provider_failure" if isinstance(exc,ProviderFailure)
                    else "admission_rejected" if isinstance(exc,AdmissionError) else "store_failure")
    return MemoryRun(graph=graph,enabled=True,snapshot_digest=snapshot.fingerprint,after_digest=after,
                     retrieved=hits,extraction=extraction,updates=tuple(updates),learning_status=status,
                     usage=gateway.ledger.summary())


def run_memory_offline(task_id,*,store=None,enabled=False,learn=False,frozen=None,
                       fixture_review=False,settings:RunSettings|None=None):
    gateway=ProviderGateway.offline(load_pinned_registry()[task_id],settings,memory_fixtures=True)
    return run_with_memory(gateway,store=store,enabled=enabled,learn=learn,frozen=frozen,fixture_review=fixture_review)
