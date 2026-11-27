"""arXiv Atom API collector enforcing single-connection >= 3.0s spacing."""

from __future__ import annotations

import re
import time
import urllib.parse
from collections.abc import Callable
from datetime import datetime

import feedparser

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import ArxivConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    parse_struct_time_utc,
)
from tech_radar.ingest.huggingface import split_arxiv_id
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus

_ARXIV_URL_ID_RE = re.compile(r"/abs/(.+)$")


class ArxivCollector(SourceCollector):
    name = "arxiv"
    platform = Platform.ARXIV

    def __init__(
        self,
        fetcher: PublicFetchClient,
        config: ArxivConfig,
        *,
        clock: Callable[[], float] | None = None,
        sleeper: Callable[[float], None] | None = None,
    ) -> None:
        super().__init__(fetcher)
        self._config = config
        self._clock = clock or time.monotonic
        self._sleeper = sleeper or time.sleep

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = self._clock()
        http_deadline = time.monotonic() + self._config.deadline_seconds
        if not self._config.enabled:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                started_at_utc=as_of_utc,
                message="Disabled in config",
            )

        deadline = start_mono + self._config.deadline_seconds
        last_req_ts: float | None = None
        by_id: dict[str, RawRecord] = {}
        ok_cats = 0
        rate_limited = 0
        schema_errors = 0
        errors: list[str] = []

        for cat in self._config.categories:
            now = self._clock()
            if now >= deadline:
                errors.append("deadline reached")
                break
            if last_req_ts is not None:
                wait_for = self._config.min_interval_seconds - (now - last_req_ts)
                if wait_for > 0:
                    if now + wait_for >= deadline:
                        errors.append(f"{cat}: skipped due to deadline")
                        break
                    self._sleeper(wait_for)

            params = urllib.parse.urlencode(
                {
                    "search_query": f"cat:{cat}",
                    "sortBy": "submittedDate",
                    "sortOrder": "descending",
                    "max_results": str(self._config.max_results_per_category),
                }
            )
            url = f"{self._config.base_url}?{params}"
            last_req_ts = self._clock()
            try:
                resp = self._fetcher.get(url, deadline_monotonic=http_deadline)
            except Exception as exc:
                errors.append(f"{cat}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if st == SourceStatus.RATE_LIMITED:
                    rate_limited += 1
                errors.append(f"{cat}: HTTP {resp.status_code}")
                continue

            parsed = feedparser.parse(resp.content)
            entries = getattr(parsed, "entries", []) or []
            if getattr(parsed, "bozo", False) and not entries:
                schema_errors += 1
                errors.append(f"{cat}: invalid Atom XML")
                continue

            ok_cats += 1
            for entry in entries:
                raw_id = str(getattr(entry, "id", "") or "")
                m = _ARXIV_URL_ID_RE.search(raw_id)
                id_token = m.group(1) if m else raw_id.rsplit("/", 1)[-1]
                base_id, ver = split_arxiv_id(id_token)
                if not base_id:
                    continue

                title = re.sub(r"\s+", " ", str(getattr(entry, "title", "") or base_id)).strip()
                summary = re.sub(r"\s+", " ", str(getattr(entry, "summary", "") or "")).strip()
                pub_at = parse_struct_time_utc(getattr(entry, "published_parsed", None))
                upd_at = parse_struct_time_utc(getattr(entry, "updated_parsed", None))
                authors = [
                    str(a.get("name")).strip()
                    for a in (getattr(entry, "authors", []) or [])
                    if isinstance(a, dict) and a.get("name")
                ]
                tags = [
                    str(t.get("term")).strip()
                    for t in (getattr(entry, "tags", []) or [])
                    if isinstance(t, dict) and t.get("term")
                ]

                if base_id in by_id:
                    existing = by_id[base_id]
                    for tg in tags:
                        if tg not in existing.tags:
                            existing.tags.append(tg)
                    continue

                by_id[base_id] = RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.PAPER,
                    source_record_id=base_id,
                    title=title,
                    url=f"https://arxiv.org/abs/{base_id}",
                    description=summary[:1200],
                    authors=authors[:12],
                    tags=tags[:12],
                    published_at_utc=pub_at,
                    updated_at_utc=upd_at,
                    fetched_at_utc=as_of_utc,
                    arxiv_id=base_id,
                    arxiv_version=ver,
                    is_frontier_source=True,
                    domain_hint="multimodal_vision"
                    if cat == "cs.CV"
                    else ("manufacturing_physical_ai" if cat == "cs.RO" else None),
                )

        records = list(by_id.values())
        if ok_cats == 0:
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
            duration_ms=max(0, int((self._clock() - start_mono) * 1000)),
            message="; ".join(errors[:3]) if errors else f"{len(records)} papers ({ok_cats} cats)",
            started_at_utc=as_of_utc,
        )
