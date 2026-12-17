import json
from pathlib import Path

import pytest
from pydantic import ValidationError

from technical_writer.registry import (
    MANIFEST_PATH, MANIFEST_SHA256, TASKS_PATH, RegistryError,
    WritingTask, load_pinned_registry, load_tasks, sha256,
)


def test_pinned_corpus_integrity_and_split():
    registry = load_pinned_registry()
    assert len(registry) == 20
    assert list(registry) == [f"T{i:02d}" for i in range(1, 21)]
    assert sum(t.split == "acquisition" for t in registry.values()) == 10
    assert sum(t.split == "held_out" for t in registry.values()) == 10
    assert len({t.family for t in registry.values()}) == 10
    assert sum(len(t.must_cover) for t in registry.values()) == 100
    assert sha256(MANIFEST_PATH.read_bytes()) == MANIFEST_SHA256
    for i in range(1, 11):
        a, b = registry[f"T{i:02d}"], registry[f"T{i+10:02d}"]
        assert a.family == b.family and a.task != b.task
        assert a.fingerprint() != b.fingerprint()


def test_fingerprint_is_stable_and_content_bound():
    original = load_pinned_registry()["T01"]
    data = original.model_dump(mode="json")
    reverse = dict(reversed(list(data.items())))
    assert WritingTask.model_validate(reverse).fingerprint() == original.fingerprint()
    data["audience"] += " Additional experience."
    assert WritingTask.model_validate(data).fingerprint() != original.fingerprint()


def mutate(tmp_path, transform):
    path = tmp_path / "tasks.jsonl"
    records = [json.loads(line) for line in TASKS_PATH.read_text().splitlines()]
    path.write_text("\n".join(json.dumps(r) for r in transform(records)) + "\n")
    return path


@pytest.mark.parametrize("field,value", [
    ("id", "T99"), ("split", "train"), ("family", "bad family"),
    ("task", " "), ("audience", "bad\nline"),
    ("must_cover", ["same requirement"] * 5),
    ("must_cover", ["short"]), ("must_cover", [0, 1, 2]),
    ("allowed_domains", ["evil.example"]), ("allowed_domains", ["www.postgresql.org.evil.com"]),
    ("allowed_domains", ["https://www.postgresql.org"]), ("allowed_domains", ["www.postgresql.org"] * 2),
    ("expected_answer", "forbidden extra field"),
])
def test_invalid_task_fields(field, value):
    data = load_pinned_registry()["T01"].model_dump(mode="json")
    data[field] = value
    with pytest.raises(ValidationError):
        WritingTask.model_validate(data)


@pytest.mark.parametrize("transform", [
    lambda rows: rows[:-1],
    lambda rows: [rows[1], rows[0], *rows[2:]],
    lambda rows: [rows[0], rows[0], *rows[2:]],
    lambda rows: [dict(rows[0], split="held_out"), *rows[1:]],
    lambda rows: [dict(rows[0], family="transactions"), *rows[1:]],
    lambda rows: [rows[0], dict(rows[1], task=rows[0]["task"]), *rows[2:]],
])
def test_invalid_collection(tmp_path, transform):
    with pytest.raises(RegistryError):
        load_tasks(mutate(tmp_path, transform))


def test_valid_but_changed_task_is_not_admitted(tmp_path):
    changed = mutate(tmp_path, lambda rows: [dict(rows[0], task=rows[0]["task"] + " Include an example."), *rows[1:]])
    assert len(load_tasks(changed)) == 20
    with pytest.raises(RegistryError, match="byte digest mismatch"):
        load_pinned_registry(changed)


def test_rewritten_manifest_cannot_self_authorize(tmp_path):
    path = tmp_path / "manifest.json"
    path.write_bytes(MANIFEST_PATH.read_bytes() + b" ")
    with pytest.raises(RegistryError, match="unreviewed manifest"):
        load_pinned_registry(manifest_path=path)


def test_duplicate_json_keys_rejected(tmp_path):
    path = tmp_path / "tasks.jsonl"
    path.write_text(TASKS_PATH.read_text().replace('"id":"T01"', '"id":"T01","id":"T01"', 1))
    with pytest.raises(RegistryError, match="invalid task record"):
        load_tasks(path)


def test_oversize_and_non_utf8(tmp_path):
    path = tmp_path / "tasks.jsonl"
    path.write_bytes(b"x" * 64001)
    with pytest.raises(RegistryError, match="too large"):
        load_tasks(path)
    path.write_bytes(b"\xff\n")
    with pytest.raises(RegistryError):
        load_tasks(path)


def test_missing_final_newline(tmp_path):
    path = tmp_path / "tasks.jsonl"
    path.write_bytes(TASKS_PATH.read_bytes().rstrip(b"\n"))
    with pytest.raises(RegistryError, match="newline"):
        load_tasks(path)
