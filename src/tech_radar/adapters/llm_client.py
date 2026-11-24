"""OpenAI-compatible LLM client with strict endpoint, budget, and no-redirect guardrails."""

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


class LlmBudgetExceededError(RuntimeError):
    """Raised when max_total_calls budget is exhausted."""


class LlmClient:
    """Strictly isolated LLM client; never writes SQLite or mutates factual entity state."""

    def __init__(
        self,
        *,
        api_key: str,
        base_url: str,
        model: str,
        allow_local_llm: bool = False,
        allow_proxy_env: bool = False,
        max_total_calls: int = 26,
        max_input_chars: int = 1800,
        max_output_tokens: int = 450,
        max_retries: int = 1,
        timeout: float = 25.0,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self._api_key = api_key
        self._base_url = self._validate_base_url(base_url, allow_local_llm=allow_local_llm)
        self._model = model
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
    def provider(self) -> str:
        parsed = urllib.parse.urlparse(self._base_url)
        return (parsed.hostname or "unknown").lower()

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

    def chat_json(self, *, system_prompt: str, user_prompt: str) -> dict[str, Any]:
        if self.calls_made >= self._max_total_calls:
            raise LlmBudgetExceededError(
                f"LLM budget exhausted ({self.calls_made}/{self._max_total_calls})"
            )
        self.calls_made += 1

        truncated_user = user_prompt[: self._max_input_chars]
        endpoint = f"{self._base_url}/chat/completions"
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
        headers = {
            "Authorization": f"Bearer {self._api_key}",
            "Content-Type": "application/json",
        }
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
                if resp.status_code >= 500 and attempt < self._max_retries:
                    continue
                if resp.status_code >= 400:
                    raise RuntimeError(f"LLM HTTP {resp.status_code}")
                data = resp.json()
                content = data["choices"][0]["message"]["content"]
                return _parse_json_object(content)
            except UnsafeTargetError:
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
