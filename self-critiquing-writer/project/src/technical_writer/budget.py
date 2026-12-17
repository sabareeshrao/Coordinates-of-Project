"""Pre-dispatch reservations, conservative cost accounting and redacted audit records."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date, timedelta
from time import monotonic
from typing import Callable, Literal
from urllib.parse import urlsplit

from pydantic import Field, model_validator
from .contracts import Contract, Role, Mode, Seq, Units, UsageEntry, UsageSummary, Digest

class BudgetError(RuntimeError):
    """Budget or deadline prevents another request."""

class ProviderFailure(RuntimeError):
    def __init__(self, code: str, *, transient: bool = False):
        # Stable safe category only; never propagate provider exception bodies.
        if code not in {"provider_transient","provider_failure","search_response_too_large","usage_missing_or_unpriced","invalid_structured_output_or_search"}:
            code="provider_failure"
        super().__init__(code)
        self.code = code
        self.transient = transient

class ModelSpec(Contract):
    role: Role
    model: str = Field(pattern=r"^[A-Za-z0-9][A-Za-z0-9._-]{2,100}$")
    max_input_tokens: int = Field(ge=512, le=24000)
    max_output_tokens: int = Field(ge=64, le=4000)

class RolePlan(Contract):
    specs: Seq[ModelSpec] = Field(min_length=5, max_length=5)

    @model_validator(mode="after")
    def unique_roles(self):
        if set(spec.role for spec in self.specs) != {"actor","critic","revisor","judge","lesson_extractor"}:
            raise ValueError("require one spec for each role")
        return self

    def for_role(self, role: Role) -> ModelSpec:
        return next(s for s in self.specs if s.role == role)

    @classmethod
    def offline(cls):
        return cls(specs=tuple(ModelSpec(role=role, model="scripted-"+role, max_input_tokens=24000, max_output_tokens=1500)
                               for role in ("actor","critic","revisor","judge","lesson_extractor")))

class ModelRate(Contract):
    model: str = Field(pattern=r"^gpt-[A-Za-z0-9._-]{1,100}$")
    input_microusd_per_million: int = Field(gt=0, le=100_000_000_000)
    output_microusd_per_million: int = Field(gt=0, le=100_000_000_000)

class EmbeddingRate(Contract):
    model: Literal["text-embedding-3-small","text-embedding-3-large"]
    input_microusd_per_million: int = Field(gt=0, le=100_000_000_000)

class PriceBook(Contract):
    """Operator-reviewed dated price basis; calculation, not invoice verification."""
    checked_date: str = Field(pattern=r"^\d{4}-\d{2}-\d{2}$")
    openai_source: str
    tavily_source: str
    model_rates: Seq[ModelRate] = Field(min_length=1, max_length=5)
    embedding_rates: Seq[EmbeddingRate] = Field(default=(), max_length=2)
    basic_search_credit_microusd: int = Field(gt=0, le=10_000_000)

    @model_validator(mode="after")
    def validate_sources(self):
        date.fromisoformat(self.checked_date)
        for source, hosts in ((self.openai_source, {"openai.com","platform.openai.com","developers.openai.com"}),
                              (self.tavily_source, {"tavily.com","www.tavily.com","docs.tavily.com"})):
            p = urlsplit(source)
            if p.scheme != "https" or p.hostname not in hosts or p.netloc != p.hostname or p.query or p.username or not p.path:
                raise ValueError("price basis must name an official HTTPS source")
        if len({r.model for r in self.model_rates}) != len(self.model_rates):
            raise ValueError("duplicate model price")
        if len({r.model for r in self.embedding_rates}) != len(self.embedding_rates):
            raise ValueError("duplicate embedding price")
        return self

    def validate_current(self, roles: RolePlan, today: date):
        checked = date.fromisoformat(self.checked_date)
        if not today - timedelta(days=30) <= checked <= today:
            raise BudgetError("price_basis_stale_or_future")
        if {s.model for s in roles.specs} != {r.model for r in self.model_rates}:
            raise BudgetError("price_basis_does_not_cover_role_models")

    def cost(self, operation: str, model: str | None, units: Units) -> int:
        if operation == "search":
            return units.search_credits * self.basic_search_credit_microusd
        if operation == "embedding":
            rate = next((r for r in self.embedding_rates if r.model == model), None)
            if rate is None:
                raise BudgetError("missing_embedding_rate")
            return (units.embedding_tokens * rate.input_microusd_per_million + 999_999) // 1_000_000
        if operation != "model":
            raise BudgetError("unknown_operation")
        rate = next((r for r in self.model_rates if r.model == model), None)
        if rate is None:
            raise BudgetError("missing_model_rate")
        # Undiscounted configured rates; ceil to integer microdollar.
        return (units.input_tokens * rate.input_microusd_per_million +
                units.output_tokens * rate.output_microusd_per_million + 999_999) // 1_000_000


def add_units(*units: Units) -> Units:
    return Units(**{k: sum(getattr(u, k) for u in units) for k in Units.model_fields})

def bounded_by(actual: Units, reserved: Units) -> bool:
    return all(getattr(actual,k) <= getattr(reserved,k) for k in Units.model_fields)

@dataclass(frozen=True)
class Reservation:
    attempt: int
    operation: Literal["model","search","embedding"]
    role: Role | None
    model: str | None
    request_digest: str
    units: Units
    cost: int
    started: float
    timeout: float
    search_round: int | None

class UsageLedger:
    """Sequential per-task ledger; an in-flight attempt cannot be double-reserved.

    Unknown usage retains the entire reservation. A provider can still bill a
    timeout; no zero-cost assumption. Late/over-budget/missing metering halts.
    This protects app dispatch, not a provider's independent billing system.
    """

    def __init__(self, mode, budget, *, cap_cents=None, pricing: PriceBook | None=None, clock: Callable[[], float]=monotonic):
        if mode == "live" and (pricing is None or cap_cents is None or not 1 <= cap_cents <= budget.max_cost_cents):
            raise BudgetError("live_requires_pricing_and_approved_cap")
        if mode == "offline" and pricing is not None:
            raise BudgetError("offline_cannot_use_live_pricing")
        self.mode = mode
        self.budget = budget
        self.cap = (cap_cents if cap_cents is not None else budget.max_cost_cents) * 10_000
        self.pricing = pricing
        self.clock = clock
        self.started = clock()
        self.entries: list[UsageEntry] = []
        self._inflight = None
        self.accounted = Units()
        self.cost_accounted = 0
        self.blocked = False
        self._search_phases: dict[int,int] = {}

    @property
    def remaining(self):
        return self.budget.task_timeout_seconds - (self.clock() - self.started)

    def reserve(self, operation, role, model, request_digest, units, search_round=None):
        if self.blocked or self._inflight is not None:
            raise BudgetError("ledger_blocked_or_request_in_flight")
        if self.remaining <= 0:
            self.blocked = True
            raise BudgetError("task_deadline")
        if operation not in ("model","search","embedding"):
            raise BudgetError("invalid_operation")
        caps={"model":self.budget.max_model_attempts,"search":self.budget.max_search_calls,"embedding":self.budget.max_embedding_attempts}
        if sum(e.operation == operation for e in self.entries) >= caps[operation]:
            raise BudgetError("operation_attempt_limit")
        if operation == "search":
            if search_round is None or not 0 <= search_round <= self.budget.max_revisions or units != Units(search_credits=1):
                raise BudgetError("invalid_search_reservation")
            phase_cap = self.budget.initial_searches if search_round == 0 else self.budget.searches_per_revision
            if self._search_phases.get(search_round,0) >= phase_cap:
                raise BudgetError("search_phase_attempt_limit")
        elif operation == "model":
            if role is None or model is None or not units.input_tokens or not units.output_tokens or units.search_credits or units.embedding_tokens:
                raise BudgetError("invalid_model_reservation")
        else:
            if role is not None or model is None or search_round is not None or not units.embedding_tokens or units.input_tokens or units.output_tokens or units.search_credits:
                raise BudgetError("invalid_embedding_reservation")
        proposed = add_units(self.accounted,units)
        if (proposed.input_tokens + proposed.embedding_tokens > self.budget.max_input_tokens or
            proposed.output_tokens > self.budget.max_output_tokens or proposed.search_credits > self.budget.max_search_calls):
            raise BudgetError("token_or_credit_budget")
        cost = self.pricing.cost(operation,model,units) if self.pricing else 0
        if self.cost_accounted + cost > self.cap:
            raise BudgetError("cost_budget")
        reservation = Reservation(len(self.entries)+1, operation, role, model, request_digest, units,cost,
                                  self.clock(), min(self.remaining,self.budget.request_timeout_seconds), search_round)
        self._inflight = reservation
        if operation == "search":
            self._search_phases[search_round] = self._search_phases.get(search_round,0)+1
        return reservation

    def finish(self, reservation: Reservation, status, reported: Units | None):
        if reservation is not self._inflight:
            raise BudgetError("unmatched_reservation")
        self._inflight = None
        late = self.remaining <= 0 or self.clock() - reservation.started > reservation.timeout
        if reported is not None and not bounded_by(reported, reservation.units):
            status = "budget_overrun"
            self.blocked = True
        if late and status != "budget_overrun":
            status = "deadline"
            self.blocked = True
        if reported is None and status in ("ok","invalid_output","unknown_usage"):
            status = "unknown_usage"
            self.blocked = True
        # Reported usage is charged even if output is invalid; failed or unknown
        # usage conservatively retains the requested reservation.
        accounted = reservation.units if reported is None else Units(**{
            k:max(getattr(reservation.units,k),getattr(reported,k)) if status=="budget_overrun" else getattr(reported,k)
            for k in Units.model_fields
        })
        cost = self.pricing.cost(reservation.operation,reservation.model,accounted) if self.pricing else 0
        self.accounted=add_units(self.accounted,accounted)
        self.cost_accounted+=cost
        measured_cost=self.pricing.cost(reservation.operation,reservation.model,reported) if self.pricing and reported is not None else None
        entry=UsageEntry(
            attempt=reservation.attempt, operation=reservation.operation, role=reservation.role,
            request_digest=reservation.request_digest, mode=self.mode, status=status, reserved=reservation.units,
            reported=reported, measurement=("unavailable" if reported is None else "scripted" if self.mode=="offline" else "provider_reported"),
            reserved_cost_microusd=reservation.cost, configured_cost_microusd=measured_cost,
            elapsed_ms=max(0,int((self.clock()-reservation.started)*1000)),
        )
        self.entries.append(entry)
        return entry

    def summary(self):
        live=tuple(e.reported for e in self.entries if e.measurement=="provider_reported")
        scripted=tuple(e.reported for e in self.entries if e.measurement=="scripted")
        unknown=sum(e.reported is None for e in self.entries)
        return UsageSummary(mode=self.mode, entries=tuple(self.entries),
            attempts_model=sum(e.operation=="model" for e in self.entries), attempts_search=sum(e.operation=="search" for e in self.entries),
            attempts_embedding=sum(e.operation=="embedding" for e in self.entries),
            provider_attempts=len(self.entries) if self.mode=="live" else 0,
            accounted=self.accounted,reported_live=add_units(*live),scripted=add_units(*scripted),unknown_attempts=unknown,
            accounted_cost_microusd=self.cost_accounted,
            configured_live_cost_microusd=(sum(e.configured_cost_microusd for e in self.entries) if self.mode=="live" and self.entries and not unknown else None),
            deadline_exceeded=self.remaining<=0 or any(e.status=="deadline" for e in self.entries), blocked=self.blocked)
