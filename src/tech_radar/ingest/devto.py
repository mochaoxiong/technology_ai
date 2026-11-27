"""Keyless, GitHub-Actions-safe DEV Community (dev.to / Forem API) collector."""

from __future__ import annotations

import json
import time
import urllib.parse
from datetime import datetime

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import DevToConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    parse_iso_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus
from tech_radar.process.grounding import contains_link_shortener, extract_grounded_target_url

_ARTIFACT_HOSTS = frozenset(
    {
        "github.com",
        "www.github.com",
        "arxiv.org",
        "www.arxiv.org",
        "export.arxiv.org",
        "huggingface.co",
        "www.huggingface.co",
    }
)

_TAG_DOMAIN_HINTS: dict[str, str] = {
    "llm": "llm_foundation",
    "machinelearning": "ml_dl_core",
    "computervision": "multimodal_vision",
    "rag": "data_knowledge",
    "devops": "systems_devtools",
    "kubernetes": "systems_devtools",
    "security": "security_safety",
}


def _parse_tag_list(raw_tags: object) -> list[str]:
    if isinstance(raw_tags, list):
        return [str(t).strip().lower() for t in raw_tags if str(t).strip()]
    if isinstance(raw_tags, str):
        return [t.strip().lower() for t in raw_tags.split(",") if t.strip()]
    return []


def _host_of(url: str) -> str:
    try:
        return (urllib.parse.urlparse(url.strip()).hostname or "").lower().rstrip(".")
    except Exception:
        return ""


class DevToCollector(SourceCollector):
    """Collects top technical engineering posts from dev.to public Forem REST API."""

    name = "devto"
    platform = Platform.DEVTO

    def __init__(self, fetcher: PublicFetchClient, config: DevToConfig) -> None:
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

        tags = [t.strip().lower() for t in self._config.tags if t.strip()]
        if not tags:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                duration_ms=elapsed_ms(start_mono),
                started_at_utc=as_of_utc,
                message="Disabled: devto.tags is empty",
            )

        excluded = {t.strip().lower() for t in self._config.excluded_tags if t.strip()}
        deadline = start_mono + self._config.deadline_seconds
        by_id: dict[str, RawRecord] = {}
        ok_calls = 0
        schema_errors = 0
        errors: list[str] = []

        for tag in tags:
            if time.monotonic() >= deadline:
                errors.append(f"tag={tag}: deadline exceeded")
                break
            params = urllib.parse.urlencode(
                {
                    "tag": tag,
                    "top": str(self._config.top_days),
                    "per_page": str(self._config.per_tag),
                }
            )
            url = f"{self._config.base_url.rstrip('/')}?{params}"
            try:
                resp = self._fetcher.get(url, deadline_monotonic=deadline)
            except Exception as exc:
                errors.append(f"{tag}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if st == SourceStatus.RATE_LIMITED and ok_calls == 0:
                    return SourceResult(
                        source_name=self.name,
                        platform=self.platform,
                        status=SourceStatus.RATE_LIMITED,
                        duration_ms=elapsed_ms(start_mono),
                        message=f"dev.to HTTP {resp.status_code}",
                        started_at_utc=as_of_utc,
                    )
                errors.append(f"{tag}: HTTP {resp.status_code}")
                continue

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                schema_errors += 1
                errors.append(f"{tag}: invalid JSON ({exc})")
                continue

            if not isinstance(payload, list):
                schema_errors += 1
                errors.append(f"{tag}: expected JSON list")
                continue

            ok_calls += 1
            for item in payload:
                if not isinstance(item, dict):
                    continue
                aid = str(item.get("id") or "").strip()
                title = str(item.get("title") or "").strip()
                devto_url = str(item.get("url") or "").strip()
                if not aid or not title or not devto_url.startswith(("http://", "https://")):
                    continue

                pos_react = int(item.get("positive_reactions_count") or 0)
                pub_react = int(item.get("public_reactions_count") or 0)
                reactions = max(pos_react, pub_react)
                comments = int(item.get("comments_count") or 0)
                if reactions < self._config.min_reactions:
                    continue

                item_tags = _parse_tag_list(item.get("tag_list") or item.get("tags"))
                if excluded and (set(item_tags) & excluded):
                    continue

                desc = str(item.get("description") or "").strip()
                canon_raw = str(item.get("canonical_url") or "").strip()
                if (
                    contains_link_shortener(title)
                    or contains_link_shortener(desc)
                    or contains_link_shortener(canon_raw)
                ):
                    continue

                canon_host = _host_of(canon_raw)
                # Keep article URL distinct from code/paper entities; crossposted blogs merge
                if (
                    canon_raw.startswith(("http://", "https://"))
                    and canon_host
                    and canon_host not in _ARTIFACT_HOSTS
                ):
                    article_url = canon_raw
                else:
                    article_url = devto_url

                direct_art = canon_raw if canon_host in _ARTIFACT_HOSTS else None
                target_url, linked_gh = extract_grounded_target_url(
                    title=title,
                    body_text=f"{canon_raw} {desc}".strip(),
                    direct_url=direct_art,
                    self_hosts=frozenset({"dev.to"}),
                )

                user = item.get("user") if isinstance(item.get("user"), dict) else {}
                author = str(user.get("username") or user.get("name") or "").strip()
                pub_at = parse_iso_utc(
                    item.get("published_at") or item.get("published_timestamp")
                )
                upd_at = parse_iso_utc(item.get("edited_at"))
                domain_hint = _TAG_DOMAIN_HINTS.get(tag)

                rec = RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.ARTICLE,
                    source_record_id=aid,
                    title=title,
                    url=article_url,
                    target_url=target_url,
                    linked_github_url=linked_gh,
                    description=desc[:600],
                    authors=[author] if author else [],
                    tags=item_tags[:10],
                    published_at_utc=pub_at,
                    created_at_utc=pub_at,
                    updated_at_utc=upd_at,
                    fetched_at_utc=as_of_utc,
                    domain_hint=domain_hint,
                    metrics={
                        "reactions": float(reactions),
                        "num_comments": float(comments),
                    },
                )
                prev = by_id.get(aid)
                if prev is None or reactions > prev.metrics.get("reactions", 0.0):
                    by_id[aid] = rec

        if ok_calls == 0:
            status = SourceStatus.SCHEMA_CHANGED if schema_errors > 0 else SourceStatus.ERROR
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=status,
                duration_ms=elapsed_ms(start_mono),
                message="; ".join(errors[:3]) or "No dev.to tag requests succeeded",
                started_at_utc=as_of_utc,
            )

        sorted_records = sorted(
            by_id.values(),
            key=lambda r: (
                -r.metrics.get("reactions", 0.0),
                -r.metrics.get("num_comments", 0.0),
                r.source_record_id,
            ),
        )[: self._config.max_items]

        status = (
            SourceStatus.PARTIAL
            if errors
            else (SourceStatus.OK if sorted_records else SourceStatus.OK_EMPTY)
        )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=sorted_records,
            duration_ms=elapsed_ms(start_mono),
            message="; ".join(errors[:3])
            if errors
            else f"{len(sorted_records)} dev.to articles",
            started_at_utc=as_of_utc,
        )
