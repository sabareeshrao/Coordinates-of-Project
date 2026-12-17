"""Load and verify the exact public synthetic benchmark, never an arbitrary live prompt."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

ROOT = Path(__file__).resolve().parents[2]
TASKS_PATH = ROOT / "evals" / "tasks.jsonl"
MANIFEST_PATH = ROOT / "evals" / "manifest.json"
# Registry digest is a reviewed, checked-in pin, not derived at admission time.
# The manifest is verified against this pin before trusting any row fingerprint.
MANIFEST_SHA256 = "60ddbd3f37f2adb4c12f09868e7508a555a7323bc9ccab0a18f662f435ee5e02"
TASK_IDS = tuple(f"T{i:02d}" for i in range(1, 21))
DOMAIN_RE = re.compile(r"(?=.{1,253}$)(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,63}$")
ALLOWED_PUBLIC_DOMAINS = frozenset((
    "faiss.ai", "github.com", "www.postgresql.org", "pgvector.org",
    "redis.io", "aws.amazon.com", "docs.aws.amazon.com", "kafka.apache.org",
    "www.rabbitmq.com", "sre.google", "grpc.io", "kubernetes.io",
    "scikit-learn.org", "developers.google.com", "www.elastic.co",
    "docs.opensearch.org", "docs.langchain.com", "sbert.net",
    "opentelemetry.io", "prometheus.io",
))


class RegistryError(ValueError):
    """An invalid or changed benchmark cannot be admitted."""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def clean_text(value: str) -> str:
    if value != value.strip() or not value or any(ord(ch) < 32 or ord(ch) == 127 for ch in value):
        raise ValueError("text must be nonblank, trimmed and free of control characters")
    return value


class WritingTask(BaseModel):
    """A synthetic benchmark topic and evaluation requirements, not an answer key."""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)
    id: str = Field(pattern=r"^T(?:0[1-9]|1[0-9]|20)$")
    split: Literal["acquisition", "held_out"]
    family: str = Field(pattern=r"^[a-z]+(?:-[a-z]+)*$", max_length=40)
    task: str = Field(min_length=20, max_length=600)
    audience: str = Field(min_length=10, max_length=300)
    must_cover: tuple[str, ...] = Field(min_length=3, max_length=8)
    allowed_domains: tuple[str, ...] = Field(min_length=1, max_length=6)

    @field_validator("task", "audience")
    @classmethod
    def validate_text(cls, value: str) -> str:
        return clean_text(value)

    @field_validator("must_cover", "allowed_domains", mode="before")
    @classmethod
    def tuple_from_json(cls, value: object) -> object:
        # JSON arrays are expected; direct Python tuples are also immutable.
        if isinstance(value, list):
            return tuple(value)
        return value

    @field_validator("must_cover")
    @classmethod
    def validate_requirements(cls, values: tuple[str, ...]) -> tuple[str, ...]:
        for value in values:
            clean_text(value)
            if not 5 <= len(value) <= 240:
                raise ValueError("requirement length out of bounds")
        if len({value.casefold() for value in values}) != len(values):
            raise ValueError("duplicate requirement")
        return values

    @field_validator("allowed_domains")
    @classmethod
    def validate_domains(cls, values: tuple[str, ...]) -> tuple[str, ...]:
        if len(set(values)) != len(values):
            raise ValueError("duplicate source domain")
        for value in values:
            if not DOMAIN_RE.fullmatch(value) or value not in ALLOWED_PUBLIC_DOMAINS:
                raise ValueError("unapproved public source domain")
        return values

    def fingerprint(self) -> str:
        """Stable digest of all task content, including the audience and domain scope."""
        payload = json.dumps(self.model_dump(mode="json"), sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        return sha256(payload.encode("utf-8"))


def unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            raise RegistryError("duplicate JSON key")
        result[key] = value
    return result


def _read_limited(path: Path, cap: int) -> bytes:
    with path.open("rb") as handle:
        raw = handle.read(cap + 1)
    if len(raw) > cap:
        raise RegistryError("registry artifact too large")
    return raw


def load_tasks(path: Path = TASKS_PATH) -> tuple[WritingTask, ...]:
    """Validate exact order, equal split, uniqueness, paired topic families and text schema."""
    return _parse_tasks(_read_limited(path, 64_000))


def _parse_tasks(raw: bytes) -> tuple[WritingTask, ...]:
    if not raw.endswith(b"\n"):
        raise RegistryError("missing final newline")
    try:
        tasks = tuple(
            WritingTask.model_validate(json.loads(line, object_pairs_hook=unique_object))
            for line in raw.decode("utf-8").splitlines()
        )
    except (UnicodeError, ValueError) as error:
        raise RegistryError("invalid task record") from error
    if tuple(task.id for task in tasks) != TASK_IDS:
        raise RegistryError("expected exactly T01–T20 in order")
    if len({task.task.casefold() for task in tasks}) != 20:
        raise RegistryError("duplicate task text")
    if any(task.split != ("acquisition" if i < 10 else "held_out") for i, task in enumerate(tasks)):
        raise RegistryError("incorrect acquisition/held-out split")
    if len({task.family for task in tasks[:10]}) != 10 or (
        tuple(task.family for task in tasks[:10]) != tuple(task.family for task in tasks[10:])
    ):
        raise RegistryError("expected one distinct matched family per acquisition/held-out pair")
    return tasks


def load_pinned_registry(
    path: Path = TASKS_PATH, manifest_path: Path = MANIFEST_PATH,
) -> dict[str, WritingTask]:
    """Verify the manifest itself, raw file bytes and every task fingerprint."""
    manifest_raw = _read_limited(manifest_path, 32_000)
    if sha256(manifest_raw) != MANIFEST_SHA256:
        raise RegistryError("unreviewed manifest")
    manifest = json.loads(manifest_raw, object_pairs_hook=unique_object)
    if manifest["schema_version"] != 1 or manifest["task_count"] != 20:
        raise RegistryError("invalid manifest contract")
    raw = _read_limited(path, 64_000)
    if sha256(raw) != manifest["tasks_sha256"]:
        raise RegistryError("benchmark byte digest mismatch")
    tasks = _parse_tasks(raw)
    fingerprints = {task.id: task.fingerprint() for task in tasks}
    if fingerprints != manifest["task_fingerprints"]:
        raise RegistryError("task fingerprint mismatch")
    return {task.id: task for task in tasks}
