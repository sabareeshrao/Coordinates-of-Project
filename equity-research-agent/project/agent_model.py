"""Typed LangChain structured model boundary; no source tools bound to a model."""
from __future__ import annotations

import os
from dataclasses import dataclass
from time import monotonic
from threading import Event
from typing import Literal, Protocol

from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import Field, ValidationError

from data_contracts import Contract, Digest, canonical_json, digest_text

MAX_CONTEXT_BYTES = 24000
MAX_RESPONSE_BYTES = 32000


class TokenUsage(Contract):
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)
    total_tokens: int = Field(ge=0)


@dataclass(frozen=True)
class ModelReply:
    parsed: object
    usage: TokenUsage | None = None


class ModelUnavailable(Exception):
    """Safe provider failure; never log provider text or credentials."""


class ModelRateLimited(ModelUnavailable):
    """Safe distinct rate-limit outcome; no automatic model retry."""


class StructuredModel(Protocol):
    name: str
    mode: Literal["scripted", "authorized"]
    def invoke(self, schema, messages, timeout: float) -> ModelReply: ...


class ScriptedModel:
    name = "scripted-fixture"
    mode = "scripted"

    def __init__(self, responses):
        self.responses = iter(responses)
        self.requests = []

    def invoke(self, schema, messages, timeout):
        self.requests.append(tuple(messages))
        try:
            reply = next(self.responses)
        except StopIteration:
            raise ModelUnavailable("script exhausted") from None
        if isinstance(reply, Exception):
            raise reply
        if callable(reply):
            reply = reply(schema, messages)
        return reply if isinstance(reply, ModelReply) else ModelReply(reply)


class LangChainStructuredModel:
    """Opt-in fictional-only model adapter; no auto lookup, tools, tracing or retries."""
    mode = "authorized"

    def __init__(self, model: str, *, explicitly_authorized: bool = False):
        if not explicitly_authorized or not model or not os.environ.get("OPENAI_API_KEY"):
            raise ModelUnavailable("explicit fictional-model authorization, model and key required")
        self.name = model

    def invoke(self, schema, messages, timeout):
        from langchain_openai import ChatOpenAI
        from langsmith import tracing_context

        try:
            with tracing_context(enabled=False):
                chat = ChatOpenAI(model=self.name, api_key=os.environ["OPENAI_API_KEY"],
                    base_url="https://api.openai.com/v1", temperature=0, max_retries=0,
                    timeout=min(20.0, timeout), max_tokens=4000)
                # Single schema-as-tool, not executable application tools. Local validation remains authoritative.
                reply = chat.with_structured_output(schema.model_json_schema(), method="function_calling",
                    include_raw=True).invoke(list(messages))
            metadata = getattr(reply.get("raw"), "usage_metadata", None)
            usage = TokenUsage.model_validate({k: metadata[k] for k in
                ("input_tokens", "output_tokens", "total_tokens")}) if metadata else None
            return ModelReply(reply.get("parsed") if not reply.get("parsing_error") else None, usage)
        except Exception as exc:
            from openai import RateLimitError
            if isinstance(exc, RateLimitError):
                raise ModelRateLimited("model rate limited") from None
            raise ModelUnavailable("model unavailable") from None


class ModelAttempt(Contract):
    ordinal: int = Field(ge=1)
    phase: Literal["planner", "executor", "replanner"]
    provider_mode: Literal["scripted", "authorized"]
    model: str = Field(min_length=1, max_length=160)
    context_sha256: Digest
    context_bytes: int = Field(ge=1, le=MAX_CONTEXT_BYTES)
    status: Literal["accepted", "invalid", "unavailable", "rate_limit"]
    validation_retry: bool
    usage: TokenUsage | None = None


class ModelBudget:
    """Shared accounting for independent components when caller reuses the same budget."""
    def __init__(self, budget, *, cancel=None, reported_token_limit=None):
        if reported_token_limit is not None and (type(reported_token_limit) is not int or reported_token_limit <= 0):
            raise ValueError("Invalid reported token limit")
        self.cancel = cancel if cancel is not None else Event()
        self.reported_token_limit = reported_token_limit
        self.budget = budget
        self.started = monotonic()
        self.attempts: list[ModelAttempt] = []

    @property
    def remaining_seconds(self):
        return max(0.0, self.budget.max_wall_seconds - (monotonic() - self.started))

    @property
    def token_stop(self):
        if self.reported_token_limit is None:
            return False
        return (any(a.usage is None for a in self.attempts) or
                sum(a.usage.total_tokens for a in self.attempts if a.usage) >= self.reported_token_limit)

    @property
    def stop_reason(self):
        if self.cancel.is_set(): return "cancelled"
        if self.remaining_seconds <= 0: return "deadline"
        if self.token_stop: return "reported_token_budget"
        if len(self.attempts) >= self.budget.max_model_calls: return "model_budget"
        return None

    def ask(self, model, schema, phase, system, payload, validate=lambda p: p):
        """At most initial + two local-validation retries; no retry on provider failure."""
        for retry in range(3):
            if (self.stop_reason or
                retry and sum(a.validation_retry for a in self.attempts) >= self.budget.max_validation_retries):
                break
            body = canonical_json(dict(payload, validation_feedback="invalid prior structured response; use schema" if retry else None))
            size = len(system.encode()) + len(body.encode())
            if size > MAX_CONTEXT_BYTES:
                raise ValueError("Model context exceeds byte cap")
            messages = (SystemMessage(content=system), HumanMessage(content=body))
            status = "invalid"; usage = None; value = None
            try:
                reply = model.invoke(schema, messages, self.remaining_seconds)
                usage = reply.usage
                raw = reply.parsed.model_dump(mode="json") if isinstance(reply.parsed, Contract) else reply.parsed
                serialized = canonical_json(raw)
                if len(serialized.encode()) > MAX_RESPONSE_BYTES:
                    raise ValueError("Oversized structured reply")
                value = validate(schema.model_validate_json(serialized))
                status = "accepted"
            except ModelRateLimited:
                status = "rate_limit"
            except ModelUnavailable:
                status = "unavailable"
            except (ValueError, TypeError, ValidationError):
                pass
            except Exception:
                status = "unavailable"
            self.attempts.append(ModelAttempt(ordinal=len(self.attempts)+1, phase=phase,
                provider_mode=model.mode, model=model.name, context_sha256=digest_text(system+"\n"+body),
                context_bytes=size, status=status, validation_retry=bool(retry), usage=usage))
            if self.cancel.is_set() or self.remaining_seconds <= 0 or self.token_stop:
                return None
            if status == "accepted":
                return value
            if status in ("unavailable", "rate_limit"):
                break
        return None
