"""Single bounded gateway with request/attempt provenance and no live-to-fictional fallback."""
from __future__ import annotations

import json
import logging
import multiprocessing
import os
import queue
import tempfile
import threading
import time
import uuid
from contextlib import redirect_stdout, redirect_stderr
from datetime import datetime
from pathlib import Path
from typing import Annotated, Literal

from pydantic import Field, field_validator, model_validator

from data_contracts import Contract, Identity, canonical_json, require_id, stable_id, utc
from provider_contracts import (
    Capture, FailureCode, ProviderFailure, ProviderRequest, RETRYABLE, RuntimePolicy,
    SourceGrant, VERSIONS, canonical_model, load_local_grants, now_utc,
)
from provider_adapters import FixtureAdapter, LiveAdapter, authorize, classify_error, reset_http_attempts, http_attempts
from provider_cache import DiskCache

Disposition = Literal["received","no_results","unverified","live_disabled","permission","authentication","unsupported",
    "malformed","oversized","timeout","rate_limit","quota","transient","cancelled","look_ahead","identity_mismatch","internal"]
CacheRead = Literal["not_checked","disabled","miss","hit","expired","invalid","unavailable"]
CacheWrite = Literal["not_attempted","disabled","stored","evicted","oversized","expired","invalid","unavailable"]
EventKind = Literal["fixture_fetch","market_fetch","news_query","cache_hit","failed_retrieval","blocked","cancelled","model_call"]


class AttemptEvent(Contract):
    attempt_id: Identity
    call_id: Identity
    ordinal: Annotated[int, Field(ge=1,le=4)]
    kind: Literal["fixture_fetch","market_fetch","news_query"]
    started_at: datetime
    ended_at: datetime
    status: Disposition
    retry_delay_seconds: Annotated[float, Field(ge=0,le=30)] | None = None
    sdk_requests_started: Annotated[int, Field(ge=0,le=32)] | None = None

    _utc = field_validator("started_at","ended_at")(utc)

    @model_validator(mode="after")
    def shape(self):
        require_id(self.attempt_id,stable_id("attempt",self.call_id,self.ordinal))
        if self.kind=="fixture_fetch" and self.sdk_requests_started not in (None,0):
            raise ValueError("Fixture cannot assert real HTTP requests")
        if self.started_at>self.ended_at or (self.retry_delay_seconds is not None and self.status not in RETRYABLE):
            raise ValueError("Invalid attempt lifecycle")
        return self


class RequestAudit(Contract):
    """Safe metadata only; live audit is local. No raw messages or credentials."""
    call_id: Identity
    request: ProviderRequest
    tool: str
    provider_version: str
    source_locator: str
    source_id: Identity
    started_at: datetime
    ended_at: datetime
    status: Disposition
    kind: EventKind
    provenance_id: Identity
    source_retrieved_at: datetime | None = None
    cache_accessed_at: datetime | None = None
    capture_id: Identity | None = None
    cache_read: CacheRead = "not_checked"
    cache_write: CacheWrite = "not_attempted"
    attempts: tuple[AttemptEvent,...]=()

    _utc=field_validator("started_at","ended_at","source_retrieved_at","cache_accessed_at")(lambda v: utc(v) if v else None)

    @model_validator(mode="after")
    def shape(self):
        r=self.request
        require_id(self.source_id,r.source().source_id)
        require_id(self.provenance_id,stable_id("transportprov",self.call_id,r.request_hash,self.status,self.capture_id))
        if self.tool!=r.tool or self.source_locator!=r.locator or self.provider_version!=VERSIONS[r.provider] or self.started_at>self.ended_at:
            raise ValueError("Audit identity mismatch")
        success=self.status in ("received","no_results","unverified")
        # no_results can originate from an SDK exception with no captured body.
        if self.status!="no_results" and success!=(self.capture_id is not None):
            raise ValueError("Audit capture/status contradiction")
        if (self.capture_id is None)!=(self.source_retrieved_at is None):
            raise ValueError("Missing capture retrieval identity")
        if self.source_retrieved_at is not None and self.source_retrieved_at>self.ended_at:
            raise ValueError("Capture retrieved after terminal event")
        if self.cache_read=="hit":
            if self.kind!="cache_hit" or self.cache_accessed_at is None or self.attempts or self.capture_id is None:
                raise ValueError("Cache hit cannot assert new attempt")
        elif self.kind=="cache_hit" or self.cache_accessed_at is not None:
            raise ValueError("Unexpected cache hit")
        if tuple(a.ordinal for a in self.attempts)!=tuple(range(1,len(self.attempts)+1)) or any(
            a.call_id!=self.call_id or a.started_at<self.started_at or a.ended_at>self.ended_at for a in self.attempts):
            raise ValueError("Attempt inventory mismatch")
        expected={"fixture":"fixture_fetch","yfinance":"market_fetch","tavily":"news_query"}[r.provider]
        if not self.call_id.startswith("call_") or any(a.kind!=expected for a in self.attempts):
            raise ValueError("Attempt kind or call identity mismatch")
        if any(a.ended_at>b.started_at or a.retry_delay_seconds is None for a,b in zip(self.attempts,self.attempts[1:])):
            raise ValueError("Overlapping or non-retry attempt")
        if self.kind==expected and (not self.attempts or self.capture_id is None or self.attempts[-1].status!=self.status):
            raise ValueError("Successful fetch needs terminal capture and matching attempt")
        if self.kind=="blocked" and (self.attempts or self.capture_id):
            raise ValueError("Blocked request cannot claim a fetch")
        if self.kind=="failed_retrieval" and (not self.attempts or self.capture_id):
            raise ValueError("Failed retrieval needs a failed attempt and no capture")
        if self.kind in ("fixture_fetch","market_fetch","news_query") and self.kind!=expected:
            raise ValueError("Incorrect provider event kind")
        if self.kind=="model_call":
            raise ValueError("Model calls are reserved for later orchestration, never provider events")
        return self


class ProviderResult(Contract):
    audit: RequestAudit
    capture: Capture | None = None

    @model_validator(mode="after")
    def shape(self):
        if self.audit.capture_id!=(self.capture.capture_id if self.capture else None) or (
            self.capture is not None and (self.capture.status!=self.audit.status or self.capture.retrieved_at!=self.audit.source_retrieved_at or self.capture.request_hash!=self.audit.request.request_hash or self.capture.source.source_id!=self.audit.source_id)):
            raise ValueError("Result/audit capture mismatch")
        return self


def _worker(connection,adapter,request,policy,grant,timeout,scratch):
    # Child receives only trusted, local Python adapter/config. Parent receives
    # bounded JSON bytes, never pickle data from provider. SDK logs suppressed.
    try:
        with open(os.devnull,"w") as sink,redirect_stdout(sink),redirect_stderr(sink):
            logging.disable(logging.CRITICAL)
            if os.name=="posix":
                import resource
                # Bound SDK allocations even when an SDK materializes wire data.
                if hasattr(resource,"RLIMIT_AS"):
                    soft,hard=resource.getrlimit(resource.RLIMIT_AS)
                    cap=4*1024**3
                    if hard!=resource.RLIM_INFINITY:
                        cap=min(cap,hard)
                    if soft==resource.RLIM_INFINITY or soft>cap:
                        resource.setrlimit(resource.RLIMIT_AS,(cap,hard))
            reset_http_attempts()
            try:
                capture=adapter.fetch(request,policy,grant,timeout,scratch)
                body=canonical_json({"capture":capture.model_dump(mode="json"),"sdk_requests_started":http_attempts()}).encode("utf-8")
                if len(body)>policy.max_payload_bytes+128:
                    raise ProviderFailure("oversized")
            except Exception as error:
                problem=classify_error(error)
                body=canonical_json({"error":problem.code,"retry_after":problem.retry_after_seconds,"sdk_requests_started":http_attempts()}).encode("utf-8")
            connection.send_bytes(body)
    finally:
        connection.close()


class ProcessRunner:
    """Spawn one isolated attempt, enforce wall deadline/cancellation by terminating it."""
    def run(self,adapter,request,policy,grant,timeout,cancel):
        if cancel.is_set():
            raise ProviderFailure("cancelled")
        deadline=time.monotonic()+timeout
        ctx=multiprocessing.get_context("spawn")
        receiver,sender=ctx.Pipe(duplex=False)
        proc=None
        try:
            with tempfile.TemporaryDirectory(prefix="equity-sdk-") as scratch:
                proc=ctx.Process(target=_worker,args=(sender,adapter,request,policy,grant,timeout,scratch),daemon=True)
                proc.start()
                sender.close()
                messages=queue.Queue(maxsize=1)
                def receive():
                    try:
                        messages.put(("body",receiver.recv_bytes(maxlength=policy.max_payload_bytes+128)))
                    except EOFError:
                        messages.put(("error","internal"))
                    except OSError:
                        messages.put(("error","oversized"))
                reader=threading.Thread(target=receive,daemon=True)
                reader.start()
                try:
                    while True:
                        if cancel.is_set():
                            raise ProviderFailure("cancelled")
                        remaining=deadline-time.monotonic()
                        if remaining<=0:
                            raise ProviderFailure("timeout")
                        try:
                            label,value=messages.get(timeout=min(.025,remaining))
                        except queue.Empty:
                            continue
                        if cancel.is_set():
                            raise ProviderFailure("cancelled")
                        if time.monotonic()>=deadline:
                            raise ProviderFailure("timeout")
                        if label=="error":
                            raise ProviderFailure(value)
                        packet=json.loads(value)
                        if "error" in packet:
                            raise ProviderFailure(packet["error"],packet["retry_after"],packet["sdk_requests_started"])
                        return Capture.model_validate_json(canonical_json(packet["capture"])),packet["sdk_requests_started"]
                finally:
                    if proc.is_alive():
                        proc.terminate()
                    proc.join(.3)
                    if proc.is_alive():
                        proc.kill()
                        proc.join(.3)
                    reader.join(.3)
                    if not proc.is_alive():
                        proc.close()
        finally:
            receiver.close()
            sender.close()


class ProviderGateway:
    def __init__(self,policy=None,cache=None,grants=None,fixture=None,live=None,runner=None):
        self.policy=policy or RuntimePolicy.from_config()
        self.cache=cache if cache is not None else DiskCache(self.policy)
        self.grants=tuple(grants) if grants is not None else load_local_grants() if self.policy.mode=="live" and self.policy.live_authorized else ()
        self.fixture=fixture
        self.live=live or LiveAdapter()
        self.runner=runner or ProcessRunner()

    def _grant(self,request,at):
        matches=[g for g in self.grants if g.matches(request,at)]
        if len(matches)>1:
            raise ProviderFailure("permission")
        return matches[0] if matches else None

    def execute(self,request: ProviderRequest,cancel=None,call_id=None):
        # Revalidate even model_construct/model_copy bypasses in trusted Python.
        request=ProviderRequest.model_validate(request)
        cancel=cancel or threading.Event()
        policy=self.policy
        call_id=call_id or stable_id("call",uuid.uuid4().hex,request.request_hash)
        started=now_utc()
        deadline=time.monotonic()+policy.total_deadline_seconds
        attempts=[]
        capture=None
        read="not_checked"
        write="not_attempted"
        kind={"fixture":"fixture_fetch","yfinance":"market_fetch","tavily":"news_query"}[request.provider]
        status=None
        try:
            if cancel.is_set():
                raise ProviderFailure("cancelled")
            grant=self._grant(request,started)
            authorize(request,policy,grant,started)
            capture,read=self.cache.get(request,grant,started,timeout=max(.01,deadline-time.monotonic()))
            if cancel.is_set():
                capture=None
                if read=="hit": read="not_checked"
                raise ProviderFailure("cancelled")
            if time.monotonic()>=deadline:
                capture=None
                if read=="hit": read="not_checked"
                raise ProviderFailure("timeout")
            if capture is not None:
                try:
                    authorize(request,policy,grant,now_utc())
                    capture.check_for(request,now_utc(),policy.max_payload_bytes,grant)
                except Exception:
                    capture=None
                    read="invalid"
                    raise
                kind="cache_hit"
                status=capture.status
            else:
                # Lazily build deterministic fixture only after authorization.
                if request.provider=="fixture" and self.fixture is None:
                    self.fixture=FixtureAdapter.from_generated()
                adapter=self.fixture if request.provider=="fixture" else self.live
                for ordinal in range(1,policy.max_attempts+1):
                    # Recheck time-limited grant before *every* attempt.
                    if cancel.is_set():
                        raise ProviderFailure("cancelled")
                    remaining=deadline-time.monotonic()
                    if remaining<=0:
                        raise ProviderFailure("timeout")
                    authorize(request,policy,grant,now_utc())
                    attempt_start=now_utc()
                    retry_delay=None
                    sdk_count=0 if request.provider=="fixture" else None
                    try:
                        outcome=self.runner.run(adapter,request,policy,grant,min(policy.request_timeout_seconds,remaining),cancel)
                        if isinstance(outcome,tuple):
                            capture,sdk_count=outcome
                        else:
                            capture=outcome # controlled test runner, not actual SDK transport
                        if cancel.is_set():
                            raise ProviderFailure("cancelled")
                        if time.monotonic()>=deadline:
                            raise ProviderFailure("timeout")
                        capture=Capture.model_validate(capture)
                        capture.check_for(request,now_utc(),policy.max_payload_bytes,grant)
                        status=capture.status
                    except Exception as error:
                        capture=None
                        problem=classify_error(error)
                        status=problem.code
                        if problem.sdk_requests_started is not None:
                            sdk_count=problem.sdk_requests_started
                        if status in policy.retry_classes and ordinal<policy.max_attempts:
                            delay=min(policy.max_backoff_seconds,policy.backoff_seconds*2**(ordinal-1))
                            hint=problem.retry_after_seconds
                            if hint is not None:
                                # Never retry earlier than vendor's Retry-After.
                                if not isinstance(hint,int) or hint<0 or hint>policy.max_backoff_seconds:
                                    delay=None
                                else:
                                    delay=max(delay,hint)
                            if delay is not None and delay<deadline-time.monotonic():
                                retry_delay=float(delay)
                    event=AttemptEvent(attempt_id=stable_id("attempt",call_id,ordinal),call_id=call_id,
                        ordinal=ordinal,kind=kind,started_at=attempt_start,ended_at=now_utc(),status=status,retry_delay_seconds=retry_delay,sdk_requests_started=sdk_count)
                    attempts.append(event)
                    if capture is not None:
                        if cancel.is_set():
                            raise ProviderFailure("cancelled")
                        write=self.cache.put(request,capture,grant,now_utc(),timeout=max(.01,deadline-time.monotonic()))
                        break
                    if retry_delay is None:
                        break
                    if cancel.wait(retry_delay):
                        raise ProviderFailure("cancelled")
        except Exception as error:
            capture=None
            status=classify_error(error).code
        if capture is not None and cancel.is_set():
            capture=None
            status="cancelled"
            if read=="hit": read="not_checked"
        if capture is None:
            kind="cancelled" if status=="cancelled" else "failed_retrieval" if attempts else "blocked"
        ended=now_utc()
        audit=RequestAudit(call_id=call_id,request=request,tool=request.tool,provider_version=VERSIONS[request.provider],
            source_locator=request.locator,source_id=request.source().source_id,started_at=started,ended_at=ended,
            status=status,kind=kind,provenance_id=stable_id("transportprov",call_id,request.request_hash,status,capture.capture_id if capture else None),
            source_retrieved_at=capture.retrieved_at if capture else None,cache_accessed_at=ended if kind=="cache_hit" else None,
            capture_id=capture.capture_id if capture else None,cache_read=read,cache_write=write,attempts=tuple(attempts))
        return ProviderResult(audit=audit,capture=capture)
