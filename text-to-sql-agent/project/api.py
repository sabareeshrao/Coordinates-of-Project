"""Authenticated, bounded FastAPI service for natural-language Chinook queries."""

import hashlib
import hmac
import os
import threading

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse, Response
from fastapi.security import APIKeyHeader

from api_models import HealthResponse, QueryRequest, QueryResponse
from db import ROOT, verify_snapshot
from draft_run import configured_db
from query_service import QueryService, error_response

MAX_REQUEST_BYTES = 65536
MAX_RESPONSE_BYTES = 8 * 1024 * 1024
MAX_CONCURRENT_QUERIES = 2
API_KEY_HEADER = "X-API-Key"
key_header = APIKeyHeader(name=API_KEY_HEADER, auto_error=False)


class BoundedBody:
    """Buffer at most the documented request limit, even with chunked transfer."""
    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or scope["method"] != "POST" or scope["path"] != "/query":
            await self.app(scope, receive, send)
            return
        data = bytearray()
        while True:
            message = await receive()
            if message["type"] == "http.disconnect":
                return
            chunk = message.get("body", b"")
            if len(data) + len(chunk) > MAX_REQUEST_BYTES:
                await JSONResponse(status_code=413, content={"detail": "Request body exceeds 64 KiB."})(scope, receive, send)
                return
            data.extend(chunk)
            if not message.get("more_body", False):
                break
        sent = False

        async def replay():
            nonlocal sent
            if not sent:
                sent = True
                return {"type": "http.request", "body": bytes(data), "more_body": False}
            return await receive()

        await self.app(scope, replay, send)


def configured_key() -> str | None:
    value = os.environ.get("ANALYTICS_API_KEY", "")
    return value if value.strip() else None


def require_key(provided: str | None = Depends(key_header)) -> None:
    expected = configured_key()
    if expected is None:
        raise HTTPException(status_code=503, detail="API authentication is not configured.")
    # Fixed-size digests and constant-time comparison; neither key is logged.
    correct = hashlib.sha256(expected.encode()).digest()
    valid = provided is not None and len(provided) <= 4096 and hmac.compare_digest(
        hashlib.sha256(provided.encode()).digest(), correct)
    if not valid:
        raise HTTPException(status_code=401, detail="Invalid or missing API key.", headers={"WWW-Authenticate": "APIKey"})


def create_app(service: QueryService | None = None) -> FastAPI:
    load_dotenv(ROOT / ".env", override=False)
    app = FastAPI(title="Chinook Analytics API", version="0.1.0",
                  description="Read-only natural-language analytics over the verified sample database.")
    app.add_middleware(BoundedBody)
    service = service if service is not None else QueryService()
    slots = threading.BoundedSemaphore(MAX_CONCURRENT_QUERIES)

    @app.exception_handler(RequestValidationError)
    async def invalid_request(_request: Request, _exc: RequestValidationError):
        return JSONResponse(status_code=422, content={"detail": "Provide only a nonempty question of at most 4000 characters."})

    @app.get("/health", response_model=HealthResponse)
    def health():
        ready = False
        try:
            verify_snapshot(configured_db())
            ready = True
        except (OSError, ValueError):
            pass
        auth = configured_key() is not None
        provider = bool(os.environ.get("OPENAI_API_KEY", "").strip())
        return HealthResponse(status="ok" if ready and auth and provider else "degraded",
                              database_ready=ready, api_key_configured=auth, provider_configured=provider)

    @app.post("/query", response_model=QueryResponse, dependencies=[Depends(require_key)],
              responses={401: {"description": "Invalid or missing key"}, 413: {"description": "Request too large"},
                         422: {"description": "Invalid question"}, 503: {"description": "Unavailable or busy"}})
    def query(body: QueryRequest):
        if not slots.acquire(blocking=False):
            raise HTTPException(status_code=503, detail="Analytics service is busy. Try again later.")
        try:
            result = service.query(body.question)
            # Serialize the typed public contract exactly once, enforce a true
            # wire-size bound in addition to SQLite cell/row budget.
            payload = result.model_dump_json().encode("utf-8")
            if len(payload) > MAX_RESPONSE_BYTES:
                payload = error_response("response_size", "The result exceeds the API response size limit.",
                                         result.attempts, result.latency_ms).model_dump_json().encode("utf-8")
            return Response(content=payload, media_type="application/json", headers={"Cache-Control": "no-store"})
        finally:
            slots.release()

    return app


app = create_app()
