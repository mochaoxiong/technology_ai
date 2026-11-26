"""Hacker News Algolia collector (front page + high-signal recent stories)."""

from __future__ import annotations

import html
import json
import re
import time
import urllib.parse
from datetime import datetime, timedelta

from bs4 import BeautifulSoup

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import HackerNewsConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    parse_iso_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus

_WS_RE = re.compile(r"\s+")


def _clean_story_text(raw: object) -> str:
    if not raw or not isinstance(raw, str):
        return ""
    text = BeautifulSoup(html.unescape(raw), "html.parser").get_text(" ", strip=True)
    return _WS_RE.sub(" ", text).strip()[:600]


class HackerNewsCollector(SourceCollector):
    name = "hackernews"
    platform = Platform.HACKERNEWS

    def __init__(self, fetcher: PublicFetchClient, config: HackerNewsConfig) -> None:
        super().__init__(fetcher)
        self._config = config

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = time.monotonic()
        if not self._config.enabled:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                started_at_utc=as_of_utc,
                message="Disabled in config",
            )

        deadline = start_mono + self._config.deadline_seconds
        cutoff_epoch = int((as_of_utc - timedelta(hours=self._config.lookback_hours)).timestamp())
        recent_params = urllib.parse.urlencode(
            {
                "tags": "story",
                "numericFilters": f"points>{self._config.min_points},created_at_i>{cutoff_epoch}",
                "hitsPerPage": "40",
            }
        )
        urls = [
            ("front_page", self._config.front_page_url),
            ("recent", f"{self._config.recent_url}?{recent_params}"),
        ]

        by_id: dict[str, RawRecord] = {}
        ok_queries = 0
        schema_errors = 0
        rate_limited = 0
        errors: list[str] = []

        for label, url in urls:
            if time.monotonic() >= deadline:
                errors.append(f"{label}: deadline exceeded")
                break
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline)
            except Exception as exc:
                errors.append(f"{label}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if st == SourceStatus.RATE_LIMITED:
                    rate_limited += 1
                errors.append(f"{label}: HTTP {resp.status_code}")
                continue

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                schema_errors += 1
                errors.append(f"{label}: invalid JSON ({exc})")
                continue

            hits = payload.get("hits") if isinstance(payload, dict) else None
            if not isinstance(hits, list):
                schema_errors += 1
                errors.append(f"{label}: missing hits list")
                continue

            ok_queries += 1
            for hit in hits:
                if not isinstance(hit, dict) or not hit.get("objectID") or not hit.get("title"):
                    continue
                oid = str(hit["objectID"])
                pub_at = parse_iso_utc(hit.get("created_at"))
                target_url = str(hit["url"]).strip() if hit.get("url") else None
                author = str(hit["author"]) if hit.get("author") else None
                rec = RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.DISCUSSION,
                    source_record_id=oid,
                    title=str(hit["title"]).strip(),
                    url=f"https://news.ycombinator.com/item?id={oid}",
                    target_url=target_url,
                    description=_clean_story_text(hit.get("story_text")),
                    authors=[author] if author else [],
                    published_at_utc=pub_at,
                    created_at_utc=pub_at,
                    fetched_at_utc=as_of_utc,
                    hn_story_id=oid,
                    metrics={
                        "points": float(hit.get("points") or 0),
                        "num_comments": float(hit.get("num_comments") or 0),
                    },
                )
                if oid not in by_id:
                    by_id[oid] = rec

        records = list(by_id.values())
        if ok_queries == 0:
            if rate_limited > 0:
                status = SourceStatus.RATE_LIMITED
            elif schema_errors > 0:
                status = SourceStatus.SCHEMA_CHANGED
            else:
                status = SourceStatus.ERROR
        elif errors:
            status = SourceStatus.PARTIAL
        elif not records:
            status = SourceStatus.OK_EMPTY
        else:
            status = SourceStatus.OK

        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message="; ".join(errors[:3]) if errors else f"{len(records)} HN stories",
            started_at_utc=as_of_utc,
        )
