"""Hardened outbound HTTP client with SSRF protection, IP pinning, and credential scoping."""

from __future__ import annotations

import contextlib
import ipaddress
import os
import socket
import ssl
import threading
import time
import urllib.parse
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import httpx

ResolverFn = Callable[[str, int], list[str]]

_BLOCKED_HOSTNAMES = {"localhost", "localhost.localdomain", "metadata.google.internal"}


class UnsafeTargetError(ValueError):
    """Raised when a URL resolves to or targets an unsafe scheme/host/IP."""


class ResponseTooLargeError(ValueError):
    """Raised when an HTTP response exceeds the configured max_bytes limit."""


class FetchTimeoutError(TimeoutError):
    """Raised when the source deadline or request timeout is exceeded."""


def is_public_routable_ip(ip_str: str) -> bool:
    """Return True iff ip_str is a publicly routable unicast IP (rejects CGNAT 100.64/10 too)."""
    try:
        ip = ipaddress.ip_address(ip_str.strip("[]"))
    except ValueError:
        return False
    if isinstance(ip, ipaddress.IPv6Address) and ip.ipv4_mapped is not None:
        ip = ip.ipv4_mapped
    return bool(
        ip.is_global
        and not ip.is_private
        and not ip.is_loopback
        and not ip.is_link_local
        and not ip.is_multicast
        and not ip.is_reserved
        and not ip.is_unspecified
    )


def default_dns_resolver(host: str, port: int) -> list[str]:
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    ips: list[str] = []
    for _family, _socktype, _proto, _canonname, sockaddr in infos:
        ip = sockaddr[0]
        if ip not in ips:
            ips.append(ip)
    return ips


def validate_public_url(url: str, *, allow_http: bool = False) -> urllib.parse.ParseResult:
    parsed = urllib.parse.urlparse(url.strip())
    allowed_schemes = {"https", "http"} if allow_http else {"https"}
    if parsed.scheme.lower() not in allowed_schemes:
        raise UnsafeTargetError(f"Blocked URL scheme: {parsed.scheme!r}")
    host = (parsed.hostname or "").strip().lower().rstrip(".")
    if not host:
        raise UnsafeTargetError("Blocked URL with empty hostname")
    if host in _BLOCKED_HOSTNAMES or host.endswith(".local") or host.endswith(".internal"):
        raise UnsafeTargetError(f"Blocked internal hostname: {host}")
    try:
        ip_obj = ipaddress.ip_address(host.strip("[]"))
    except ValueError:
        ip_obj = None
    if ip_obj is not None and not is_public_routable_ip(str(ip_obj)):
        raise UnsafeTargetError(f"Blocked non-public IP literal: {host}")
    return parsed


def sanitize_url_for_log(url: str) -> str:
    """Return scheme://host/path without query parameters or credentials."""
    try:
        p = urllib.parse.urlparse(url)
        host = p.hostname or ""
        port = f":{p.port}" if p.port else ""
        return f"{p.scheme}://{host}{port}{p.path}"
    except Exception:
        return "<invalid-url>"


def sanitize_error_text(exc: Exception) -> str:
    text = f"{type(exc).__name__}: {exc}"
    for marker in ("Bearer ", "Basic ", "token=", "api_key=", "apikey=", "client_secret="):
        if marker.lower() in text.lower():
            return f"{type(exc).__name__}: <redacted>"
    return text[:240]


@dataclass(frozen=True)
class FetchResponse:
    status_code: int
    content: bytes
    headers: dict[str, str]
    final_url: str

    @property
    def text(self) -> str:
        return self.content.decode("utf-8", errors="replace")


def _build_proxy_ssl_context() -> ssl.SSLContext:
    """Build an SSLContext trusting both system root CAs (Windows/OS) and certifi CAs."""
    ctx = ssl.create_default_context()
    with contextlib.suppress(Exception):
        import certifi

        ctx.load_verify_locations(cafile=certifi.where())
    return ctx


class PublicFetchClient:
    """Strictly hardened HTTP client for public ingest (supports pinned-IP direct mode)."""

    def __init__(
        self,
        *,
        allow_proxy_env: bool = False,
        github_token: str | None = None,
        resolver: ResolverFn | None = None,
        transport: httpx.BaseTransport | None = None,
        max_bytes: int = 5 * 1024 * 1024,
        max_redirects: int = 3,
        max_retries: int = 1,
        request_timeout: float = 12.0,
        user_agent: str = "TechPulseRadar/0.1 (+https://github.com/mochaoxiong/technology_ai)",
    ) -> None:
        self._allow_proxy_env = allow_proxy_env
        self._github_token = github_token
        self._resolver = resolver or default_dns_resolver
        self._transport = transport
        self._max_bytes = max_bytes
        self._max_redirects = max_redirects
        self._max_retries = max_retries
        self._request_timeout = request_timeout
        self._user_agent = user_agent
        self._lock = threading.Lock()
        self._dns_cache: dict[tuple[str, int], list[str]] = {}
        self._client_pool: dict[tuple[Any, ...], httpx.Client] = {}
        self._retired_clients: list[httpx.Client] = []
        self._ssl_context: ssl.SSLContext | bool = _build_proxy_ssl_context()

    def close(self) -> None:
        with self._lock:
            clients = list(self._client_pool.values()) + list(self._retired_clients)
            self._client_pool.clear()
            self._retired_clients.clear()
            self._dns_cache.clear()
        for client in clients:
            with contextlib.suppress(Exception):
                client.close()

    def __enter__(self) -> PublicFetchClient:
        return self

    def __exit__(self, *_: Any) -> None:
        self.close()

    def _get_pooled_client(self, pool_key: tuple[Any, ...]) -> httpx.Client:
        with self._lock:
            existing = self._client_pool.get(pool_key)
            if existing is not None:
                return existing
            if len(self._client_pool) >= 128:
                oldest_key = next(iter(self._client_pool))
                # Retire without immediate close() so concurrent in-flight streams stay safe
                self._retired_clients.append(self._client_pool.pop(oldest_key))
            client = httpx.Client(
                follow_redirects=False,
                trust_env=self._allow_proxy_env,
                verify=self._ssl_context,
                limits=httpx.Limits(max_connections=32, max_keepalive_connections=16),
            )
            self._client_pool[pool_key] = client
        return client

    def _resolve_pinned_ips(self, host: str, port: int) -> list[str]:
        cache_key = (host, port)
        with self._lock:
            cached_ips = self._dns_cache.get(cache_key)
        if cached_ips is None:
            try:
                ips = self._resolver(host, port)
            except OSError as exc:
                if self._resolver is default_dns_resolver:
                    time.sleep(0.8)
                    try:
                        ips = self._resolver(host, port)
                    except OSError as retry_exc:
                        raise UnsafeTargetError(f"DNS resolution failed for {host}") from retry_exc
                else:
                    raise UnsafeTargetError(f"DNS resolution failed for {host}") from exc
            if not ips:
                raise UnsafeTargetError(f"DNS resolution returned no addresses for {host}")
            for ip in ips:
                if not is_public_routable_ip(ip):
                    raise UnsafeTargetError(f"DNS resolved {host} to non-public IP {ip}")
            # Prefer public IPv4 before IPv6 (avoids IPv6 blackholes on CI runners)
            ipv4s = [ip for ip in ips if ":" not in ip]
            ipv6s = [ip for ip in ips if ":" in ip]
            ordered = ipv4s + ipv6s
            with self._lock:
                self._dns_cache[cache_key] = ordered
            cached_ips = ordered
        return list(cached_ips)

    def _resolve_pinned_ip(self, host: str, port: int) -> str:
        return self._resolve_pinned_ips(host, port)[0]

    def _build_pinned_url_and_headers(
        self,
        parsed: urllib.parse.ParseResult,
        pinned_ip: str,
        extra_headers: dict[str, str] | None,
    ) -> tuple[str, dict[str, str], dict[str, Any]]:
        host = (parsed.hostname or "").lower()
        port = parsed.port or (443 if parsed.scheme.lower() == "https" else 80)
        default_port = 443 if parsed.scheme.lower() == "https" else 80
        host_header = host if port == default_port else f"{host}:{port}"

        formatted_ip = f"[{pinned_ip}]" if ":" in pinned_ip else pinned_ip
        path = parsed.path or "/"
        query = f"?{parsed.query}" if parsed.query else ""
        target_url = f"{parsed.scheme.lower()}://{formatted_ip}:{port}{path}{query}"

        headers: dict[str, str] = {
            "Host": host_header,
            "User-Agent": self._user_agent,
        }
        if extra_headers:
            for k, v in extra_headers.items():
                if k.lower() in {"authorization", "host"}:
                    continue
                headers[k] = v

        # Strict credential binding: GITHUB_TOKEN ONLY goes to api.github.com
        if self._github_token and host == "api.github.com":
            headers["Authorization"] = f"Bearer {self._github_token}"

        extensions: dict[str, Any] = {}
        if parsed.scheme.lower() == "https":
            extensions["sni_hostname"] = host
        return target_url, headers, extensions

    def _build_proxy_headers(
        self,
        parsed: urllib.parse.ParseResult,
        extra_headers: dict[str, str] | None,
    ) -> dict[str, str]:
        host = (parsed.hostname or "").lower()
        headers: dict[str, str] = {"User-Agent": self._user_agent}
        if extra_headers:
            for k, v in extra_headers.items():
                if k.lower() == "authorization":
                    continue
                headers[k] = v
        if self._github_token and host == "api.github.com":
            headers["Authorization"] = f"Bearer {self._github_token}"
        return headers

    def _stream_single(
        self,
        method: str,
        url: str,
        *,
        headers: dict[str, str],
        extensions: dict[str, Any],
        json_body: dict[str, Any] | None,
        form_body: dict[str, str] | None,
        bearer_token: str | None,
        allowed_bearer_host: str | None,
        auth_header: str | None,
        allowed_auth_host: str | None,
        parsed_host: str,
        timeout: float,
    ) -> tuple[int, dict[str, str], bytes]:
        req_headers = dict(headers)
        if bearer_token and allowed_bearer_host and parsed_host == allowed_bearer_host.lower():
            req_headers["Authorization"] = f"Bearer {bearer_token}"
        elif auth_header and allowed_auth_host and parsed_host == allowed_auth_host.lower():
            req_headers["Authorization"] = auth_header

        stream_kwargs: dict[str, Any] = {
            "headers": req_headers,
            "extensions": extensions,
            "timeout": timeout,
        }
        if form_body is not None:
            stream_kwargs["data"] = form_body
        elif json_body is not None:
            stream_kwargs["json"] = json_body

        def _read_bounded(resp: httpx.Response) -> tuple[int, dict[str, str], bytes]:
            chunks: list[bytes] = []
            total = 0
            for chunk in resp.iter_bytes():
                total += len(chunk)
                if total > self._max_bytes:
                    raise ResponseTooLargeError(f"Response exceeded max_bytes={self._max_bytes}")
                chunks.append(chunk)
            resp_headers = {k.lower(): v for k, v in resp.headers.items()}
            return resp.status_code, resp_headers, b"".join(chunks)

        if self._transport is not None:
            client_kwargs: dict[str, Any] = {
                "follow_redirects": False,
                "trust_env": self._allow_proxy_env,
                "timeout": timeout,
                "transport": self._transport,
            }
            with (
                httpx.Client(**client_kwargs) as client,
                client.stream(method, url, **stream_kwargs) as resp,
            ):
                return _read_bounded(resp)

        parsed_target = urllib.parse.urlparse(url)
        pool_key = (
            ("proxy", parsed_target.scheme.lower(), parsed_host, parsed_target.port or 443)
            if self._allow_proxy_env
            else (
                "pinned",
                parsed_target.scheme.lower(),
                parsed_host,
                parsed_target.port or 443,
                parsed_target.hostname or "",
            )
        )
        pooled_client = self._get_pooled_client(pool_key)
        with pooled_client.stream(method, url, **stream_kwargs) as resp:
            return _read_bounded(resp)

    def request(
        self,
        method: str,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        json_body: dict[str, Any] | None = None,
        form_body: dict[str, str] | None = None,
        bearer_token: str | None = None,
        allowed_bearer_host: str | None = None,
        auth_header: str | None = None,
        allowed_auth_host: str | None = None,
        deadline_monotonic: float | None = None,
    ) -> FetchResponse:
        current_url = url
        redirects_left = self._max_redirects

        while True:
            parsed = validate_public_url(current_url, allow_http=False)
            host = (parsed.hostname or "").lower()
            port = parsed.port or 443

            remaining = (
                max(0.5, deadline_monotonic - time.monotonic())
                if deadline_monotonic is not None
                else self._request_timeout
            )
            if deadline_monotonic is not None and time.monotonic() >= deadline_monotonic:
                raise FetchTimeoutError(
                    f"Source deadline exceeded before {sanitize_url_for_log(current_url)}"
                )

            per_try_timeout = min(self._request_timeout, remaining)

            use_runner_github_routing = (
                not self._allow_proxy_env
                and self._transport is None
                and self._resolver is default_dns_resolver
                and host == "api.github.com"
                and os.environ.get("GITHUB_ACTIONS") == "true"
            )
            if self._allow_proxy_env or use_runner_github_routing:
                pinned_candidates: list[str] = []
                target_url = current_url
                req_headers = self._build_proxy_headers(parsed, headers)
                extensions: dict[str, Any] = {}
            else:
                pinned_candidates = self._resolve_pinned_ips(host, port)
                target_url, req_headers, extensions = self._build_pinned_url_and_headers(
                    parsed, pinned_candidates[0], headers
                )

            last_exc: Exception | None = None
            status_code = 0
            resp_headers: dict[str, str] = {}
            body = b""

            for attempt in range(self._max_retries + 1):
                if deadline_monotonic is not None and time.monotonic() >= deadline_monotonic:
                    raise FetchTimeoutError(
                        f"Source deadline exceeded for {sanitize_url_for_log(current_url)}"
                    )
                if attempt > 0 and len(pinned_candidates) > 1:
                    alt_ip = pinned_candidates[attempt % len(pinned_candidates)]
                    target_url, req_headers, extensions = self._build_pinned_url_and_headers(
                        parsed, alt_ip, headers
                    )
                try:
                    status_code, resp_headers, body = self._stream_single(
                        method,
                        target_url,
                        headers=req_headers,
                        extensions=extensions,
                        json_body=json_body,
                        form_body=form_body,
                        bearer_token=bearer_token,
                        allowed_bearer_host=allowed_bearer_host,
                        auth_header=auth_header,
                        allowed_auth_host=allowed_auth_host,
                        parsed_host=host,
                        timeout=per_try_timeout,
                    )
                    if status_code >= 500 and attempt < self._max_retries:
                        time.sleep(0.3 * (attempt + 1))
                        continue
                    last_exc = None
                    break
                except (httpx.TimeoutException, httpx.TransportError) as exc:
                    last_exc = exc
                    if attempt < self._max_retries:
                        time.sleep(0.3 * (attempt + 1))
                        continue
                    raise

            if last_exc is not None:
                raise last_exc

            if status_code in {301, 302, 303, 307, 308}:
                if redirects_left <= 0:
                    raise UnsafeTargetError("Exceeded maximum redirect hops")
                location = resp_headers.get("location", "").strip()
                if not location:
                    return FetchResponse(status_code, body, resp_headers, current_url)
                next_url = urllib.parse.urljoin(current_url, location)
                validate_public_url(next_url, allow_http=False)
                if status_code in {301, 302, 303} and method.upper() == "POST":
                    method = "GET"
                    json_body = None
                    form_body = None
                current_url = next_url
                redirects_left -= 1
                continue

            return FetchResponse(
                status_code=status_code,
                content=body,
                headers=resp_headers,
                final_url=current_url,
            )

    def get(
        self,
        url: str,
        *,
        headers: dict[str, str] | None = None,
        bearer_token: str | None = None,
        allowed_bearer_host: str | None = None,
        deadline_monotonic: float | None = None,
    ) -> FetchResponse:
        return self.request(
            "GET",
            url,
            headers=headers,
            bearer_token=bearer_token,
            allowed_bearer_host=allowed_bearer_host,
            deadline_monotonic=deadline_monotonic,
        )

    def post_json(
        self,
        url: str,
        *,
        json_body: dict[str, Any],
        headers: dict[str, str] | None = None,
        bearer_token: str | None = None,
        allowed_bearer_host: str | None = None,
        deadline_monotonic: float | None = None,
    ) -> FetchResponse:
        return self.request(
            "POST",
            url,
            headers=headers,
            json_body=json_body,
            bearer_token=bearer_token,
            allowed_bearer_host=allowed_bearer_host,
            deadline_monotonic=deadline_monotonic,
        )

    def post_form(
        self,
        url: str,
        *,
        form_body: dict[str, str],
        headers: dict[str, str] | None = None,
        auth_header: str | None = None,
        allowed_auth_host: str | None = None,
        deadline_monotonic: float | None = None,
    ) -> FetchResponse:
        return self.request(
            "POST",
            url,
            headers=headers,
            form_body=form_body,
            auth_header=auth_header,
            allowed_auth_host=allowed_auth_host,
            deadline_monotonic=deadline_monotonic,
        )
