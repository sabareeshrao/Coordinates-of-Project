"""Bounded asynchronous orchestration around the one existing extraction/scoring pipeline."""
import asyncio
from dataclasses import dataclass, field
from pathlib import Path
import threading
import time
import os
import stat

from batch_metrics import Meter, Metrics, RunGate
from documents import MAX_BYTES
from extraction import ExtractionResult, extract_prepared
from privacy import FixtureRegistry, prepare_document
from review import Guidance, gap_guidance
from schemas import Scorecard
from scorecard import assemble_scorecard, rejected, safe_flags, verified_result, full_job_inventory

MAX_DOCUMENTS=50
MAX_BATCH_BYTES=64*1024*1024
MAX_CONCURRENCY=5

@dataclass(frozen=True)
class InputDocument:
    filename: str = field(repr=False)
    data: bytes = field(repr=False)
    input_flag: str | None=None

@dataclass(frozen=True)
class Item:
    review_id: str
    scorecard: Scorecard
    metrics: Metrics
    guidance: tuple[Guidance,...]
    extraction_status: str

@dataclass(frozen=True)
class Batch:
    job_id: str
    job_status: str
    job_flags: tuple[str,...]
    job_metrics: Metrics
    items: tuple[Item,...]
    elapsed_seconds: float
    rate_limit_observed: bool
    cancelled: bool
    peak_document_workers: int=0

def check_batch(job,docs):
    if not 1<=len(docs)<=MAX_DOCUMENTS:
        raise ValueError("document_count_limit")
    if sum(len(x.data) for x in (job,*docs))>MAX_BATCH_BYTES:
        raise ValueError("aggregate_file_limit")

def bounded_input(name,data):
    if len(data)>MAX_BYTES:
        return InputDocument(name,b"","file_too_large")
    return InputDocument(name,data)

def read_local(path):
    """Bounded read, no symlink following or non-regular-file reads."""
    path=Path(path)
    try:
        if path.is_symlink(): return InputDocument("",b"","unsupported_type")
        fd=os.open(path,os.O_RDONLY|getattr(os,"O_NONBLOCK",0)|getattr(os,"O_NOFOLLOW",0))
        with os.fdopen(fd,"rb") as stream:
            if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                return InputDocument("",b"","unsupported_type")
            if os.fstat(stream.fileno()).st_size>MAX_BYTES:
                return InputDocument(path.name,b"","file_too_large")
            return bounded_input(path.name,stream.read(MAX_BYTES+1))
    except OSError:
        return InputDocument("",b"","parser_failure")

def folder_inputs(folder):
    """Nonrecursive, lexical file ordering. Fail closed on aggregate/count limits."""
    path=Path(folder)
    if path.is_symlink() or not path.is_dir(): raise ValueError("folder_unavailable")
    paths=[]
    for p in path.iterdir():
        if p.is_dir() and not p.is_symlink(): continue
        paths.append(p)
        if len(paths)>MAX_DOCUMENTS: raise ValueError("document_count_limit")
    result=[];size=0
    for p in sorted(paths,key=lambda x:x.name):
        item=read_local(p)
        size+=len(item.data)
        if size>MAX_BATCH_BYTES: raise ValueError("aggregate_file_limit")
        result.append(item)
    return result

def prepare_and_extract(doc,meter,registry,kind):
    if doc.input_flag in {"file_too_large","unsupported_type","parser_failure"}:
        return ExtractionResult("LOCAL-REJECTED","failed",(doc.input_flag,)),None
    try:
        prepared=prepare_document(doc.filename,doc.data,registry)
        if prepared.approved and prepared.approved.kind!=kind:
            return ExtractionResult("LOCAL-REJECTED","flagged",("document_kind_mismatch",)),None
        return extract_prepared(prepared,meter,registry=registry),prepared.approved
    except Exception:
        return ExtractionResult("LOCAL-REJECTED","failed",("parser_failure",)),None

def job_phase(doc,extractor,rubric,gate,registry,price):
    meter=Meter(extractor,rubric,gate,price)
    if gate.cancel.is_set():
        result,view=ExtractionResult("LOCAL-REJECTED","flagged",("cancelled",)),None
    else:
        result,view=prepare_and_extract(doc,meter,registry,"job")
    job=verified_result(result,view,"job",registry)
    if job is not None and not full_job_inventory(job,view):
        job=None
        result=ExtractionResult(result.document_id,"flagged",result.flags+("incomplete_job_requirements",),result.attempts,view_id=result.view_id)
    return result,view,job,meter.finish(result,result.status)

def item_phase(index,doc,job_result,job_view,job,extractor,rubric,gate,registry,price):
    review_id=f"DOC-{index+1:03d}"
    meter=Meter(extractor,rubric,gate,price)
    result=ExtractionResult("LOCAL-REJECTED","flagged",())
    try:
        if gate.cancel.is_set():
            card=rejected("LOCAL-REJECTED","LOCAL-REJECTED","flagged",["cancelled"])
        elif job is None:
            # Still parse/flag unsupported files locally, but do not extract using a provider.
            prepared=prepare_document(doc.filename,doc.data,registry) if not doc.input_flag else None
            flags=list(prepared.flags) if prepared else [doc.input_flag]
            result=ExtractionResult("LOCAL-REJECTED","failed" if doc.input_flag or (prepared and prepared.status=="failed") else "flagged",
                                    tuple(flags))
            card=rejected("LOCAL-REJECTED","LOCAL-REJECTED",result.status,safe_flags(result)+["job_unverified"])
        else:
            result,view=prepare_and_extract(doc,meter,registry,"candidate")
            card=assemble_scorecard(result,job_result,view,job_view,meter if rubric is not None else None,registry=registry)
        if "cancelled" in meter.blocked or gate.cancel.is_set():
            # Preserve in-flight measurements but discard any completed assessment after cancellation.
            card=rejected("LOCAL-REJECTED","LOCAL-REJECTED","flagged",["cancelled"],len(result.attempts))
        guidance=gap_guidance(card,job)
    except Exception:
        card=rejected("LOCAL-REJECTED","LOCAL-REJECTED","failed",["item_processing_failure"],len(result.attempts))
        guidance=gap_guidance(card,job)
    return Item(review_id,card,meter.finish(result,card.processing.status),guidance,result.status)

async def drain_on_cancel(future,gate):
    """A repeated cancel request must not release the caller before admitted work drains."""
    gate.cancel.set()
    while not future.done():
        try:
            await asyncio.shield(future)
        except asyncio.CancelledError:
            continue
        except Exception:
            break
    # Retrieve exceptions, if any, without exposing raw exceptions in cancellation.
    if future.done() and not future.cancelled():
        future.exception()

async def process_batch(job_doc,documents,extractor,rubric,*,registry=None,price=None,cancel_event=None,concurrency=MAX_CONCURRENCY):
    """One JD, stable input-order results; cap active document workers at five.

    Cancel cooperatively: stop admission/calls and drain bounded in-flight synchronous workers.
    No background calls after the coroutine exits, including when the caller cancels it.
    """
    docs=tuple(documents)
    check_batch(job_doc,docs)
    if not 1<=concurrency<=MAX_CONCURRENCY: raise ValueError("concurrency_limit")
    registry=registry or FixtureRegistry()
    gate=RunGate(cancel_event)
    start=time.perf_counter()
    job_task=asyncio.create_task(asyncio.to_thread(job_phase,job_doc,extractor,rubric,gate,registry,price))
    try:
        job_result,job_view,job,job_metrics=await asyncio.shield(job_task)
    except asyncio.CancelledError:
        await drain_on_cancel(job_task,gate)
        raise
    sem=asyncio.Semaphore(concurrency)
    active=peak=0
    async def run(index,doc):
        nonlocal active,peak
        async with sem:
            active+=1
            peak=max(peak,active)
            try:
                return await asyncio.to_thread(item_phase,index,doc,job_result,job_view,job,extractor,rubric,gate,registry,price)
            finally:
                active-=1
    group=asyncio.gather(*(run(i,doc) for i,doc in enumerate(docs)))
    try:
        items=await asyncio.shield(group)
    except asyncio.CancelledError:
        await drain_on_cancel(group,gate)
        raise
    return Batch(job_view.document_id if job_view and registry.verify(job_view) else "LOCAL-REJECTED",
                 job_result.status,tuple(safe_flags(job_result)+[f for f in job_result.flags if f in {"cancelled","incomplete_job_requirements","document_kind_mismatch"}]),
                 job_metrics,tuple(items),time.perf_counter()-start,gate.limit.is_set(),gate.cancel.is_set(),peak)

def run_batch(*args,**kwargs):
    return asyncio.run(process_batch(*args,**kwargs))
