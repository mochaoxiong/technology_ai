"""Shared base collector interface and timestamp parsing utilities."""

from __future__ import annotations

import calendar
import time
from abc import ABC, abstractmethod
from datetime import UTC, datetime
from typing import Any

from tech_radar.adapters.http_fetch import (
    FetchTimeoutError,
    PublicFetchClient,
    UnsafeTargetError,
    sanitize_error_text,
)
from tech_radar.models import Platform, SourceResult, SourceStatus


def parse_iso_utc(raw: str | None) -> datetime | None:
    if not raw or not isinstance(raw, str):
        return None
    text = raw.strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=UTC)
    return dt.astimezone(UTC)


def parse_struct_time_utc(st: Any) -> datetime | None:
    if st is None:
        return None
    try:
        ts = calendar.timegm(st)
        return datetime.fromtimestamp(ts, tz=UTC)
    except Exception:
        return None


def elapsed_ms(start_mono: float) -> int:
    return max(0, int((time.monotonic() - start_mono) * 1000))


def classify_http_error(status_code: int, body_text: str = "") -> SourceStatus:
    if status_code == 429:
        return SourceStatus.RATE_LIMITED
    if status_code == 403 and "rate limit" in body_text.lower():
        return SourceStatus.RATE_LIMITED
    return SourceStatus.ERROR


def error_result_from_exc(
    *,
    source_name: str,
    platform: Platform,
    started_at_utc: datetime,
    start_mono: float,
    exc: Exception,
) -> SourceResult:
    status = SourceStatus.ERROR
    if isinstance(exc, (FetchTimeoutError, TimeoutError)):
        msg = f"timeout: {sanitize_error_text(exc)}"
    elif isinstance(exc, UnsafeTargetError):
        msg = f"blocked: {sanitize_error_text(exc)}"
    else:
        msg = sanitize_error_text(exc)
    return SourceResult(
        source_name=source_name,
        platform=platform,
        status=status,
        records=[],
        duration_ms=elapsed_ms(start_mono),
        message=msg,
        started_at_utc=started_at_utc,
    )


class SourceCollector(ABC):
    """Abstract base class for all read-only data source collectors."""

    name: str
    platform: Platform

    def __init__(self, fetcher: PublicFetchClient) -> None:
        self._fetcher = fetcher

    @abstractmethod
    def collect(self, as_of_utc: datetime) -> SourceResult:
        """Fetch and parse records for this source within its deadline."""
