"""Bounded HTTP client for the Streamlit UI; no local SQL or provider execution."""

import os
from urllib.error import HTTPError, URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from api_models import QueryRequest, QueryResponse

MAX_RESPONSE_BYTES = 8 * 1024 * 1024
REQUEST_TIMEOUT_SECONDS = 220


class ApiClientError(ValueError):
    pass


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def api_endpoint() -> str:
    raw = os.environ.get("ANALYTICS_API_URL", "http://127.0.0.1:8000").rstrip("/")
    parsed = urlsplit(raw)
    if not parsed.hostname or parsed.username or parsed.password or parsed.path or parsed.query or parsed.fragment:
        raise ApiClientError("The configured API URL is invalid.")
    if parsed.scheme != "https" and not (parsed.scheme == "http" and parsed.hostname in ("127.0.0.1", "::1", "localhost")):
        raise ApiClientError("Use a loopback HTTP API or an explicitly configured HTTPS API.")
    return raw + "/query"


def call_query(question: str, api_key: str) -> QueryResponse:
    try:
        content = QueryRequest(question=question).model_dump_json().encode("utf-8")
        if not api_key.strip() or len(api_key) > 4096:
            raise ApiClientError("Enter the analytics API key.")
        request = Request(api_endpoint(), data=content, method="POST",
                          headers={"Content-Type": "application/json", "X-API-Key": api_key})
        # Do not follow redirects carrying the key; bypass implicit proxy env.
        opener = build_opener(ProxyHandler({}), NoRedirect())
        with opener.open(request, timeout=REQUEST_TIMEOUT_SECONDS) as response:
            body = response.read(MAX_RESPONSE_BYTES + 1)
        if len(body) > MAX_RESPONSE_BYTES:
            raise ApiClientError("The API returned an oversized response.")
        return QueryResponse.model_validate_json(body)
    except ApiClientError:
        raise
    except HTTPError as exc:
        messages = {401: "Invalid or missing analytics API key.", 413: "The question request is too large.",
                    422: "Provide a nonempty question of at most 4000 characters.",
                    503: "The analytics API is unavailable, busy, or not configured."}
        raise ApiClientError(messages.get(exc.code, "The analytics API rejected the request.")) from None
    except (URLError, OSError, ValueError) as exc:
        raise ApiClientError("Could not obtain a valid response from the analytics API.") from None
