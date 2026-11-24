"""Multi-protocol (OpenAI & Anthropic) LLM client with fail-fast billing/auth handling."""

from __future__ import annotations

import json
import re
import urllib.parse
from typing import Any

import httpx

from tech_radar.adapters.http_fetch import (
    UnsafeTargetError,
    sanitize_error_text,
    validate_public_url,
)

_LOCAL_LLM_HOSTS = {"127.0.0.1", "localhost", "::1"}
_FENCE_RE = re.compile(r"```(?:json)?\s*(.*?)\s*```", re.S)
_FATAL_HTTP_CODES = frozenset({401, 402, 403, 404})


class LlmBudgetExceededError(RuntimeError):
    """Raised when max_total_calls budget is exhausted."""


class LlmFatalError(RuntimeError):
    """Raised immediately on non-retryable auth/billing/endpoint errors (401/402/403/404)."""


class LlmClient:
    """Strictly isolated LLM client supporting OpenAI-compatible and Anthropic APIs."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        model: str,
        protocol: str = "auto",
        allow_local_llm: bool = False,
        allow_proxy_env: bool = False,
        max_total_calls: int = 56,
        max_input_chars: int = 3200,
        max_output_tokens: int = 700,
        max_retries: int = 1,
        timeout: float = 35.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self._api_key = api_key
        self._base_url = self._validate_base_url(base_url, allow_local_llm=allow_local_llm)
        self._model = model
        self._protocol = self._resolve_protocol(protocol, self._base_url)
        self._allow_local_llm = allow_local_llm
        self._allow_proxy_env = allow_proxy_env
        self._max_total_calls = max_total_calls
        self._max_input_chars = max_input_chars
        self._max_output_tokens = max_output_tokens
        self._max_retries = max_retries
        self._timeout = timeout
        self._transport = transport
        self.calls_made = 0

    @property
    def model(self) -> str:
        return self._model

    @property
    def protocol(self) -> str:
        return self._protocol

    @property
    def provider(self) -> str:
        parsed = urllib.parse.urlparse(self._base_url)
        return (parsed.hostname or "unknown").lower()

    @staticmethod
    def _resolve_protocol(protocol: str, base_url: str) -> str:
        p = (protocol or "auto").strip().lower()
        if p in {"openai", "anthropic"}:
            return p
        return "anthropic" if "anthropic.com" in base_url.lower() else "openai"

    @staticmethod
    def _validate_base_url(base_url: str, *, allow_local_llm: bool) -> str:
        cleaned = base_url.strip().rstrip("/")
        parsed = urllib.parse.urlparse(cleaned)
        scheme = parsed.scheme.lower()
        host = (parsed.hostname or "").lower()
        if allow_local_llm and scheme == "http" and host in _LOCAL_LLM_HOSTS:
            return cleaned
        validate_public_url(cleaned, allow_http=False)
        return cleaned

    def _build_request(
        self, system_prompt: str, user_prompt: str
    ) -> tuple[str, dict[str, str], dict[str, Any]]:
        truncated_user = user_prompt[: self._max_input_chars]
        if self._protocol == "anthropic":
            endpoint = (
                f"{self._base_url}/messages"
                if self._base_url.endswith("/v1")
                else f"{self._base_url}/v1/messages"
            )
            headers = {
                "x-api-key": self._api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            }
            payload = {
                "model": self._model,
                "max_tokens": self._max_output_tokens,
                "temperature": 0.2,
                "system": system_prompt,
                "messages": [{"role": "user", "content": truncated_user}],
            }
            return endpoint, headers, payload

        endpoint = f"{self._base_url}/chat/completions"
        headers = {"Content-Type": "application/json"}
        if (self._api_key and self._api_key != "ollama") or (
            self._api_key == "ollama" and not self._allow_local_llm
        ):
            headers["Authorization"] = f"Bearer {self._api_key}"
        payload = {
            "model": self._model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": truncated_user},
            ],
            "max_tokens": self._max_output_tokens,
            "temperature": 0.2,
            "response_format": {"type": "json_object"},
        }
        return endpoint, headers, payload

    def _extract_content_text(self, data: dict[str, Any]) -> str:
        if self._protocol == "anthropic":
            blocks = data.get("content") or []
            texts = [
                str(b.get("text") or "")
                for b in blocks
                if isinstance(b, dict) and b.get("type") == "text"
            ]
            return "\n".join(texts)
        return str(data["choices"][0]["message"]["content"])

    def chat_json(self, *, system_prompt: str, user_prompt: str) -> dict[str, Any]:
        if self.calls_made >= self._max_total_calls:
            raise LlmBudgetExceededError(
                f"LLM budget exhausted ({self.calls_made}/{self._max_total_calls})"
            )
        self.calls_made += 1

        endpoint, headers, payload = self._build_request(system_prompt, user_prompt)
        client_kwargs: dict[str, Any] = {
            "follow_redirects": False,
            "trust_env": self._allow_proxy_env,
            "timeout": self._timeout,
        }
        if self._transport is not None:
            client_kwargs["transport"] = self._transport

        last_err: Exception | None = None
        for attempt in range(self._max_retries + 1):
            try:
                with httpx.Client(**client_kwargs) as client:
                    resp = client.post(endpoint, headers=headers, json=payload)
                if resp.status_code in {301, 302, 303, 307, 308}:
                    raise UnsafeTargetError("LLM endpoint attempted redirect; blocked")
                if resp.status_code in _FATAL_HTTP_CODES:
                    raise LlmFatalError(f"LLM HTTP {resp.status_code}")
                if resp.status_code >= 500 and attempt < self._max_retries:
                    continue
                if resp.status_code >= 400:
                    raise RuntimeError(f"LLM HTTP {resp.status_code}")
                data = resp.json()
                return _parse_json_object(self._extract_content_text(data))
            except (UnsafeTargetError, LlmFatalError):
                raise
            except Exception as exc:
                last_err = exc
                if attempt < self._max_retries:
                    continue
                raise RuntimeError(sanitize_error_text(exc)) from exc

        raise RuntimeError(sanitize_error_text(last_err or RuntimeError("LLM call failed")))


def _parse_json_object(raw_text: str) -> dict[str, Any]:
    text = raw_text.strip()
    m = _FENCE_RE.search(text)
    if m:
        text = m.group(1).strip()
    parsed = json.loads(text)
    if not isinstance(parsed, dict):
        raise ValueError("LLM response JSON must be an object")
    return parsed
