"""Local persistent memory with atomic JSON revisions, recovery and frozen snapshots."""
from __future__ import annotations

import json
import os
import tempfile
from contextlib import contextmanager
from pathlib import Path
from typing import Literal
from pydantic import Field, model_validator

from .contracts import Contract, Digest, Seq, digest
from .embeddings import EmbeddingSpec, vector_checked, cosine
from .lesson_schema import Candidate, Review, Scope, StoredLesson, memory_id, normalized_rule

MAX_STORE_BYTES = 16_000_000

class StoreError(RuntimeError):
    pass

class MemoryConfig(Contract):
    namespace: str = Field(pattern=r"^[a-z][a-z0-9_-]{0,39}$")
    embedding: EmbeddingSpec = Field(default_factory=EmbeddingSpec)
    max_lessons: int = Field(default=64, ge=1, le=100)
    dedupe_threshold: float = Field(default=0.90, ge=0.70, le=1.0)
    retrieval_floor: float = Field(default=0.01, ge=0.0, le=1.0)


class MemorySnapshot(Contract):
    schema_version: Literal[1] = 1
    config: MemoryConfig
    revision: int = Field(ge=0)
    lessons: Seq[StoredLesson] = Field(max_length=100)

    @model_validator(mode="after")
    def integrity(self):
        if len(self.lessons)>self.config.max_lessons or len({x.id for x in self.lessons})!=len(self.lessons):
            raise ValueError("store size or identity mismatch")
        seen=set()
        for lesson in self.lessons:
            key=(lesson.scope,lesson.family,normalized_rule(lesson.rule))
            if key in seen: raise ValueError("duplicate canonical rules")
            seen.add(key)
            unit=vector_checked(lesson.vector,self.config.embedding.dimensions)
            if any(abs(a-b)>1e-7 for a,b in zip(unit,lesson.vector,strict=True)):
                raise ValueError("stored embedding not normalized")
            if any(c.origin!=("scripted_fixture" if self.config.embedding.mode=="offline" else "live_model")
                   for c in lesson.contributions):
                raise ValueError("store provenance and embedding mode mismatch")
        return self

    @property
    def fingerprint(self):
        return digest(self)


class UpdateResult(Contract):
    action: Literal["added","exact_merge","similarity_merge","unchanged","capacity_rejected","rejected_duplicate"]
    lesson_id: str | None
    similarity: float | None
    snapshot_digest: Digest


def _read(path, config):
    try:
        if path.stat().st_size>MAX_STORE_BYTES:
            raise ValueError("oversized")
        raw=path.read_bytes()
        def unique(pairs):
            result={}
            for k,v in pairs:
                if k in result: raise ValueError("duplicate key")
                result[k]=v
            return result
        obj=json.loads(raw,object_pairs_hook=unique)
        if set(obj)!={"snapshot","sha256"}: raise ValueError("invalid envelope")
        snapshot=MemorySnapshot.model_validate(obj["snapshot"])
        if snapshot.config!=config or snapshot.fingerprint!=obj["sha256"]:
            raise ValueError("config or digest mismatch")
        return snapshot
    except (OSError,ValueError,TypeError):
        raise StoreError("memory_missing_or_corrupt_or_config_mismatch") from None


def _packed(snapshot):
    raw=(json.dumps({"sha256":snapshot.fingerprint,"snapshot":snapshot.model_dump(mode="json")},
                       ensure_ascii=False,sort_keys=True,separators=(",",":"))+"\n").encode()
    if len(raw)>MAX_STORE_BYTES:
        raise StoreError("memory_snapshot_byte_limit")
    return raw


def _atomic(path,raw):
    fd,tmp=tempfile.mkstemp(prefix=".writing-",dir=path.parent)
    try:
        with os.fdopen(fd,"wb") as stream:
            stream.write(raw);stream.flush();os.fsync(stream.fileno())
        os.replace(tmp,path)
        if os.name=="posix":
            directory=os.open(path.parent,os.O_RDONLY)
            try: os.fsync(directory)
            finally: os.close(directory)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)


class JsonLessonStore:
    def __init__(self,root,config:MemoryConfig):
        self.config=MemoryConfig.model_validate(config)
        self.directory=Path(root)/config.namespace
        self.path=self.directory/"memory.json"
        self.backup=self.directory/"memory.json.bak"
        self.lock=self.directory/".lock"

    @contextmanager
    def _locked(self):
        self.directory.mkdir(parents=True,exist_ok=True)
        # OS advisory lock releases on process death; lock file contains no data.
        with self.lock.open("a+b") as stream:
            if os.name=="nt":
                import msvcrt
                stream.seek(0,os.SEEK_END)
                if stream.tell()==0: stream.write(b"0");stream.flush()
                stream.seek(0)
                msvcrt.locking(stream.fileno(),msvcrt.LK_LOCK,1)
            else:
                import fcntl
                fcntl.flock(stream,fcntl.LOCK_EX)
            try: yield
            finally:
                if os.name=="nt":
                    stream.seek(0);msvcrt.locking(stream.fileno(),msvcrt.LK_UNLCK,1)
                else:
                    fcntl.flock(stream,fcntl.LOCK_UN)

    def inspect(self):
        # Atomic replacement lets readers observe either complete version.
        # Missing primary with existing backup is corruption, never empty state.
        if not self.path.exists() and not self.backup.exists():
            return MemorySnapshot(config=self.config,revision=0,lessons=())
        return _read(self.path,self.config)

    def _save(self,old,lessons):
        new=MemorySnapshot(config=self.config,revision=old.revision+1,lessons=tuple(lessons))
        old_raw,new_raw=_packed(old),_packed(new)
        try:
            _atomic(self.backup,old_raw)
            _atomic(self.path,new_raw)
        except OSError:
            raise StoreError("atomic_memory_write_failed") from None
        return new

    def recover(self):
        """Explicit rollback to last known valid backup; do not mask corruption."""
        with self._locked():
            old=_read(self.backup,self.config)
            try:
                current=self.inspect()
            except StoreError:
                current=None
            if current is not None:
                raise StoreError("recovery_requires_invalid_primary")
            _atomic(self.path,_packed(old))
            return old

    def upsert(self,candidate:Candidate,vector,*,scope:Scope="family",review:Review=Review()):
        candidate=Candidate.model_validate(candidate)
        review=Review.model_validate(review)
        if scope not in ("family","global") or (scope=="global" and review.status!="approved"):
            raise StoreError("global_scope_requires_approval")
        if review.reviewer=="fixture_policy":
            from .memory_fixtures import fixture_review
            if (scope,review)!=fixture_review(candidate):
                raise StoreError("invalid_fixture_review")
        if candidate.origin!=("scripted_fixture" if self.config.embedding.mode=="offline" else "live_model"):
            raise StoreError("store_mode_mismatch")
        family="general" if scope=="global" else candidate.family
        v=vector_checked(vector,self.config.embedding.dimensions)
        with self._locked():
            old=self.inspect()
            comparable=[l for l in old.lessons if (l.scope,l.family)==(scope,family)]
            exact=next((l for l in comparable if normalized_rule(l.rule)==normalized_rule(candidate.rule)),None)
            if exact and exact.review.status=="rejected":
                return UpdateResult(action="rejected_duplicate",lesson_id=exact.id,similarity=1.0,snapshot_digest=old.fingerprint)
            match=exact
            score=1.0 if exact else None
            if not match:
                # Approximate consolidation only among equally reviewed rules.
                # Never use an unreviewed paraphrase to silently extend approval.
                similar=[(cosine(l.vector,v),l) for l in comparable if l.review.status==review.status!="rejected"]
                similar.sort(key=lambda pair:(-pair[0],pair[1].id))
                if similar and similar[0][0]>=self.config.dedupe_threshold:
                    score,match=similar[0]
            if match:
                if candidate.fingerprint in {c.fingerprint for c in match.contributions}:
                    return UpdateResult(action="unchanged",lesson_id=match.id,similarity=score,snapshot_digest=old.fingerprint)
                if len(match.contributions)>=40:
                    return UpdateResult(action="capacity_rejected",lesson_id=match.id,similarity=score,snapshot_digest=old.fingerprint)
                # Exact wording can add provenance without escalating prior review.
                # Approximate approved merges require both candidate and canonical rule reviewed.
                contributions=(*match.contributions,candidate)
                data=match.model_dump()
                data.update(contributions=contributions,support_count=len({s.task_id for c in contributions for s in c.sources}))
                updated=StoredLesson.model_validate(data)
                new=self._save(old,[updated if l.id==match.id else l for l in old.lessons])
                return UpdateResult(action="exact_merge" if exact else "similarity_merge",lesson_id=match.id,
                                    similarity=score,snapshot_digest=new.fingerprint)
            if len(old.lessons)>=self.config.max_lessons:
                return UpdateResult(action="capacity_rejected",lesson_id=None,similarity=None,snapshot_digest=old.fingerprint)
            item=StoredLesson(id=memory_id(candidate.rule,scope,family),rule=candidate.rule,scope=scope,family=family,
                review=review,contributions=(candidate,),support_count=1,vector=v)
            new=self._save(old,(*old.lessons,item))
            return UpdateResult(action="added",lesson_id=item.id,similarity=None,snapshot_digest=new.fingerprint)

    def review(self,lesson_id,decision:Review,*,expected_digest,scope=None):
        decision=Review.model_validate(decision)
        if decision.reviewer!="operator" or decision.status=="pending":
            raise StoreError("explicit_operator_review_required")
        with self._locked():
            old=self.inspect()
            if old.fingerprint!=expected_digest: raise StoreError("stale_snapshot")
            item=next((l for l in old.lessons if l.id==lesson_id),None)
            if item is None: raise StoreError("unknown_lesson")
            target_scope=scope or item.scope
            if target_scope not in ("family","global") or (target_scope!=item.scope and decision.status!="approved"):
                raise StoreError("scope_change_requires_approval")
            families={c.family for c in item.contributions}
            if target_scope=="family" and len(families)!=1:
                raise StoreError("cannot_narrow_multifamily_lesson")
            family="general" if target_scope=="global" else next(iter(families))
            identity=memory_id(item.rule,target_scope,family)
            if any(l.id!=item.id and (l.scope,l.family,normalized_rule(l.rule))==(target_scope,family,normalized_rule(item.rule)) for l in old.lessons):
                raise StoreError("scope_change_conflicts_with_existing_rule")
            new=StoredLesson.model_validate({**item.model_dump(),"review":decision,"scope":target_scope,
                                            "family":family,"id":identity})
            return self._save(old,[new if l.id==item.id else l for l in old.lessons])

    def reset(self,*,namespace,expected_digest):
        with self._locked():
            old=self.inspect()
            if namespace!=self.config.namespace or expected_digest!=old.fingerprint:
                raise StoreError("reset_requires_exact_namespace_and_snapshot")
            return self._save(old,())

    def freeze(self):
        """Save a content-addressed immutable snapshot; future writes cannot alter it."""
        with self._locked():
            snapshot=self.inspect()
            directory=self.directory/"snapshots"
            directory.mkdir(exist_ok=True)
            path=directory/(snapshot.fingerprint+".json")
            if path.exists():
                if _read(path,self.config)!=snapshot: raise StoreError("frozen_snapshot_mismatch")
            else: _atomic(path,_packed(snapshot))
            return snapshot

    def read_frozen(self,fingerprint):
        if not isinstance(fingerprint,str) or len(fingerprint)!=64 or any(c not in "0123456789abcdef" for c in fingerprint):
            raise StoreError("invalid_snapshot_identity")
        snapshot=_read(self.directory/"snapshots"/(fingerprint+".json"),self.config)
        if snapshot.fingerprint!=fingerprint: raise StoreError("frozen_snapshot_mismatch")
        return snapshot
