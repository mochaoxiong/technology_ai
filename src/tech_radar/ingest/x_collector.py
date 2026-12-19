"""Pluggable X (Twitter) collector with explicit compliance & export_restricted gating."""

from __future__ import annotations

import json
import re
import time
import urllib.parse
from datetime import datetime

import feedparser

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import XSourceConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    parse_iso_utc,
    parse_struct_time_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus

_X_STATUS_RE = re.compile(r"https?://(?:x|twitter)\.com/([^/]+)/status/(\d+)", re.I)


class XCollector(SourceCollector):
    name = "x"
    platform = Platform.X

    def __init__(
        self,
        fetcher: PublicFetchClient,
        config: XSourceConfig,
        *,
        x_bearer_token: str | None = None,
        tavily_api_key: str | None = None,
    ) -> None:
        super().__init__(fetcher)
        self._config = config
        self._x_bearer_token = x_bearer_token
        self._tavily_api_key = tavily_api_key

    def _resolve_mode(self) -> str:
        if not self._config.enabled:
            return "disabled"
        mode = self._config.mode.strip().lower()
        if mode != "auto":
            return mode
        if self._x_bearer_token:
            return "x_api_v2"
        if self._tavily_api_key:
            return "tavily_x_search"
        if self._config.custom_rss_urls:
            return "custom_rss"
        return "disabled"

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = time.monotonic()
        mode = self._resolve_mode()
        if mode == "disabled":
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                duration_ms=elapsed_ms(start_mono),
                message=(
                    "Disabled: configure X_BEARER_TOKEN, TAVILY_API_KEY, "
                    "or sources.yaml x.custom_rss_urls"
                ),
                started_at_utc=as_of_utc,
            )

        deadline = start_mono + self._config.deadline_seconds
        if mode == "x_api_v2":
            return self._collect_x_api_v2(as_of_utc, start_mono, deadline)
        if mode == "tavily_x_search":
            return self._collect_tavily(as_of_utc, start_mono, deadline)
        if mode == "custom_rss":
            return self._collect_custom_rss(as_of_utc, start_mono, deadline)

        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=SourceStatus.DISABLED,
            duration_ms=elapsed_ms(start_mono),
            message=f"Unsupported X mode: {mode}",
            started_at_utc=as_of_utc,
        )

    def _collect_x_api_v2(
        self, as_of_utc: datetime, start_mono: float, deadline: float
    ) -> SourceResult:
        if not self._x_bearer_token:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                duration_ms=elapsed_ms(start_mono),
                message="X_BEARER_TOKEN missing for x_api_v2 mode",
                started_at_utc=as_of_utc,
            )

        export_restricted = not self._config.allow_public_export
        queries = self._config.search_queries or ["(LLM OR Vision OR Robotics) -is:retweet lang:en"]
        records: list[RawRecord] = []
        errors: list[str] = []
        ok_calls = 0

        for q in queries:
            params = urllib.parse.urlencode(
                {
                    "query": q,
                    "max_results": "20",
                    "tweet.fields": "created_at,public_metrics,author_id",
                    "expansions": "author_id",
                    "user.fields": "username,name",
                }
            )
            url = f"https://api.x.com/2/tweets/search/recent?{params}"
            try:
                resp = self._fetcher.get(
                    url,
                    bearer_token=self._x_bearer_token,
                    allowed_bearer_host="api.x.com",
                    deadline_monotonic=deadline,
                )
            except Exception as exc:
                errors.append(sanitize_error_text(exc))
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if st == SourceStatus.RATE_LIMITED and ok_calls == 0:
                    return SourceResult(
                        source_name=self.name,
                        platform=self.platform,
                        status=SourceStatus.RATE_LIMITED,
                        duration_ms=elapsed_ms(start_mono),
                        message=f"X API HTTP {resp.status_code}",
                        started_at_utc=as_of_utc,
                    )
                errors.append(f"HTTP {resp.status_code}")
                continue

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                errors.append(f"invalid JSON ({exc})")
                continue
            if not isinstance(payload, dict):
                errors.append("unexpected JSON root")
                continue
            users = {
                str(u["id"]): str(u.get("username") or u.get("name") or "")
                for u in (payload.get("includes", {}).get("users") or [])
                if isinstance(u, dict) and u.get("id")
            }
            ok_calls += 1
            for tw in payload.get("data") or []:
                if not isinstance(tw, dict) or not tw.get("id"):
                    continue
                tid = str(tw["id"])
                text = str(tw.get("text") or "").strip()
                handle = users.get(str(tw.get("author_id") or ""), "i")
                pm = tw.get("public_metrics") or {}
                records.append(
                    RawRecord(
                        source_name="x_api_v2",
                        platform=self.platform,
                        entity_type=EntityType.POST,
                        source_record_id=tid,
                        title=text[:140] or f"X post {tid}",
                        url=f"https://x.com/{handle}/status/{tid}",
                        description=text,
                        authors=[f"@{handle}"] if handle != "i" else [],
                        published_at_utc=parse_iso_utc(tw.get("created_at")),
                        fetched_at_utc=as_of_utc,
                        x_tweet_id=tid,
                        export_restricted=export_restricted,
                        metrics={
                            "likes": float(pm.get("like_count") or 0),
                            "reposts": float(pm.get("retweet_count") or 0),
                        },
                    )
                )

        status = (
            SourceStatus.ERROR
            if ok_calls == 0
            else (
                SourceStatus.PARTIAL
                if errors
                else (SourceStatus.OK if records else SourceStatus.OK_EMPTY)
            )
        )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message="; ".join(errors[:3]) if errors else f"{len(records)} X posts (x_api_v2)",
            started_at_utc=as_of_utc,
        )

    def _collect_tavily(
        self, as_of_utc: datetime, start_mono: float, deadline: float
    ) -> SourceResult:
        if not self._tavily_api_key:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                duration_ms=elapsed_ms(start_mono),
                message="TAVILY_API_KEY missing for tavily_x_search mode",
                started_at_utc=as_of_utc,
            )

        export_restricted = not self._config.allow_public_export
        records: list[RawRecord] = []
        seen_ids: set[str] = set()
        errors: list[str] = []
        ok_calls = 0

        for query in self._config.search_queries or ["LLM Vision Manufacturing AI"]:
            body = {
                "api_key": self._tavily_api_key,
                "query": query,
                "include_domains": ["x.com"],
                "max_results": 10,
                "topic": "news",
            }
            try:
                resp = self._fetcher.post_json(
                    "https://api.tavily.com/search",
                    json_body=body,
                    deadline_monotonic=deadline,
                )
            except Exception as exc:
                errors.append(sanitize_error_text(exc))
                continue
            if resp.status_code != 200:
                errors.append(f"Tavily HTTP {resp.status_code}")
                continue
            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                errors.append(f"Tavily invalid JSON ({exc})")
                continue
            if not isinstance(payload, dict):
                errors.append("Tavily unexpected JSON root")
                continue
            ok_calls += 1
            for item in payload.get("results") or []:
                if not isinstance(item, dict) or not item.get("url"):
                    continue
                url = str(item["url"])
                m = _X_STATUS_RE.search(url)
                if not m:
                    continue
                handle, tid = m.group(1), m.group(2)
                if tid in seen_ids:
                    continue
                seen_ids.add(tid)
                records.append(
                    RawRecord(
                        source_name="x_tavily",
                        platform=self.platform,
                        entity_type=EntityType.POST,
                        source_record_id=tid,
                        title=str(item.get("title") or f"@{handle} post {tid}")[:160],
                        url=f"https://x.com/{handle}/status/{tid}",
                        description=str(item.get("content") or "")[:700],
                        authors=[f"@{handle}"],
                        published_at_utc=parse_iso_utc(item.get("published_date")),
                        fetched_at_utc=as_of_utc,
                        x_tweet_id=tid,
                        export_restricted=export_restricted,
                    )
                )

        status = (
            SourceStatus.ERROR
            if ok_calls == 0
            else (
                SourceStatus.PARTIAL
                if errors
                else (SourceStatus.OK if records else SourceStatus.OK_EMPTY)
            )
        )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message="; ".join(errors[:3]) if errors else f"{len(records)} X posts (tavily)",
            started_at_utc=as_of_utc,
        )

    def _collect_custom_rss(
        self, as_of_utc: datetime, start_mono: float, deadline: float
    ) -> SourceResult:
        if not self._config.custom_rss_urls:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                duration_ms=elapsed_ms(start_mono),
                message="custom_rss_urls empty",
                started_at_utc=as_of_utc,
            )

        export_restricted = not self._config.allow_public_export
        records: list[RawRecord] = []
        seen_ids: set[str] = set()
        errors: list[str] = []
        ok_feeds = 0

        for url in self._config.custom_rss_urls:
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline)
            except Exception as exc:
                errors.append(sanitize_error_text(exc))
                continue
            if resp.status_code != 200:
                errors.append(f"HTTP {resp.status_code}")
                continue
            parsed = feedparser.parse(resp.content)
            entries = getattr(parsed, "entries", []) or []
            if getattr(parsed, "bozo", False) and not entries:
                errors.append("Invalid RSS XML")
                continue
            ok_feeds += 1
            for entry in entries[:20]:
                link = str(getattr(entry, "link", "") or "").strip()
                m = _X_STATUS_RE.search(link)
                tid = m.group(2) if m else link.rsplit("/", 1)[-1]
                handle = m.group(1) if m else "x"
                if not tid or tid in seen_ids:
                    continue
                seen_ids.add(tid)
                records.append(
                    RawRecord(
                        source_name="x_custom_rss",
                        platform=self.platform,
                        entity_type=EntityType.POST,
                        source_record_id=tid,
                        title=str(getattr(entry, "title", "") or f"@{handle} {tid}")[:160],
                        url=f"https://x.com/{handle}/status/{tid}" if m else link,
                        description=str(getattr(entry, "summary", "") or "")[:700],
                        authors=[f"@{handle}"] if m else [],
                        published_at_utc=parse_struct_time_utc(
                            getattr(entry, "published_parsed", None)
                        ),
                        fetched_at_utc=as_of_utc,
                        x_tweet_id=tid if m else None,
                        export_restricted=export_restricted,
                    )
                )

        status = (
            SourceStatus.ERROR
            if ok_feeds == 0
            else (
                SourceStatus.PARTIAL
                if errors
                else (SourceStatus.OK if records else SourceStatus.OK_EMPTY)
            )
        )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message="; ".join(errors[:3]) if errors else f"{len(records)} X posts (custom_rss)",
            started_at_utc=as_of_utc,
        )
