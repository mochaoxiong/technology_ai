"""Zero-key Discourse technical forum collector (NVIDIA / ROS / Hugging Face / PyTorch)."""

from __future__ import annotations

import json
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import DiscourseForumItemConfig, DiscourseForumsConfig
from tech_radar.ingest.base import SourceCollector, elapsed_ms, parse_iso_utc
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus
from tech_radar.process.grounding import contains_link_shortener, extract_grounded_target_url

_WS_RE = re.compile(r"\s+")
_PINNED_NOISE_RE = re.compile(
    r"(?:^(?:about the .+ category|welcome to |read this first|forum guidelines|"
    r"community guidelines|faq|housekeeping)\b|"
    r"\b(?:we are hiring|job opening|software\s*&\s*engineering roles|engineering roles @|"
    r"careers @|hiring:?)\b)",
    re.I,
)


class DiscourseForumsCollector(SourceCollector):
    """Collects top weekly technical discussions from public Discourse JSON APIs."""

    name = "discourse_forums"
    platform = Platform.COMMUNITY

    def __init__(self, fetcher: PublicFetchClient, config: DiscourseForumsConfig) -> None:
        super().__init__(fetcher)
        self._config = config

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = time.monotonic()
        if not self._config.enabled or not self._config.forums:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                started_at_utc=as_of_utc,
                message="Disabled or no forums configured",
            )

        deadline = start_mono + self._config.deadline_seconds
        forums = list(self._config.forums)

        def _fetch_forum(
            fcfg: DiscourseForumItemConfig,
        ) -> tuple[bool, str | None, list[RawRecord]]:
            if time.monotonic() >= deadline:
                return False, f"{fcfg.name}: deadline exceeded", []
            base = fcfg.base_url.rstrip("/")
            period = fcfg.period.strip().lower() or "weekly"
            url = f"{base}/top.json?period={urllib.parse.quote(period)}"
            try:
                resp = self._fetcher.get(
                    url,
                    headers={"Accept": "application/json"},
                    deadline_monotonic=min(deadline, time.monotonic() + 10.0),
                )
            except Exception as exc:
                return False, f"{fcfg.name}: {sanitize_error_text(exc)}", []

            if resp.status_code != 200:
                return False, f"{fcfg.name}: HTTP {resp.status_code}", []

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                return False, f"{fcfg.name}: invalid JSON ({exc})", []

            topics = (
                (payload.get("topic_list") or {}).get("topics")
                if isinstance(payload, dict)
                else None
            )
            if not isinstance(topics, list):
                return False, f"{fcfg.name}: missing topic_list.topics", []

            host = (urllib.parse.urlparse(base).hostname or "").lower().removeprefix("www.")
            self_hosts = frozenset({host}) if host else frozenset()
            out: list[RawRecord] = []
            for topic in topics:
                if not isinstance(topic, dict):
                    continue
                if bool(topic.get("pinned")) or bool(topic.get("pinned_globally")):
                    continue
                if bool(topic.get("archived")) or bool(topic.get("closed")):
                    continue
                tid = str(topic.get("id") or "").strip()
                title = _WS_RE.sub(" ", str(topic.get("title") or "")).strip()
                if not tid or not title or _PINNED_NOISE_RE.search(title):
                    continue
                likes = int(topic.get("like_count") or 0)
                posts = int(topic.get("posts_count") or 0)
                views = int(topic.get("views") or 0)
                if likes < fcfg.min_likes and posts < fcfg.min_posts:
                    continue
                excerpt = _WS_RE.sub(" ", str(topic.get("excerpt") or "")).strip()
                if contains_link_shortener(title) or contains_link_shortener(excerpt[:800]):
                    continue
                slug = str(topic.get("slug") or "t").strip("/")
                topic_url = f"{base}/t/{slug}/{tid}"
                target_url, linked_gh = extract_grounded_target_url(
                    title=title,
                    body_text=excerpt[:2000],
                    self_hosts=self_hosts,
                )
                created_at = parse_iso_utc(topic.get("created_at"))
                bumped_at = parse_iso_utc(topic.get("last_posted_at") or topic.get("bumped_at"))
                tags = [fcfg.name]
                for raw_tag in (topic.get("tags") or [])[:6]:
                    if isinstance(raw_tag, str) and raw_tag.strip():
                        tags.append(raw_tag.strip())
                score_pts = float(max(likes * 2 + posts, likes, posts))
                out.append(
                    RawRecord(
                        source_name=f"{self.name}:{fcfg.name}",
                        platform=self.platform,
                        entity_type=EntityType.DISCUSSION,
                        source_record_id=f"{host}:{tid}",
                        title=title,
                        url=topic_url,
                        target_url=target_url,
                        linked_github_url=linked_gh,
                        description=excerpt[:600],
                        authors=[fcfg.name],
                        tags=tags[:10],
                        published_at_utc=created_at,
                        created_at_utc=created_at,
                        updated_at_utc=bumped_at,
                        fetched_at_utc=as_of_utc,
                        domain_hint=fcfg.domain_hint,
                        metrics={
                            "points": score_pts,
                            "num_comments": float(max(0, posts - 1)),
                            "views": float(views),
                        },
                    )
                )
                if len(out) >= fcfg.max_items:
                    break
            return True, None, out

        workers = max(1, min(self._config.max_workers, len(forums)))
        ordered: list[tuple[int, bool, str | None, list[RawRecord]]] = []
        if workers == 1:
            for idx, fcfg in enumerate(forums):
                ok, err, recs = _fetch_forum(fcfg)
                ordered.append((idx, ok, err, recs))
        else:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                fut_map = {pool.submit(_fetch_forum, fcfg): idx for idx, fcfg in enumerate(forums)}
                for fut in as_completed(fut_map):
                    idx = fut_map[fut]
                    try:
                        ok, err, recs = fut.result()
                    except Exception as exc:
                        ok, err, recs = False, f"{forums[idx].name}: {sanitize_error_text(exc)}", []
                    ordered.append((idx, ok, err, recs))
            ordered.sort(key=lambda x: x[0])

        records: list[RawRecord] = []
        ok_forums = 0
        errors: list[str] = []
        for _, ok, err, recs in ordered:
            if ok:
                ok_forums += 1
                records.extend(recs)
            if err:
                errors.append(err)

        if ok_forums == 0:
            status = SourceStatus.ERROR
        elif errors:
            status = SourceStatus.PARTIAL
        elif not records:
            status = SourceStatus.OK_EMPTY
        else:
            status = SourceStatus.OK

        msg = (
            "; ".join(errors[:3])
            if errors
            else f"{len(records)} topics across {ok_forums} tech forums"
        )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message=msg,
            started_at_utc=as_of_utc,
        )
