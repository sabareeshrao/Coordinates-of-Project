"""Batch 06 immutable experiment plan, raw runs, reproducible offline harness."""
from __future__ import annotations
import gzip
import json
import random
import tempfile
from pathlib import Path
from time import perf_counter
from typing import Literal
from pydantic import Field, model_validator
from .budget import ModelSpec, PriceBook, RolePlan
from .contracts import Contract, Digest, Seq, TaskId, UsageSummary, digest
from .graph import GraphResult, run_writer
from .judge import (PublicCase, JudgeRecord, CaseMapping, prepare_case, evaluate_case,
                    default_judge_spec, RUBRIC_SHA256, blinded_order)
from .calibration import validate_rating
from .memory import MemoryRun, run_with_memory
from .memory_store import MemoryConfig, MemorySnapshot, JsonLessonStore
from .providers import ProviderGateway, AdmissionError
from .registry import ROOT, load_pinned_registry, sha256
from .settings import BudgetLimits, RunSettings

Arm = Literal["normal", "forced", "acquisition", "memory_off", "memory_on"]
ARMS = ("normal", "forced", "acquisition", "memory_off", "memory_on")
SEED = 20261217


class SourcePin(Contract):
    path: str
    sha256: Digest


def source_pins():
    files = sorted((ROOT / "src/technical_writer").glob("*.py")) + [
        ROOT / "pyproject.toml", ROOT / "uv.lock", ROOT / "rubric.md",
        ROOT / "tools/probe_batch06.py", ROOT / "tools/audit_batch06.py", ROOT / "tests/test_batch06_experiment.py",
        *sorted((ROOT / "evals").glob("*.json*"))]
    return tuple(SourcePin(path=p.relative_to(ROOT).as_posix(), sha256=sha256(p.read_bytes())) for p in files)


class Slot(Contract):
    arm: Arm
    task_id: TaskId
    task_fingerprint: Digest

    @property
    def key(self):
        return f"{self.arm}:{self.task_id}"


def slots(seed):
    tasks = tuple(load_pinned_registry().values())
    result = []
    # Counterbalanced scheduling of independent arms; acquisition never sees held-out outputs.
    rng = random.Random(seed)
    for task in tasks:
        order = ["normal", "forced"]
        rng.shuffle(order)
        result.extend(Slot(arm=a, task_id=task.id, task_fingerprint=task.fingerprint()) for a in order)
    result.extend(Slot(arm="acquisition", task_id=t.id, task_fingerprint=t.fingerprint()) for t in tasks[:10])
    for task in tasks[10:]:
        order = ["memory_off", "memory_on"]
        rng.shuffle(order)
        result.extend(Slot(arm=a, task_id=task.id, task_fingerprint=task.fingerprint()) for a in order)
    return tuple(result)


class ExperimentPlan(Contract):
    schema_version: Literal[1] = 1
    mode: Literal["offline", "live"]
    seed: int = Field(ge=0, le=2**32-1)
    source: Seq[SourcePin]
    rubric_sha256: Digest = RUBRIC_SHA256
    budget: BudgetLimits
    judge_budget: BudgetLimits
    roles: RolePlan
    judge_model: ModelSpec
    price_basis: PriceBook | None = None
    memory_config: MemoryConfig
    schedule: Seq[Slot] = Field(min_length=70, max_length=70)
    provenance: Literal["scripted_not_measured", "provider_reported_not_human_verified"]

    @model_validator(mode="after")
    def integrity(self):
        if self.schedule != slots(self.seed) or self.rubric_sha256 != RUBRIC_SHA256:
            raise ValueError("experiment schedule or rubric mismatch")
        if self.source != source_pins():
            raise ValueError("experiment source pin mismatch")
        if self.budget.max_revisions != 3 or self.judge_budget.max_draft_words != self.budget.max_draft_words:
            raise ValueError("experiment requires three revision cap and matched judge word limit")
        if self.memory_config.embedding.mode != self.mode or self.judge_model.role != "judge":
            raise ValueError("experiment mode/model mismatch")
        if self.mode == "offline":
            if (self.price_basis is not None or self.provenance != "scripted_not_measured" or
                self.roles != RolePlan.offline() or self.judge_model != default_judge_spec()):
                raise ValueError("offline experiment cannot claim live measurements")
        elif (self.price_basis is None or self.provenance != "provider_reported_not_human_verified" or
              self.roles.for_role("judge") != self.judge_model or
              self.judge_model.model == self.roles.for_role("critic").model or
              any(not s.model.startswith("gpt-") for s in self.roles.specs)):
            raise ValueError("live experiment requires reviewed distinct judge and price basis")
        return self

    @property
    def fingerprint(self):
        return digest(self)


def make_offline_plan(seed=SEED):
    return ExperimentPlan(mode="offline", seed=seed, source=source_pins(), budget=BudgetLimits(),
        judge_budget=BudgetLimits(max_model_attempts=2), roles=RolePlan.offline(), judge_model=default_judge_spec(),
        memory_config=MemoryConfig(namespace="batch06"), schedule=slots(seed), provenance="scripted_not_measured")


class RunManifest(Contract):
    plan_digest: Digest
    slot: Slot
    snapshot_digest: Digest | None
    policy: Literal["normal", "forced_rounds"]
    ordinal: int = Field(ge=0, lt=70)
    # Bind exact live grants, not credentials. Offline has no authorization.
    authorization_digest: Digest | None = None

    @model_validator(mode="after")
    def integrity(self):
        if self.policy != ("forced_rounds" if self.slot.arm == "forced" else "normal"):
            raise ValueError("policy must match arm")
        if (self.snapshot_digest is not None) != (self.slot.arm in ("acquisition", "memory_on")):
            raise ValueError("snapshot must match memory condition")
        return self

    @property
    def fingerprint(self):
        return digest(self)


class ScoredDraft(Contract):
    public: PublicCase
    mapping: CaseMapping
    record: JudgeRecord

    @model_validator(mode="after")
    def integrity(self):
        if self.public.case_id != self.mapping.case_id:
            raise ValueError("case mapping mismatch")
        validate_rating(self.public, self.record.rating)
        return self


class RawRun(Contract):
    manifest: RunManifest
    graph: GraphResult
    memory: MemoryRun | None
    writer_usage: UsageSummary
    judged: Seq[ScoredDraft]
    writer_wall_ms: int = Field(ge=0)
    judge_wall_ms: int = Field(ge=0)

    @model_validator(mode="after")
    def integrity(self):
        arm = self.manifest.slot.arm
        report = self.graph.report
        if (report.task_id, report.task_fingerprint) != (self.manifest.slot.task_id, self.manifest.slot.task_fingerprint):
            raise ValueError("wrong run task")
        if self.writer_usage.mode != report.mode:
            raise ValueError("usage mode differs")
        if arm in ("acquisition", "memory_off", "memory_on"):
            if self.memory is None or self.memory.graph != self.graph or self.memory.usage != self.writer_usage:
                raise ValueError("missing memory run")
            if self.memory.enabled != (arm != "memory_off") or self.memory.snapshot_digest != self.manifest.snapshot_digest:
                raise ValueError("memory configuration mismatch")
            if arm == "memory_on" and (self.memory.after_digest != self.memory.snapshot_digest or self.memory.extraction or self.memory.updates):
                raise ValueError("held-out snapshot modified")
        elif self.memory is not None or self.writer_usage != report.usage or self.graph.injected_lessons:
            raise ValueError("unexpected memory use")
        if arm == "forced" and report.stop_reason in ("quality_threshold", "diminishing_returns"):
            raise ValueError("forced policy used normal early stopping")
        expected = () if arm == "acquisition" else tuple(range(len(report.drafts)))
        if tuple(sorted(x.mapping.source_round for x in self.judged)) != expected:
            raise ValueError("missing or duplicate draft assessment")
        for x in self.judged:
            m = x.mapping
            c = next((c for c in report.critiques if c.round == m.source_round), None)
            if (m.task_id != report.task_id or m.source_draft_fingerprint != report.drafts[m.source_round].fingerprint or
                m.writer_usage != report.usage or m.critic_scores != (c.scores if c else None) or
                m.writer_selected != (report.selected_round == m.source_round) or
                (x.record.rating.provenance == "scripted_not_measured") != (report.mode == "offline")):
                raise ValueError("assessment not linked to source run")
        return self

    @property
    def stable_digest(self):
        return digest(stable_projection(self.model_dump(mode="json")))


def stable_projection(value):
    """Only nondeterministic timings excluded; raw captures retain them."""
    if isinstance(value, dict):
        return {k:stable_projection(v) for k,v in value.items()
                if k not in ("elapsed_ms","writer_wall_ms","judge_wall_ms")}
    if isinstance(value, (list, tuple)):
        return [stable_projection(v) for v in value]
    return value


def evaluate_run(plan, slot, ordinal, gateway, *, store=None, frozen=None, judge=None, auth_digest=None):
    """Execute a fresh writer. Judging is post-run, in blinded seeded order.

    Acquisition never calls the judge; only reviewed lesson extraction is used.
    For live mode the caller must supply separately authorized judge dispatch.
    """
    if plan.schedule[ordinal] != slot or gateway.task.id != slot.task_id or gateway.settings.mode != plan.mode:
        raise AdmissionError("experiment_slot_mismatch")
    if gateway.settings.budget != plan.budget or gateway.roles != plan.roles:
        raise AdmissionError("experiment_configuration_mismatch")
    if plan.mode == "live" and (judge is None or auth_digest is None):
        raise AdmissionError("live_experiment_requires_authorization")
    start = perf_counter()
    memory = None
    if slot.arm == "acquisition":
        if store is None or store.config != plan.memory_config:
            raise AdmissionError("acquisition_store_required")
        memory = run_with_memory(gateway, store=store, enabled=True, learn=True,
                                 fixture_review=plan.mode == "offline")
    elif slot.arm == "memory_on":
        if frozen is None or frozen.config != plan.memory_config:
            raise AdmissionError("frozen_snapshot_required")
        memory = run_with_memory(gateway, enabled=True, frozen=frozen)
    elif slot.arm == "memory_off":
        memory = run_with_memory(gateway, enabled=False)
    policy = "forced_rounds" if slot.arm == "forced" else "normal"
    graph = memory.graph if memory else run_writer(gateway, policy=policy)
    writer_ms = round((perf_counter()-start)*1000)
    usage = memory.usage if memory else graph.report.usage
    manifest = RunManifest(plan_digest=plan.fingerprint,slot=slot,ordinal=ordinal,policy=policy,
        snapshot_digest=memory.snapshot_digest if memory else None,authorization_digest=auth_digest)
    start = perf_counter()
    cases = () if slot.arm == "acquisition" else tuple(prepare_case(gateway,graph,i,seed=plan.seed)
                                                       for i in range(len(graph.report.drafts)))
    judged = []
    for case in blinded_order(cases,seed=plan.seed):
        record = judge(gateway,graph,case) if judge else evaluate_case(gateway,graph,case,
            settings=RunSettings(budget=plan.judge_budget),judge_spec=plan.judge_model)
        judged.append(ScoredDraft(public=case.public,mapping=case.mapping,record=record))
    return RawRun(manifest=manifest,graph=graph,memory=memory,writer_usage=usage,judged=tuple(judged),
        writer_wall_ms=writer_ms,judge_wall_ms=round((perf_counter()-start)*1000))


def run_offline_experiment(plan=None):
    plan = ExperimentPlan.model_validate(plan or make_offline_plan())
    if plan.mode != "offline":
        raise AdmissionError("offline_experiment_rejects_live_plan")
    tasks = load_pinned_registry()
    with tempfile.TemporaryDirectory(prefix="day06-batch06-") as directory:
        records=[]; frozen=None; before=None
        for ordinal,slot in enumerate(plan.schedule):
            store = JsonLessonStore(directory,plan.memory_config)
            if slot.arm in ("memory_off","memory_on") and frozen is None:
                frozen=store.freeze()
                before=store.path.read_bytes()
            gateway=ProviderGateway.offline(tasks[slot.task_id],RunSettings(budget=plan.budget),
                experiment_fixtures=slot.arm in ("normal","forced"),
                memory_fixtures=slot.arm not in ("normal","forced"))
            if slot.arm=="memory_on":
                snapshot=store.read_frozen(frozen.fingerprint)
            else:
                snapshot=None
            raw=evaluate_run(plan,slot,ordinal,gateway,store=store if slot.arm=="acquisition" else None,frozen=snapshot)
            records.append(raw)
            if before is not None and store.path.read_bytes()!=before:
                raise AdmissionError("held_out_store_changed")
        return tuple(records),frozen


def write_raw(path, records):
    # Actual timings intentionally retained; canonical digests ignore timing only.
    with Path(path).open("wb") as f, gzip.GzipFile(fileobj=f,mode="wb",filename="",mtime=0) as zipped:
        for record in records:
            zipped.write((record.model_dump_json()+"\n").encode())


def read_raw(path):
    with gzip.open(path,"rt",encoding="utf-8") as f:
        return tuple(RawRun.model_validate_json(line) for line in f)
