"""Zero-key HelloGitHub featured open-source breakout collector."""

from __future__ import annotations

import json
import time
import urllib.parse
from datetime import UTC, datetime, timedelta

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import HelloGitHubConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    parse_iso_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus


class HelloGitHubCollector(SourceCollector):
    """Collects Chinese-community curated open-source picks from HelloGitHub public API."""

    name = "hellogithub"
    platform = Platform.COMMUNITY

    def __init__(self, fetcher: PublicFetchClient, config: HelloGitHubConfig) -> None:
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
        as_of_aware = as_of_utc if as_of_utc.tzinfo else as_of_utc.replace(tzinfo=UTC)
        cutoff = as_of_aware - timedelta(days=max(7, int(self._config.max_age_days)))

        records: list[RawRecord] = []
        seen_ids: set[str] = set()
        pages_ok = 0
        schema_changed = 0
        rate_limited = 0
        errors: list[str] = []

        base = self._config.url.rstrip("/") + "/"
        max_pages = max(1, min(3, int(self._config.pages)))

        for page in range(1, max_pages + 1):
            if time.monotonic() >= deadline or len(records) >= self._config.max_items:
                break
            params = urllib.parse.urlencode(
                {"sort_by": self._config.sort_by, "page": str(page)}
            )
            url = f"{base}?{params}"
            try:
                resp = self._fetcher.get(
                    url,
                    headers={"Accept": "application/json"},
                    deadline_monotonic=deadline,
                )
            except Exception as exc:
                errors.append(f"page {page}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if st == SourceStatus.RATE_LIMITED:
                    rate_limited += 1
                errors.append(f"page {page}: HTTP {resp.status_code}")
                continue

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                schema_changed += 1
                errors.append(f"page {page}: invalid JSON ({exc})")
                continue

            items = payload.get("data") if isinstance(payload, dict) else None
            if not isinstance(items, list):
                schema_changed += 1
                errors.append(f"page {page}: missing data list")
                continue

            pages_ok += 1
            for item in items:
                if not isinstance(item, dict):
                    continue
                item_id = str(item.get("item_id") or "").strip()
                full_name = str(item.get("full_name") or "").strip()
                if not item_id or not full_name or "/" not in full_name:
                    continue
                if item_id in seen_ids:
                    continue
                seen_ids.add(item_id)

                raw_upd = item.get("updated_at") or item.get("publish_at")
                pub_dt = parse_iso_utc(str(raw_upd)) if raw_upd else None
                if pub_dt is not None and pub_dt < cutoff:
                    continue

                zh_title = str(item.get("title") or "").strip()
                zh_summary = str(item.get("summary") or "").strip()
                title = f"{full_name}：{zh_title}" if zh_title else full_name
                clicks = float(item.get("clicks_total") or 0)
                comments = float(item.get("comment_total") or 0)
                scaled_points = round(min(120.0, max(10.0, comments * 3.0 + clicks / 120.0)), 1)
                lang = str(item.get("primary_lang") or "").strip() or None
                tags = ["hellogithub"]
                if lang:
                    tags.append(lang.lower())

                records.append(
                    RawRecord(
                        source_name=self.name,
                        platform=self.platform,
                        entity_type=EntityType.DISCUSSION,
                        source_record_id=f"hellogithub:{item_id}",
                        title=title,
                        url=f"https://hellogithub.com/repository/{item_id}",
                        target_url=f"https://github.com/{full_name}",
                        description=zh_summary,
                        authors=["HelloGitHub"],
                        tags=tags,
                        language=lang,
                        published_at_utc=pub_dt,
                        updated_at_utc=pub_dt,
                        fetched_at_utc=as_of_utc,
                        metrics={
                            "points": scaled_points,
                            "num_comments": comments,
                        },
                    )
                )
                if len(records) >= self._config.max_items:
                    break

        if pages_ok == 0:
            if rate_limited > 0:
                status = SourceStatus.RATE_LIMITED
            elif schema_changed > 0:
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
            message="; ".join(errors[:3]) if errors else f"{len(records)} HelloGitHub picks",
            started_at_utc=as_of_utc,
        )
