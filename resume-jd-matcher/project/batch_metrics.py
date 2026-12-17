"""Per-call accounting; never infer token counts or prices from text or mocks."""
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation
from datetime import date
import json
from pathlib import Path
import re
import threading
from urllib.parse import urlsplit
import time

from extraction import FaultCode, ProviderFault, RetryableResponse, Usage

@dataclass(frozen=True)
class Price:
    model: str
    input_per_million: Decimal
    output_per_million: Decimal
    as_of: str
    source: str

def load_price(path,model):
    """Optional operator-maintained USD pricing snapshot; absent/malformed -> unknown."""
    if not path: return None
    try:
        p=Path(path)
        if p.stat().st_size>32_768: return None
        data=json.loads(p.read_text())
        row=data["models"][model]
        source=urlsplit(data["source"])
        if data["currency"]!="USD" or source.scheme!="https" or not source.hostname or source.username or source.password or source.query or source.fragment or not date.fromisoformat(data["as_of"]):
            return None
        a,b=Decimal(str(row["input_per_million"])),Decimal(str(row["output_per_million"]))
        if not all(x.is_finite() and x>=0 for x in (a,b)): return None
        return Price(model,a,b,data["as_of"],data["source"])
    except (OSError,ValueError,TypeError,KeyError,AttributeError,InvalidOperation): return None

@dataclass(frozen=True)
class Call:
    phase: str
    status: str
    seconds: float
    input_tokens: int | None
    output_tokens: int | None

@dataclass(frozen=True)
class Metrics:
    provider: str
    model: str
    elapsed_seconds: float
    extraction_attempts: int
    validation_retries: int
    attempt_outcomes: tuple[str,...]
    calls: tuple[Call,...]
    blocked: tuple[str,...]
    status: str
    input_tokens: int | None
    output_tokens: int | None
    estimated_usd: str | None
    pricing_as_of: str | None
    pricing_source: str | None

class RunGate:
    """One batch only. Calls already admitted can finish; never retry rate limits."""
    def __init__(self,cancel=None):
        self.cancel=cancel or threading.Event()
        self.limit=threading.Event()
    def blocked(self):
        if self.cancel.is_set(): return "cancelled"
        if self.limit.is_set(): return "rate_limit"
        return None

def count(value):
    return value if isinstance(value,int) and not isinstance(value,bool) and value>=0 else None

def total(calls,attr):
    if not calls: return 0
    values=[getattr(c,attr) for c in calls]
    return sum(values) if all(v is not None for v in values) else None

def estimated_cost(price,inp,out):
    if price is None or inp is None or out is None: return None
    return str((Decimal(inp)*price.input_per_million+Decimal(out)*price.output_per_million)/Decimal(1_000_000))

class Meter:
    """A fresh wrapper per document. No response/input values or exception strings retained."""
    def __init__(self,extractor,rubric,gate,price=None):
        self.extractor=extractor;self.rubric=rubric;self.gate=gate;self.price=price
        self.label=extractor.label
        self.model=getattr(extractor,"model","unknown")
        self.calls=[];self.blocked=[]
        self.start=time.perf_counter()
        # Supported production services use one model, same provider for both phases.
        if rubric is not None and (rubric.label!=self.label or getattr(rubric,"model",self.model)!=self.model):
            raise ValueError("mixed service configuration")

    def _call(self,phase,method,*args):
        reason=self.gate.blocked()
        if reason:
            self.blocked.append(reason)
            raise ProviderFault(FaultCode.RATE_LIMIT if reason=="rate_limit" else FaultCode.PROVIDER)
        start=time.perf_counter()
        usage=Usage();status="provider_failure"
        try:
            result=method(*args);usage=result.usage;status="response"
            return result
        except ProviderFault as error:
            usage=error.usage;status=error.code.value
            if error.code==FaultCode.RATE_LIMIT: self.gate.limit.set()
            raise
        except RetryableResponse as error:
            usage=error.usage;status="invalid_structured_response";raise
        finally:
            self.calls.append(Call(phase,status,time.perf_counter()-start,count(usage.input_tokens),count(usage.output_tokens)))

    def extract_once(self,*args):
        return self._call("extraction",self.extractor.extract_once,*args)

    def propose(self,*args):
        return self._call("rubric",self.rubric.propose,*args)

    def finish(self,result,status):
        calls=tuple(self.calls)
        inp,out=total(calls,"input_tokens"),total(calls,"output_tokens")
        price=self.price if self.price and self.price.model==self.model and self.label=="live_openai" else None
        cost=None
        if calls and price and inp is not None and out is not None:
            cost=estimated_cost(price,inp,out)
        # Allow only safe provider/model labels; unknown arbitrary strings cannot leak through exports.
        label=self.label if self.label in {"scripted_offline","live_openai","httpx_mock","deterministic_test"} else "other_offline"
        model=self.model if isinstance(self.model,str) and re.fullmatch(r"[A-Za-z0-9_.:-]{1,80}",self.model) else "unknown"
        return Metrics(label,model,time.perf_counter()-self.start,len(result.attempts),result.retry_count,
                       tuple(a.status for a in result.attempts),calls,tuple(self.blocked),status,inp,out,cost,price.as_of if cost is not None else None,
                       price.source if cost is not None else None)
