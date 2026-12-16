"""Community & open-source hotlist collectors (Lobsters JSON, V2EX, DailyHotApi/newsnow)."""

from __future__ import annotations

import json
import re
import time
from datetime import UTC, datetime

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import ExternalHotlistConfig, LobstersConfig, V2exHotConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    error_result_from_exc,
    parse_iso_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus
from tech_radar.process.grounding import contains_link_shortener, extract_grounded_target_url

_NUM_RE = re.compile(r"([0-9]+(?:\.[0-9]+)?)")


def _parse_hot_metric(raw: object) -> float | None:
    if isinstance(raw, (int, float)):
        return float(raw)
    if not isinstance(raw, str):
        return None
    s = raw.strip().lower()
    m = _NUM_RE.search(s)
    if not m:
        return None
    val = float(m.group(1))
    if "万" in s or "w" in s:
        val *= 10000.0
    elif "k" in s:
        val *= 1000.0
    return val


class LobstersCollector(SourceCollector):
    """Collects Lobsters hottest stories JSON with real score & comment metrics."""

    name = "lobsters"
    platform = Platform.LOBSTERS

    def __init__(self, fetcher: PublicFetchClient, config: LobstersConfig) -> None:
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
        try:
            resp = self._fetcher.get(self._config.url, deadline_monotonic=deadline)
        except Exception as exc:
            return error_result_from_exc(
                source_name=self.name,
                platform=self.platform,
                started_at_utc=as_of_utc,
                start_mono=start_mono,
                exc=exc,
            )

        if resp.status_code != 200:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=classify_http_error(resp.status_code, resp.text),
                duration_ms=elapsed_ms(start_mono),
                message=f"HTTP {resp.status_code}",
                started_at_utc=as_of_utc,
            )

        try:
            payload = json.loads(resp.text)
        except Exception as exc:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.SCHEMA_CHANGED,
                duration_ms=elapsed_ms(start_mono),
                message=f"Invalid JSON: {exc}",
                started_at_utc=as_of_utc,
            )

        if not isinstance(payload, list):
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.SCHEMA_CHANGED,
                duration_ms=elapsed_ms(start_mono),
                message="Expected JSON list from Lobsters hottest",
                started_at_utc=as_of_utc,
            )

        records: list[RawRecord] = []
        for item in payload:
            if not isinstance(item, dict):
                continue
            sid = str(item.get("short_id") or "").strip()
            title = str(item.get("title") or "").strip()
            score = int(item.get("score") or 0)
            if not sid or not title or score < self._config.min_score:
                continue
            discussion_url = str(
                item.get("short_id_url") or item.get("comments_url") or f"https://lobste.rs/s/{sid}"
            ).strip()
            raw_target = str(item.get("url") or "").strip()
            target_url = (
                raw_target
                if raw_target.startswith(("http://", "https://")) and raw_target != discussion_url
                else None
            )
            pub_at = parse_iso_utc(item.get("created_at"))
            author = str(item.get("submitter_user") or "").strip()
            tags = [str(t) for t in (item.get("tags") or []) if isinstance(t, str)]
            desc = str(item.get("description_plain") or item.get("description") or "").strip()
            if not desc and tags:
                desc = "Tags: " + ", ".join(tags)

            records.append(
                RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.DISCUSSION,
                    source_record_id=sid,
                    title=title,
                    url=discussion_url,
                    target_url=target_url,
                    description=desc[:600],
                    authors=[author] if author else [],
                    tags=tags[:10],
                    published_at_utc=pub_at,
                    created_at_utc=pub_at,
                    fetched_at_utc=as_of_utc,
                    metrics={
                        "points": float(score),
                        "num_comments": float(item.get("comment_count") or 0),
                    },
                )
            )
            if len(records) >= self._config.max_items:
                break

        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=SourceStatus.OK if records else SourceStatus.OK_EMPTY,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message=f"{len(records)} Lobsters stories",
            started_at_utc=as_of_utc,
        )


class V2exHotCollector(SourceCollector):
    """Optional Chinese developer community collector via V2EX hot topics JSON."""

    name = "v2ex_hot"
    platform = Platform.V2EX

    def __init__(self, fetcher: PublicFetchClient, config: V2exHotConfig) -> None:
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
                message="Disabled in config (enable v2ex_hot.enabled=true for V2EX tech threads)",
            )

        deadline = start_mono + self._config.deadline_seconds
        endpoints: list[tuple[str, str]] = [("hot", self._config.url)]
        for node_slug in self._config.extra_nodes:
            clean_node = node_slug.strip().lower()
            if clean_node:
                endpoints.append(
                    (clean_node, self._config.node_url_template.format(node=clean_node))
                )

        allowed = {n.strip().lower() for n in self._config.allowed_nodes if n.strip()}
        by_tid: dict[str, RawRecord] = {}
        ok_eps = 0
        first_err_status: SourceStatus | None = None
        errors: list[str] = []

        for label, ep_url in endpoints:
            if time.monotonic() >= deadline:
                errors.append(f"{label}: deadline exceeded")
                break
            try:
                resp = self._fetcher.get(
                    ep_url, deadline_monotonic=min(deadline, time.monotonic() + 7.0)
                )
            except Exception as exc:
                errors.append(f"{label}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if first_err_status is None:
                    first_err_status = st
                errors.append(f"{label}: HTTP {resp.status_code}")
                continue

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                if first_err_status is None:
                    first_err_status = SourceStatus.SCHEMA_CHANGED
                errors.append(f"{label}: invalid JSON ({exc})")
                continue

            if not isinstance(payload, list):
                if first_err_status is None:
                    first_err_status = SourceStatus.SCHEMA_CHANGED
                errors.append(f"{label}: expected JSON list")
                continue

            ok_eps += 1
            for item in payload:
                if not isinstance(item, dict) or int(item.get("deleted") or 0) != 0:
                    continue
                tid = str(item.get("id") or "").strip()
                title = str(item.get("title") or "").strip()
                url = str(item.get("url") or f"https://www.v2ex.com/t/{tid}").strip()
                replies = int(item.get("replies") or 0)
                node = item.get("node") if isinstance(item.get("node"), dict) else {}
                raw_node = node.get("name") or ("" if label == "hot" else label)
                node_name = str(raw_node).strip().lower()
                if not tid or not title or replies < self._config.min_replies:
                    continue
                if label == "hot" and allowed and node_name not in allowed:
                    continue

                content = str(item.get("content") or "").strip()
                if contains_link_shortener(title) or contains_link_shortener(content[:1000]):
                    continue
                target_url, linked_gh = extract_grounded_target_url(
                    title=title,
                    body_text=content[:3000],
                    self_hosts=frozenset({"v2ex.com"}),
                )

                created_epoch = item.get("created")
                pub_at: datetime | None = None
                if (
                    isinstance(created_epoch, (int, float))
                    and 946684800 < created_epoch < 4102444800
                ):
                    pub_at = datetime.fromtimestamp(float(created_epoch), tz=UTC)
                member = item.get("member") if isinstance(item.get("member"), dict) else {}
                author = str(member.get("username") or "").strip()

                rec = RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.DISCUSSION,
                    source_record_id=tid,
                    title=title,
                    url=url,
                    target_url=target_url,
                    linked_github_url=linked_gh,
                    description=content[:600],
                    authors=[author] if author else [],
                    tags=[node_name] if node_name else [],
                    published_at_utc=pub_at,
                    created_at_utc=pub_at,
                    fetched_at_utc=as_of_utc,
                    metrics={"points": float(replies), "num_comments": float(replies)},
                )
                prev = by_tid.get(tid)
                if prev is None or replies > prev.metrics.get("points", 0.0):
                    by_tid[tid] = rec

        if ok_eps == 0:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=first_err_status or SourceStatus.ERROR,
                duration_ms=elapsed_ms(start_mono),
                message="; ".join(errors[:3]) or "V2EX fetch failed",
                started_at_utc=as_of_utc,
            )

        records = sorted(
            by_tid.values(),
            key=lambda r: (-r.metrics.get("points", 0.0), r.source_record_id),
        )[: self._config.max_items]
        status = (
            SourceStatus.PARTIAL
            if errors and ok_eps < len(endpoints)
            else (SourceStatus.OK if records else SourceStatus.OK_EMPTY)
        )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message=f"{len(records)} V2EX tech topics"
            if not errors
            else f"{len(records)} V2EX topics ({errors[0]})",
            started_at_utc=as_of_utc,
        )


class ExternalHotlistCollector(SourceCollector):
    """Optional collector for DailyHotApi and newsnow JSON hotlist endpoints."""

    name = "external_hotlist"
    platform = Platform.COMMUNITY

    def __init__(self, fetcher: PublicFetchClient, config: ExternalHotlistConfig) -> None:
        super().__init__(fetcher)
        self._config = config

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = time.monotonic()
        if not self._config.enabled or not self._config.endpoints:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                started_at_utc=as_of_utc,
                message="Disabled: configure external_hotlist.endpoints (DailyHotApi or newsnow)",
            )

        deadline = start_mono + self._config.deadline_seconds
        records: list[RawRecord] = []
        ok_count = 0
        errors: list[str] = []

        for ep in self._config.endpoints:
            if time.monotonic() >= deadline:
                errors.append(f"{ep.name}: deadline exceeded")
                break
            try:
                resp = self._fetcher.get(ep.url, deadline_monotonic=deadline)
            except Exception as exc:
                errors.append(f"{ep.name}: {sanitize_error_text(exc)}")
                continue
            if resp.status_code != 200:
                errors.append(f"{ep.name}: HTTP {resp.status_code}")
                continue
            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                errors.append(f"{ep.name}: invalid JSON ({exc})")
                continue

            raw_items: list[dict] = []
            if isinstance(payload, dict):
                if isinstance(payload.get("data"), list):
                    raw_items = [x for x in payload["data"] if isinstance(x, dict)]
                elif isinstance(payload.get("items"), list):
                    raw_items = [x for x in payload["items"] if isinstance(x, dict)]
            elif isinstance(payload, list):
                raw_items = [x for x in payload if isinstance(x, dict)]

            if not raw_items:
                errors.append(f"{ep.name}: empty or unrecognized hotlist schema")
                continue

            ok_count += 1
            for idx, item in enumerate(raw_items[: ep.max_items]):
                title = str(item.get("title") or "").strip()
                url = str(item.get("url") or item.get("mobileUrl") or "").strip()
                if not title or not url.startswith(("http://", "https://")):
                    continue
                if contains_link_shortener(title) or contains_link_shortener(url):
                    continue
                extra = item.get("extra") if isinstance(item.get("extra"), dict) else {}
                raw_desc = item.get("desc") or extra.get("hover") or extra.get("info") or ""
                desc = str(raw_desc).strip()
                target_url, linked_gh = extract_grounded_target_url(
                    title=title,
                    body_text=desc,
                    direct_url=url,
                )
                hot_val = _parse_hot_metric(item.get("hot") or extra.get("info"))
                metrics: dict[str, float] = {}
                if hot_val is not None:
                    metrics["points"] = hot_val
                pub_at = parse_iso_utc(item.get("timestamp") or item.get("pubDate"))
                sid = str(item.get("id") or f"{ep.name}:{idx}")

                records.append(
                    RawRecord(
                        source_name=f"{self.name}:{ep.name}",
                        platform=self.platform,
                        entity_type=EntityType.ARTICLE,
                        source_record_id=sid,
                        title=title,
                        url=url,
                        target_url=target_url,
                        linked_github_url=linked_gh,
                        description=desc[:600],
                        tags=[ep.name],
                        published_at_utc=pub_at,
                        fetched_at_utc=as_of_utc,
                        metrics=metrics,
                    )
                )

        if ok_count == 0 and errors:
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
            message="; ".join(errors[:3]) if errors else f"{len(records)} hotlist items",
            started_at_utc=as_of_utc,
        )
