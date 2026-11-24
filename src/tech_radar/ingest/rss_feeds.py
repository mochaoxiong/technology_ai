"""Curated RSS / Atom feed collector rejecting non-feed HTTP 200 HTML responses."""

from __future__ import annotations

import hashlib
import re
import time
from datetime import datetime

import feedparser
from bs4 import BeautifulSoup

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import RssFeedsConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    parse_struct_time_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus


def _clean_html_summary(raw_html: str) -> str:
    if not raw_html:
        return ""
    soup = BeautifulSoup(raw_html, "html.parser")
    text = re.sub(r"\s+", " ", soup.get_text(" ", strip=True)).strip()
    return text[:900]


class RssFeedsCollector(SourceCollector):
    name = "rss_feeds"
    platform = Platform.RSS

    def __init__(self, fetcher: PublicFetchClient, config: RssFeedsConfig) -> None:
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
        records: list[RawRecord] = []
        feeds_ok = 0
        rate_limited = 0
        errors: list[str] = []

        for fcfg in self._config.feeds:
            if time.monotonic() >= deadline:
                errors.append("deadline reached")
                break
            try:
                resp = self._fetcher.get(fcfg.url, deadline_monotonic=deadline)
            except Exception as exc:
                errors.append(f"{fcfg.name}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if st == SourceStatus.RATE_LIMITED:
                    rate_limited += 1
                errors.append(f"{fcfg.name}: HTTP {resp.status_code}")
                continue

            parsed = feedparser.parse(resp.content)
            entries = getattr(parsed, "entries", []) or []
            feed_title = getattr(getattr(parsed, "feed", None), "title", None)
            # Reject HTML / non-feed HTTP 200 responses
            if getattr(parsed, "bozo", False) and not entries:
                errors.append(f"{fcfg.name}: invalid RSS/Atom XML")
                continue
            if not entries and not feed_title:
                errors.append(f"{fcfg.name}: non-feed HTTP 200 response")
                continue

            feeds_ok += 1
            for entry in entries[: self._config.max_entries_per_feed]:
                link = str(getattr(entry, "link", "") or "").strip()
                title = re.sub(r"\s+", " ", str(getattr(entry, "title", "") or "")).strip()
                if not link or not title:
                    continue
                pub_at = parse_struct_time_utc(
                    getattr(entry, "published_parsed", None)
                    or getattr(entry, "updated_parsed", None)
                )
                raw_desc = str(
                    getattr(entry, "summary", "") or getattr(entry, "description", "") or ""
                )
                summary = _clean_html_summary(raw_desc)
                tags = [
                    str(t.get("term")).strip()
                    for t in (getattr(entry, "tags", []) or [])
                    if isinstance(t, dict) and t.get("term")
                ]
                rec_id = hashlib.sha256(link.encode("utf-8")).hexdigest()[:16]
                records.append(
                    RawRecord(
                        source_name=fcfg.name,
                        platform=self.platform,
                        entity_type=EntityType.ARTICLE,
                        source_record_id=rec_id,
                        title=title,
                        url=link,
                        description=summary,
                        authors=[fcfg.name],
                        tags=tags[:10],
                        published_at_utc=pub_at,
                        fetched_at_utc=as_of_utc,
                        is_frontier_source=fcfg.is_frontier_source,
                        domain_hint=fcfg.domain_hint,
                    )
                )

        if feeds_ok == 0:
            status = SourceStatus.RATE_LIMITED if rate_limited > 0 else SourceStatus.ERROR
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
            message="; ".join(errors[:4])
            if errors
            else f"{len(records)} items across {feeds_ok} feeds",
            started_at_utc=as_of_utc,
        )
