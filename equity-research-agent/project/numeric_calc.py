"""Finite two-operand financial DSL. Never evaluates Python or model-authored code."""
from __future__ import annotations

from datetime import timedelta
from decimal import Decimal, DecimalException, ROUND_HALF_EVEN, localcontext
import re
from typing import Literal

from pydantic import Field, model_validator

from data_contracts import (CalculatedMetric, Contract, DateWindow, Digest, FiscalPeriod,
    Identity, InputReference, MetricContext, Observation, Quantity, SCALE_FACTORS,
    canonical_json, check_calculation_context, digest_text, stable_id)
from historical_tools import FinancialHistory, PriceHistory
from peer_tools import METRICS, _calculate, BLOCKING

OPS = (*METRICS, "revenue_cagr", "price_return", "benchmark_return", "relative_return")
PATTERN = re.compile(r"(" + "|".join(OPS) + r")\(((?:obs|calc)_[0-9a-f]{64}),((?:obs|calc)_[0-9a-f]{64})\)", re.ASCII)
MAX_EXPRESSION = 180
QUANTUM = Decimal("0.000000000001")
Status = Literal["available","invalid","missing","unverified","inapplicable","stale"]
Reason = Literal["invalid_expression","explicit_context_required","unknown_tool_or_input",
    "context_mismatch","incompatible_input_basis","source_inputs_missing","unverified_source",
    "nonpositive_denominator","nonpositive_valuation","stale_valuation_point","stale_fiscal_period",
    "stale_source_input","numeric_precision_limit","noncontiguous_annual_history","nonpositive_endpoint",
    "alignment_required","incompatible_alignment","wrong_alignment_inputs"]

class CalcRequest(Contract):
    expression: str = Field(max_length=MAX_EXPRESSION)
    context: MetricContext
    input_tool_ids: tuple[Identity, Identity]
    alignment_id: Identity | None = None

    @model_validator(mode="after")
    def syntax(self):
        if len(self.expression)>MAX_EXPRESSION or not PATTERN.fullmatch(self.expression):
            raise ValueError("Only named operation(approved_id,approved_id) is supported")
        return self

class RejectedExpression(Contract):
    length: int = Field(ge=0)
    sha256: Digest | None = None

class CalcResult(Contract):
    request: CalcRequest | None = None
    rejected: RejectedExpression | None = None
    status: Status
    reason: Reason | None = None
    calculation: CalculatedMetric | None = None
    annual_chain: tuple[Identity,...] = ()

    @model_validator(mode="after")
    def shape(self):
        if (self.request is None)==(self.rejected is None):
            raise ValueError("Exactly one accepted or rejected request record")
        if self.status=="available":
            if self.request is None or self.reason is not None or self.calculation is None or (
                self.calculation.context!=self.request.context or self.calculation.status!="available"):
                raise ValueError("Available calculation requires exact context and value")
            match=PATTERN.fullmatch(self.request.expression)
            if tuple(r.record_id for r in self.calculation.inputs)!=match.groups()[1:]:
                raise ValueError("Expression and result operands differ")
            if (bool(self.annual_chain)!=(self.calculation.operation=="cagr") or
                self.annual_chain and (not 2<=len(self.annual_chain)<=5 or
                    (self.annual_chain[0],self.annual_chain[-1])!=match.groups()[1:])):
                raise ValueError("Invalid fiscal chain")
        elif self.calculation is not None or self.reason is None or self.annual_chain:
            raise ValueError("Failure must not materialize a quantity or fiscal chain")
        return self

def reject_expression(expression):
    # No arbitrary user/model input, secrets or enormous strings in artifacts.
    length=len(expression) if isinstance(expression,str) else 0
    return CalcResult(rejected=RejectedExpression(length=length,
        sha256=digest_text(expression) if isinstance(expression,str) and length<=MAX_EXPRESSION and expression.isascii() else None),
        status="invalid", reason="explicit_context_required" if isinstance(expression,str) and
        length<=MAX_EXPRESSION and PATTERN.fullmatch(expression) else "invalid_expression")

def scaled(o):
    return o.quantity.amount*SCALE_FACTORS[o.quantity.scale]

def make_metric(context,operation,roles,operands,value,securities):
    rounded=value.quantize(QUANTUM,rounding=ROUND_HALF_EVEN)
    if not value.is_finite() or rounded==0 and value!=0:
        raise ValueError("Precision limit")
    quantity=Quantity(amount=rounded,unit="ratio")
    fields=dict(context=context.model_dump(mode="json"),operation=operation,
        inputs=[InputReference(role=role,record_id=(o.observation_id if isinstance(o,Observation) else o.calculation_id),
            kind="observation" if isinstance(o,Observation) else "calculation").model_dump(mode="json")
            for role,o in zip(roles,operands,strict=True)], method_version="1.0",status="available",
        quantity=quantity.model_dump(mode="json"),reason=None)
    fingerprint=digest_text(canonical_json(fields))
    result=CalculatedMetric.model_validate_json(canonical_json(dict(fields,content_sha256=fingerprint,
        calculation_id=stable_id("calc",fingerprint))))
    check_calculation_context(result,operands,securities)
    return result

def evaluate(request, by_tool, alignments, bundle, values_from):
    """Only values emitted by explicitly referenced earlier tool invocations enter the calculator."""
    if not isinstance(request,CalcRequest):
        return reject_expression(request)
    req=CalcRequest.model_validate(request)
    op,left,right=PATTERN.fullmatch(req.expression).groups()
    def fail(reason,status="invalid"):
        return CalcResult(request=req,status=status,reason=reason)
    if req.context.metric!=op or left==right:
        return fail("context_mismatch")
    records=[by_tool.get(i) for i in req.input_tool_ids]
    if any(r is None for r in records):
        return fail("unknown_tool_or_input")
    a,b=(values_from(record.output).get(i) for record,i in zip(records,(left,right),strict=True))
    if not all(isinstance(o,CalculatedMetric if op=="relative_return" else Observation) for o in (a,b)):
        return fail("unknown_tool_or_input")
    if any(o.status=="stale" for o in (a,b)):
        return fail("stale_source_input","stale")
    if any(o.status in ("unverified","failed","unsupported") for o in (a,b)):
        return fail("unverified_source","unverified")
    if any(o.status!="available" or o.quantity is None for o in (a,b)):
        return fail("source_inputs_missing","missing")
    if a.context.security_id!=req.context.security_id or op!="relative_return" and b.context.security_id!=req.context.security_id:
        return fail("context_mismatch")
    securities={s.security_id:s for s in bundle.securities}
    if op in METRICS:
        if req.alignment_id is not None or req.context.basis!=a.context.basis:
            return fail("context_mismatch")
        # Reuse existing Batch 5 scoped, checked ratio primitive.
        blocked=any(any(i.code in BLOCKING for i in getattr(r.output,"issues",())) for r in records)
        if any(hasattr(r.output,"target") and any(i.code in BLOCKING
               for issuer in (r.output.target,*r.output.peers) if issuer.ticker.security_id==req.context.security_id
               for i in issuer.issues) for r in records):
            blocked=True
        try:
            measure=_calculate(op,a,b,bundle.as_of,blocked=blocked,
                historical_margin=all(isinstance(r.output,FinancialHistory) for r in records))
        except DecimalException:
            return fail("numeric_precision_limit","inapplicable")
        if measure.calculation is None:
            return fail(measure.reason, measure.status)
        return CalcResult(request=req,status="available",calculation=measure.calculation) if measure.calculation.context==req.context else fail("context_mismatch")
    try:
        with localcontext() as ctx:
            ctx.prec=80
            chain=()
            if op=="revenue_cagr":
                if req.alignment_id is not None or records[0]!=records[1] or not isinstance(records[0].output,FinancialHistory):
                    return fail("noncontiguous_annual_history")
                history=records[0].output
                if any(i.code in BLOCKING for i in history.issues):
                    return fail("unverified_source","unverified")
                x,y=a.context,b.context
                if (x.metric,y.metric)!=("revenue","revenue") or not isinstance(x.basis,FiscalPeriod) or not isinstance(y.basis,FiscalPeriod):
                    return fail("incompatible_input_basis")
                if x.basis.end>=y.basis.end or req.context.basis!=DateWindow(start=x.basis.end,end=y.basis.end):
                    return fail("context_mismatch")
                periods=[s for s in history.statements if x.basis.end<=s.period.end<=y.basis.end]
                if not 2<=len(periods)<=5 or any(
                    p.period.frequency!="annual" or p.period.fiscal_year+1!=q.period.fiscal_year or
                    p.period.end+timedelta(days=1)!=q.period.start for p,q in zip(periods,periods[1:])):
                    return fail("noncontiguous_annual_history")
                revenues=[next((o for o in s.observations if o.context.metric=="revenue"),None) for s in periods]
                if any(o is None or o.status!="available" or o.quantity is None for o in revenues):
                    return fail("source_inputs_missing","missing")
                if any(o.quantity.currency!=a.quantity.currency or o.quantity.unit!="money" for o in revenues):
                    return fail("incompatible_input_basis")
                chain=tuple(o.observation_id for o in revenues)
                if (chain[0],chain[-1])!=(left,right):
                    return fail("context_mismatch")
                if scaled(a)<=0 or scaled(b)<=0:
                    return fail("nonpositive_endpoint","inapplicable")
                value=(scaled(b)/scaled(a))**(Decimal(1)/(len(chain)-1))-1
                operation,roles="cagr",("start","end")
            else:
                alignment=alignments.get(req.alignment_id)
                if alignment is None:
                    return fail("alignment_required")
                if alignment.result.status!="comparable":
                    return fail("incompatible_alignment","unverified")
                pairs=alignment.result.pairs
                if req.context.basis!=DateWindow(start=pairs[0].on,end=pairs[-1].on) or req.context.adjustment!="split_adjusted":
                    return fail("context_mismatch")
                if op=="relative_return":
                    if any(not isinstance(r.output,CalcResult) or r.output.request is None or
                           r.output.request.alignment_id!=req.alignment_id for r in records):
                        return fail("wrong_alignment_inputs")
                    if (a.context.metric,b.context.metric)!=("price_return","benchmark_return") or (
                        a.context.security_id,b.context.security_id)!=(alignment.result.target_id,alignment.result.benchmark_id):
                        return fail("wrong_alignment_inputs")
                    value=scaled(a)-scaled(b)
                    operation,roles="relative",("target","benchmark")
                else:
                    field="target_observation_id" if op=="price_return" else "benchmark_observation_id"
                    producer=alignment.target_tool_id if op=="price_return" else alignment.benchmark_tool_id
                    if req.input_tool_ids!=(producer,producer) or (left,right)!=(getattr(pairs[0],field),getattr(pairs[-1],field)):
                        return fail("wrong_alignment_inputs")
                    if not all(isinstance(r.output,PriceHistory) for r in records):
                        return fail("wrong_alignment_inputs")
                    if a.quantity.currency!=b.quantity.currency or a.quantity.unit!="money_per_share" or b.quantity.unit!="money_per_share":
                        return fail("incompatible_input_basis")
                    if scaled(a)<=0 or scaled(b)<=0:
                        return fail("nonpositive_endpoint","inapplicable")
                    value=scaled(b)/scaled(a)-1
                    operation,roles="return",("start","end")
            result=make_metric(req.context,operation,roles,(a,b),value,securities)
            return CalcResult(request=req,status="available",calculation=result,annual_chain=chain)
    except (DecimalException,ValueError,KeyError):
        return fail("numeric_precision_limit","inapplicable")
