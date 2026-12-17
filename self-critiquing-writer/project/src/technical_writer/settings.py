"""Provider-disabled settings and explicit future live admission prerequisites.

This batch contains no network adapter. A successful preflight is not permission
to invoke a provider. Batch 02 must enforce the scope and budgets before every call.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .registry import load_pinned_registry


class BudgetLimits(BaseModel):
    """Conservative requested per-task upper bounds, not measured usage."""

    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)
    max_revisions: int = Field(default=3, ge=0, le=3)
    initial_searches: int = Field(default=3, ge=0, le=3)
    searches_per_revision: int = Field(default=3, ge=0, le=3)
    max_search_calls: int = Field(default=12, ge=0, le=12)
    max_results_per_search: int = Field(default=5, ge=1, le=5)
    max_model_attempts: int = Field(default=24, ge=1, le=24)
    max_embedding_attempts: int = Field(default=12, ge=0, le=12)
    max_retries_per_operation: int = Field(default=1, ge=0, le=1)
    max_input_tokens: int = Field(default=120_000, ge=1, le=120_000)
    max_output_tokens: int = Field(default=20_000, ge=1, le=20_000)
    max_draft_words: int = Field(default=700, ge=100, le=700)
    request_timeout_seconds: int = Field(default=30, ge=1, le=30)
    task_timeout_seconds: int = Field(default=300, ge=1, le=300)
    # Integer cents avoid ambiguous floating-point monetary decisions.
    max_cost_cents: int = Field(default=200, ge=1, le=200)

    @model_validator(mode="after")
    def validate_limits(self) -> BudgetLimits:
        if self.request_timeout_seconds > self.task_timeout_seconds:
            raise ValueError("request timeout cannot exceed task timeout")
        if self.initial_searches + self.max_revisions * self.searches_per_revision > self.max_search_calls:
            raise ValueError("planned search budget exceeds total search cap")
        return self


class RunSettings(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True, frozen=True)
    mode: Literal["offline", "live"] = "offline"
    authorize_live: bool = False
    task_id: str | None = None
    task_fingerprint: str | None = Field(default=None, pattern=r"^[0-9a-f]{64}$")
    # Explicit operator-selected roles/price manifest are future adapter settings.
    approved_cost_cents: int | None = Field(default=None, ge=1, le=200)
    budget: BudgetLimits = Field(default_factory=BudgetLimits)


class PreflightResult(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    mode: Literal["offline", "live"]
    status: Literal["offline_ready", "pending", "configuration_ready"]
    provider_calls: Literal[0] = 0
    # Never return credentials or claim provider readiness from mere presence.
    blockers: tuple[str, ...] = ()
    task_id: str | None = None
    network_enabled: Literal[False] = False


def preflight(settings: RunSettings, environment: Mapping[str, str]) -> PreflightResult:
    """Validate local authorization/config only; never contact a provider.

    Offline neither reads keys nor honors environment-selected live modes. Live
    requires explicit consent, a reviewed exact benchmark task and a cost cap.
    Pricing/model/endpoint verification and provider request enforcement are
    deliberately deferred to the next batch.
    """
    if settings.mode == "offline":
        return PreflightResult(mode="offline", status="offline_ready")
    blockers: list[str] = []
    if not settings.authorize_live:
        blockers.append("explicit_live_authorization_required")
    if settings.approved_cost_cents is None or settings.approved_cost_cents > settings.budget.max_cost_cents:
        blockers.append("explicit_cost_cap_required")
    registry = load_pinned_registry()
    task = registry.get(settings.task_id or "")
    if task is None or task.fingerprint() != settings.task_fingerprint:
        blockers.append("exact_pinned_public_task_required")
    # Do not inspect credential presence until all non-secret checks pass.
    if not blockers:
        for name in ("OPENAI_API_KEY", "TAVILY_API_KEY"):
            if not environment.get(name, "").strip():
                blockers.append(f"missing_{name}")
        for name in ("LANGSMITH_TRACING", "LANGCHAIN_TRACING_V2", "LANGCHAIN_TRACING"):
            if environment.get(name, "").strip().lower() not in ("", "0", "false", "no", "off"):
                blockers.append("external_tracing_must_be_disabled")
                break
        # Endpoint overrides could send data/credentials to an unreviewed host.
        for name in ("OPENAI_BASE_URL", "OPENAI_API_BASE", "TAVILY_BASE_URL", "LANGSMITH_ENDPOINT", "LANGCHAIN_ENDPOINT"):
            if environment.get(name, "").strip():
                blockers.append("provider_endpoint_override_not_allowed")
                break
    return PreflightResult(
        mode="live", status="pending" if blockers else "configuration_ready",
        blockers=tuple(blockers), task_id=task.id if task else None,
    )
