"""GitHub Search API collector for newly created rising repositories."""

from __future__ import annotations

import json
import time
import urllib.parse
from collections.abc import Callable
from datetime import datetime, timedelta

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import GitHubRisingConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    parse_iso_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus


class GitHubRisingCollector(SourceCollector):
    name = "github_rising"
    platform = Platform.GITHUB

    def __init__(
        self,
        fetcher: PublicFetchClient,
        config: GitHubRisingConfig,
        *,
        clock: Callable[[], float] = time.monotonic,
        sleeper: Callable[[float], None] = time.sleep,
    ) -> None:
        super().__init__(fetcher)
        self._config = config
        self._clock = clock
        self._sleep = sleeper

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = self._clock()
        if not self._config.enabled:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                started_at_utc=as_of_utc,
                message="Disabled in config",
            )

        deadline = start_mono + self._config.deadline_seconds
        by_ghid: dict[int, RawRecord] = {}
        queries_ok = 0
        incomplete_seen = False
        rate_limited = 0
        schema_changed = 0
        errors: list[str] = []
        has_token = bool(getattr(self._fetcher, "_github_token", None))
        min_gap = 0.25 if has_token else max(0.0, float(self._config.min_interval_seconds))
        last_req_at: float | None = None

        for q_idx, qcfg in enumerate(self._config.queries):
            now_m = self._clock()
            if now_m >= deadline:
                errors.append("deadline reached")
                break
            if last_req_at is not None and min_gap > 0:
                wait_s = min_gap - (now_m - last_req_at)
                if wait_s > 0:
                    if now_m + wait_s >= deadline:
                        errors.append("deadline reached during rate-limit pacing")
                        break
                    self._sleep(wait_s)
            q_mode = (qcfg.mode or "created").strip().lower()
            q_days = qcfg.lookback_days or (7 if q_mode == "pushed" else self._config.lookback_days)
            q_cutoff = (as_of_utc - timedelta(days=q_days)).strftime("%Y-%m-%d")
            q_min_stars = (
                qcfg.min_stars
                if qcfg.min_stars is not None
                else (1500 if q_mode == "pushed" else self._config.min_stars)
            )
            date_qual = f"pushed:>={q_cutoff}" if q_mode == "pushed" else f"created:>={q_cutoff}"
            extra_quals: list[str] = [date_qual]
            if q_mode == "created" and qcfg.pushed_within_days:
                pushed_cutoff = (as_of_utc - timedelta(days=qcfg.pushed_within_days)).strftime(
                    "%Y-%m-%d"
                )
                extra_quals.append(f"pushed:>={pushed_cutoff}")
            q_part = (qcfg.q or "").strip()
            full_q = f"{q_part} {' '.join(extra_quals)} stars:>={q_min_stars}".strip()
            params = urllib.parse.urlencode(
                {
                    "q": full_q,
                    "sort": "stars",
                    "order": "desc",
                    "per_page": str(self._config.per_page),
                }
            )
            url = f"https://api.github.com/search/repositories?{params}"
            headers = {"Accept": "application/vnd.github+json"}
            last_req_at = self._clock()
            try:
                resp = self._fetcher.get(url, headers=headers, deadline_monotonic=deadline)
            except Exception as exc:
                errors.append(f"{qcfg.name}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                is_rl = (
                    st == SourceStatus.RATE_LIMITED
                    or resp.headers.get("x-ratelimit-remaining") == "0"
                )
                if is_rl:
                    rate_limited += 1
                    errors.append(f"{qcfg.name}: HTTP {resp.status_code} (rate limited)")
                    break
                errors.append(f"{qcfg.name}: HTTP {resp.status_code}")
                continue

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                schema_changed += 1
                errors.append(f"{qcfg.name}: invalid JSON ({exc})")
                continue

            if not isinstance(payload, dict) or not isinstance(payload.get("items"), list):
                schema_changed += 1
                errors.append(f"{qcfg.name}: missing items list")
                continue

            queries_ok += 1
            if payload.get("incomplete_results") is True:
                incomplete_seen = True
            if payload.get("total_count") == 0 and not payload["items"]:
                errors.append(f"{qcfg.name}: 0 results (check query syntax)")

            for item in payload["items"]:
                if not isinstance(item, dict) or "id" not in item or "full_name" not in item:
                    continue
                ghid = int(item["id"])
                slug = str(item["full_name"])
                created_at = parse_iso_utc(item.get("created_at"))
                pushed_at = parse_iso_utc(item.get("pushed_at"))
                lic = item.get("license")
                license_name = (
                    str(lic.get("spdx_id"))
                    if isinstance(lic, dict) and lic.get("spdx_id")
                    else None
                )
                topics = [str(t) for t in (item.get("topics") or []) if isinstance(t, str)]
                rec = RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.REPO,
                    source_record_id=str(ghid),
                    title=slug,
                    url=str(item.get("html_url") or f"https://github.com/{slug}"),
                    description=str(item.get("description") or ""),
                    tags=topics,
                    language=str(item["language"]) if item.get("language") else None,
                    license_name=license_name,
                    created_at_utc=created_at,
                    published_at_utc=created_at,
                    updated_at_utc=pushed_at,
                    fetched_at_utc=as_of_utc,
                    github_id=ghid,
                    github_slug=slug,
                    is_private=bool(item.get("private", False)),
                    domain_hint=None,
                    metrics={
                        "stars_total": float(item.get("stargazers_count") or 0),
                        "forks": float(item.get("forks_count") or 0),
                    },
                )
                if ghid not in by_ghid:
                    by_ghid[ghid] = rec

            # Proactive quota guard using x-ratelimit-remaining / x-ratelimit-reset
            rem_hdr = resp.headers.get("x-ratelimit-remaining")
            if rem_hdr == "0" and q_idx + 1 < len(self._config.queries):
                reset_hdr = resp.headers.get("x-ratelimit-reset")
                waited = False
                if reset_hdr and reset_hdr.isdigit():
                    wait_reset = max(0.5, float(int(reset_hdr)) - time.time() + 0.5)
                    if wait_reset <= 30.0 and (self._clock() + wait_reset + 2.0) < deadline:
                        self._sleep(wait_reset)
                        waited = True
                if not waited:
                    errors.append("rate-limit quota exhausted (x-ratelimit-remaining=0)")
                    break

        records = list(by_ghid.values())
        if queries_ok == 0:
            if rate_limited > 0:
                status = SourceStatus.RATE_LIMITED
            elif schema_changed > 0:
                status = SourceStatus.SCHEMA_CHANGED
            else:
                status = SourceStatus.ERROR
        elif errors or incomplete_seen:
            status = SourceStatus.PARTIAL
        elif not records:
            status = SourceStatus.OK_EMPTY
        else:
            status = SourceStatus.OK

        msg_parts = errors[:3]
        if incomplete_seen:
            msg_parts.append("incomplete_results=true")
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message="; ".join(msg_parts) if msg_parts else f"{len(records)} rising repos",
            started_at_utc=as_of_utc,
        )
