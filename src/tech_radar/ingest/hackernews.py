"""Hacker News collector (Algolia primary + official Firebase fallback + self-post grounding)."""

from __future__ import annotations

import html
import json
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import UTC, datetime, timedelta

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
from tech_radar.process.grounding import extract_grounded_target_url

_WS_RE = re.compile(r"\s+")
_HN_SELF_HOSTS = frozenset({"news.ycombinator.com", "ycombinator.com"})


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
        # Reserve time for official Firebase fallback so Algolia timeouts can never starve HN!
        fb_reserve = 16.0 if self._config.deadline_seconds >= 30.0 else 12.0
        algolia_deadline = start_mono + max(8.0, self._config.deadline_seconds - fb_reserve)
        cutoff_epoch = int((as_of_utc - timedelta(hours=self._config.lookback_hours)).timestamp())
        week_cutoff_epoch = int((as_of_utc - timedelta(days=7)).timestamp())
        recent_params = urllib.parse.urlencode(
            {
                "tags": "story",
                "numericFilters": f"points>{self._config.min_points},created_at_i>{cutoff_epoch}",
                "hitsPerPage": "50",
            }
        )
        weekly_min_pts = max(250, self._config.min_points * 4)
        weekly_params = urllib.parse.urlencode(
            {
                "tags": "story",
                "numericFilters": f"points>{weekly_min_pts},created_at_i>{week_cutoff_epoch}",
                "hitsPerPage": "35",
            }
        )
        ask_min_pts = max(100, self._config.min_points)
        ask_hn_params = urllib.parse.urlencode(
            {
                "tags": "ask_hn",
                "numericFilters": f"points>{ask_min_pts},created_at_i>{week_cutoff_epoch}",
                "hitsPerPage": "15",
            }
        )
        weekly_base = self._config.recent_url.replace("/search_by_date", "/search")
        urls = [
            ("front_page", self._config.front_page_url),
            ("recent", f"{self._config.recent_url}?{recent_params}"),
            ("weekly_high_heat", f"{weekly_base}?{weekly_params}"),
            ("ask_hn_weekly", f"{weekly_base}?{ask_hn_params}"),
        ]

        by_id: dict[str, RawRecord] = {}
        ok_queries = 0
        front_page_ok = False
        schema_errors = 0
        rate_limited = 0
        errors: list[str] = []

        for label, url in urls:
            now_m = time.monotonic()
            if now_m >= algolia_deadline:
                errors.append(f"{label}: algolia budget exceeded")
                break
            query_deadline = min(algolia_deadline, now_m + 9.0)
            try:
                resp = self._fetcher.get(url, deadline_monotonic=query_deadline)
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
            if label == "front_page":
                front_page_ok = True
            for hit in hits:
                if not isinstance(hit, dict) or not hit.get("objectID") or not hit.get("title"):
                    continue
                oid = str(hit["objectID"])
                title = str(hit["title"]).strip()
                pub_at = parse_iso_utc(hit.get("created_at"))
                raw_story_html = str(hit.get("story_text") or "")
                raw_url = str(hit["url"]).strip() if hit.get("url") else None
                target_url, linked_gh = extract_grounded_target_url(
                    title=title,
                    body_text=html.unescape(raw_story_html),
                    direct_url=raw_url,
                    self_hosts=_HN_SELF_HOSTS,
                )
                author = str(hit["author"]) if hit.get("author") else None
                rec = RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.DISCUSSION,
                    source_record_id=oid,
                    title=title,
                    url=f"https://news.ycombinator.com/item?id={oid}",
                    target_url=target_url or raw_url,
                    linked_github_url=linked_gh,
                    description=_clean_story_text(raw_story_html),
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

        # Official HN Firebase fallback whenever Algolia fails completely OR misses front_page
        firebase_used = False
        if (
            (ok_queries == 0 or not front_page_ok)
            and time.monotonic() < deadline - 2.0
            and self._config.firebase_top_url
        ):
            fb_records = self._collect_firebase_fallback(as_of_utc, deadline)
            if fb_records:
                firebase_used = True
                ok_queries += 1
                for rec in fb_records:
                    if rec.source_record_id not in by_id:
                        by_id[rec.source_record_id] = rec

        records = list(by_id.values())
        if ok_queries == 0:
            if rate_limited > 0:
                status = SourceStatus.RATE_LIMITED
            elif schema_errors > 0:
                status = SourceStatus.SCHEMA_CHANGED
            else:
                status = SourceStatus.ERROR
        elif errors and not firebase_used:
            status = SourceStatus.PARTIAL
        elif not records:
            status = SourceStatus.OK_EMPTY
        else:
            status = SourceStatus.OK

        if firebase_used and errors:
            msg = f"{len(records)} HN stories (Firebase fallback; {errors[0]})"
        elif firebase_used:
            msg = f"{len(records)} HN stories (Firebase fallback)"
        elif errors:
            msg = "; ".join(errors[:3])
        else:
            msg = f"{len(records)} HN stories"

        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message=msg,
            started_at_utc=as_of_utc,
        )

    def _collect_firebase_fallback(
        self, as_of_utc: datetime, deadline: float
    ) -> list[RawRecord]:
        try:
            top_resp = self._fetcher.get(
                self._config.firebase_top_url,
                deadline_monotonic=min(deadline, time.monotonic() + 8.0),
            )
            if top_resp.status_code != 200:
                return []
            story_ids = json.loads(top_resp.text)
            if not isinstance(story_ids, list) or not story_ids:
                return []
        except Exception:
            return []

        picked_ids = [
            int(sid)
            for sid in story_ids[: max(1, self._config.firebase_fallback_limit)]
            if isinstance(sid, int) or (isinstance(sid, str) and sid.isdigit())
        ]
        if not picked_ids:
            return []

        def _fetch_one(sid: int) -> RawRecord | None:
            if time.monotonic() >= deadline:
                return None
            item_url = self._config.firebase_item_url_template.format(item_id=sid)
            try:
                iresp = self._fetcher.get(
                    item_url, deadline_monotonic=min(deadline, time.monotonic() + 6.0)
                )
                if iresp.status_code != 200:
                    return None
                item = json.loads(iresp.text)
            except Exception:
                return None
            if not isinstance(item, dict) or item.get("type") != "story" or item.get("dead"):
                return None
            title = str(item.get("title") or "").strip()
            if not title:
                return None
            oid = str(item.get("id") or sid)
            score = float(item.get("score") or 0)
            if score < max(15, self._config.min_points // 2):
                return None
            ts = item.get("time")
            pub_at = (
                datetime.fromtimestamp(float(ts), tz=UTC)
                if isinstance(ts, (int, float)) and ts > 0
                else None
            )
            max_age = timedelta(hours=max(168, self._config.lookback_hours))
            if pub_at is not None and (as_of_utc - pub_at) > max_age:
                return None
            raw_html = str(item.get("text") or "")
            raw_url = str(item["url"]).strip() if item.get("url") else None
            target_url, linked_gh = extract_grounded_target_url(
                title=title,
                body_text=html.unescape(raw_html),
                direct_url=raw_url,
                self_hosts=_HN_SELF_HOSTS,
            )
            author = str(item["by"]) if item.get("by") else None
            return RawRecord(
                source_name=self.name,
                platform=self.platform,
                entity_type=EntityType.DISCUSSION,
                source_record_id=oid,
                title=title,
                url=f"https://news.ycombinator.com/item?id={oid}",
                target_url=target_url or raw_url,
                linked_github_url=linked_gh,
                description=_clean_story_text(raw_html),
                authors=[author] if author else [],
                published_at_utc=pub_at,
                created_at_utc=pub_at,
                fetched_at_utc=as_of_utc,
                hn_story_id=oid,
                metrics={
                    "points": float(item.get("score") or 0),
                    "num_comments": float(item.get("descendants") or 0),
                },
            )

        out: list[RawRecord] = []
        with ThreadPoolExecutor(max_workers=6) as pool:
            futs = {pool.submit(_fetch_one, sid): idx for idx, sid in enumerate(picked_ids)}
            indexed: list[tuple[int, RawRecord]] = []
            for fut in as_completed(futs):
                rec = fut.result()
                if rec is not None:
                    indexed.append((futs[fut], rec))
            indexed.sort(key=lambda pair: pair[0])
            out = [r for _, r in indexed]
        return out
