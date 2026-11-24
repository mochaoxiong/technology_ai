"""Hardened post-publish Webhook adapter with strict host allowlist and SSRF protection."""

from __future__ import annotations

from typing import Any

import httpx

from tech_radar.adapters.http_fetch import (
    PublicFetchClient,
    UnsafeTargetError,
    sanitize_error_text,
    validate_public_url,
)

DEFAULT_WEBHOOK_HOSTS = frozenset(
    {
        "open.feishu.cn",
        "oapi.dingtalk.com",
        "qyapi.weixin.qq.com",
    }
)


class WebhookClient:
    """Delivers post-publish summaries via HTTPS-only allowlisted webhook endpoints."""

    def __init__(
        self,
        *,
        webhook_url: str,
        channel: str = "generic",
        allowed_hosts: list[str] | None = None,
        allow_proxy_env: bool = False,
        transport: httpx.BaseTransport | None = None,
        timeout: float = 10.0,
    ) -> None:
        self._webhook_url = webhook_url.strip()
        self._channel = channel.lower()
        self._allowed_hosts = set(DEFAULT_WEBHOOK_HOSTS)
        if allowed_hosts:
            self._allowed_hosts.update(h.lower() for h in allowed_hosts)
        self._validate_target()
        self._fetcher = PublicFetchClient(
            allow_proxy_env=allow_proxy_env,
            transport=transport,
            request_timeout=timeout,
            max_redirects=0,
            max_retries=1,
        )

    @property
    def channel(self) -> str:
        return self._channel

    def _validate_target(self) -> None:
        parsed = validate_public_url(self._webhook_url, allow_http=False)
        host = (parsed.hostname or "").lower()
        if host not in self._allowed_hosts:
            raise UnsafeTargetError(
                f"Webhook host {host!r} is not in allowlist {sorted(self._allowed_hosts)}"
            )

    def format_payload(
        self, title: str, markdown_body: str, summary_json: dict[str, Any]
    ) -> dict[str, Any]:
        if self._channel == "feishu":
            return {
                "msg_type": "post",
                "content": {
                    "post": {
                        "zh_cn": {
                            "title": title,
                            "content": [[{"tag": "text", "text": markdown_body[:3500]}]],
                        }
                    }
                },
            }
        if self._channel == "dingtalk":
            return {
                "msgtype": "markdown",
                "markdown": {"title": title, "text": markdown_body[:3500]},
            }
        if self._channel == "wecom":
            return {
                "msgtype": "markdown",
                "markdown": {"content": markdown_body[:3500]},
            }
        return {"title": title, "markdown": markdown_body[:3500], "summary": summary_json}

    def send(self, title: str, markdown_body: str, summary_json: dict[str, Any]) -> None:
        payload = self.format_payload(title, markdown_body, summary_json)
        try:
            resp = self._fetcher.post_json(self._webhook_url, json_body=payload)
        except Exception as exc:
            raise RuntimeError(sanitize_error_text(exc)) from exc
        if resp.status_code >= 400:
            raise RuntimeError(f"Webhook delivery failed with HTTP {resp.status_code}")
