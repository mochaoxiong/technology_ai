"""Hardened post-publish Webhook adapter with strict host allowlist and SSRF protection."""

from __future__ import annotations

import json
import urllib.parse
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
        "open.larksuite.com",
        "oapi.dingtalk.com",
        "qyapi.weixin.qq.com",
    }
)


def infer_webhook_channel(webhook_url: str, configured_channel: str = "generic") -> str:
    """Resolve webhook channel from explicit setting or known IM hostnames."""
    explicit = configured_channel.strip().lower()
    if explicit in {"feishu", "dingtalk", "wecom"}:
        return explicit
    try:
        host = (urllib.parse.urlparse(webhook_url.strip()).hostname or "").lower()
    except Exception:
        host = ""
    if host in {"open.feishu.cn", "open.larksuite.com"}:
        return "feishu"
    if host == "oapi.dingtalk.com":
        return "dingtalk"
    if host == "qyapi.weixin.qq.com":
        return "wecom"
    return explicit or "generic"


def _truncate_utf8_bytes(text: str, max_bytes: int) -> str:
    encoded = text.encode("utf-8")
    if len(encoded) <= max_bytes:
        return text
    suffix = "\n... (内容过长，请点击控制台查看完整榜单)"
    budget = max(64, max_bytes - len(suffix.encode("utf-8")))
    trimmed = encoded[:budget].decode("utf-8", errors="ignore").rstrip()
    return f"{trimmed}{suffix}"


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
        self._channel = infer_webhook_channel(self._webhook_url, channel)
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
            body = markdown_body[:3500]
            rows: list[list[dict[str, str]]] = [
                [{"tag": "text", "text": line}]
                for line in body.splitlines()
                if line.strip()
            ]
            if not rows:
                rows = [[{"tag": "text", "text": body}]]
            dashboard_url = str(summary_json.get("dashboard_url") or "").strip()
            if dashboard_url.startswith(("http://", "https://")):
                rows.append(
                    [
                        {
                            "tag": "a",
                            "text": "打开 TechPulse Radar 控制台 ↗",
                            "href": dashboard_url,
                        }
                    ]
                )
            return {
                "msg_type": "post",
                "content": {
                    "post": {
                        "zh_cn": {
                            "title": title,
                            "content": rows,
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
                "markdown": {"content": _truncate_utf8_bytes(markdown_body, 3900)},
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
        body_str = resp.text.strip()
        if body_str.startswith("{"):
            try:
                data = json.loads(body_str)
            except Exception:
                data = None
            if isinstance(data, dict):
                errcode = data.get("errcode")
                code = data.get("code")
                if (errcode is not None and errcode != 0) or (code is not None and code != 0):
                    raw_msg = data.get("errmsg") or data.get("msg") or ""
                    raise RuntimeError(
                        f"Webhook platform rejected payload: code={errcode or code} "
                        f"msg={str(raw_msg)[:120]}"
                    )
