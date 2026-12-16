"""Hugging Face Daily Papers & Trending Models collectors."""

from __future__ import annotations

import json
import re
import time
from datetime import datetime

from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.config import SimpleEndpointConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    error_result_from_exc,
    parse_iso_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus

_ARXIV_VER_RE = re.compile(r"^([0-9]+\.[0-9]+|[a-z\-]+/[0-9]+)(?:v(\d+))?$", re.I)
_HF_NSFW_TAGS = frozenset({"not-for-all-audiences", "nsfw"})
_HF_NSFW_TEXT_RE = re.compile(
    r"(?:doggystyle|cum4|cumshot|blowjob|porn|hentai|erotic|onlyfans|"
    r"\b(?:nsfw|nude|boobs|milf|slut|xxx|fap|fuck)\b)",
    re.IGNORECASE,
)


def split_arxiv_id(raw_id: str | None) -> tuple[str | None, int | None]:
    if not raw_id:
        return None, None
    cleaned = raw_id.strip()
    m = _ARXIV_VER_RE.match(cleaned)
    if not m:
        return cleaned, None
    base = m.group(1)
    ver = int(m.group(2)) if m.group(2) else None
    return base, ver


class HuggingFacePapersCollector(SourceCollector):
    name = "huggingface_papers"
    platform = Platform.HUGGINGFACE

    def __init__(self, fetcher: PublicFetchClient, config: SimpleEndpointConfig) -> None:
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
                message="Expected JSON list from daily_papers",
                started_at_utc=as_of_utc,
            )

        records: list[RawRecord] = []
        for item in payload:
            if not isinstance(item, dict):
                continue
            paper = item.get("paper")
            if not isinstance(paper, dict) or not paper.get("id"):
                continue
            base_id, ver = split_arxiv_id(str(paper["id"]))
            if not base_id:
                continue
            title = str(paper.get("title") or item.get("title") or base_id).strip()
            summary = str(
                paper.get("ai_summary") or paper.get("summary") or item.get("summary") or ""
            ).strip()
            pub_at = parse_iso_utc(paper.get("publishedAt") or item.get("publishedAt"))
            authors = []
            for a in paper.get("authors") or []:
                if isinstance(a, dict) and a.get("name"):
                    authors.append(str(a["name"]))
                elif isinstance(a, str):
                    authors.append(a)
            keywords = [str(k) for k in (paper.get("ai_keywords") or []) if isinstance(k, str)]
            github_repo = paper.get("githubRepo")
            linked_gh = (
                str(github_repo).strip()
                if isinstance(github_repo, str) and github_repo.strip()
                else None
            )

            records.append(
                RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=EntityType.PAPER,
                    source_record_id=base_id,
                    title=title,
                    url=f"https://huggingface.co/papers/{base_id}",
                    description=summary,
                    authors=authors[:12],
                    tags=keywords[:15],
                    published_at_utc=pub_at,
                    fetched_at_utc=as_of_utc,
                    arxiv_id=base_id,
                    arxiv_version=ver,
                    linked_github_url=linked_gh,
                    is_frontier_source=True,
                    metrics={"upvotes": float(paper.get("upvotes") or 0)},
                )
            )

        status = SourceStatus.OK if records else SourceStatus.OK_EMPTY
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message=f"{len(records)} daily papers",
            started_at_utc=as_of_utc,
        )


class _BaseHuggingFaceArtifactCollector(SourceCollector):
    """Shared collector for Hugging Face Trending Models and Spaces."""

    platform = Platform.HUGGINGFACE
    entity_type: EntityType
    url_prefix: str
    item_label: str

    def __init__(self, fetcher: PublicFetchClient, config: SimpleEndpointConfig) -> None:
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
                message=f"Expected JSON list from {self.item_label}",
                started_at_utc=as_of_utc,
            )

        records: list[RawRecord] = []
        for item in payload:
            if not isinstance(item, dict):
                continue
            artifact_id = str(item.get("id") or item.get("modelId") or "").strip()
            if not artifact_id or "/" not in artifact_id:
                continue
            created_at = parse_iso_utc(item.get("createdAt"))
            raw_tags = [str(t) for t in (item.get("tags") or []) if isinstance(t, str)]
            low_raw_tags = {t.strip().lower() for t in raw_tags}
            if (low_raw_tags & _HF_NSFW_TAGS) or _HF_NSFW_TEXT_RE.search(artifact_id):
                continue
            if self.entity_type == EntityType.SPACE:
                # Gradio 5 auto-injects 'mcp-server' on every Space regardless of topic
                raw_tags = [t for t in raw_tags if t.strip().lower() != "mcp-server"]
            # Prioritize lineage / paper tags so base_model:* and arxiv:* are never truncated
            priority_tags = [
                t for t in raw_tags if t.startswith(("base_model:", "arxiv:"))
            ]
            other_tags = [
                t for t in raw_tags if not t.startswith(("base_model:", "arxiv:"))
            ]
            tags = other_tags + priority_tags
            pipeline_tag = item.get("pipeline_tag")
            if isinstance(pipeline_tag, str) and pipeline_tag and pipeline_tag not in tags:
                tags.insert(0, pipeline_tag)
            sdk = item.get("sdk")
            if isinstance(sdk, str) and sdk and sdk not in tags:
                tags.append(sdk)
            lib = item.get("library_name")
            if isinstance(lib, str) and lib and lib not in tags:
                tags.insert(1 if pipeline_tag else 0, lib)
            base_tags = [t for t in tags if not t.startswith(("base_model:", "arxiv:"))][:18]
            kept_tags = base_tags + priority_tags[:8]
            desc_parts = []
            if pipeline_tag:
                desc_parts.append(f"Task: {pipeline_tag}")
            if sdk:
                desc_parts.append(f"SDK: {sdk}")
            if lib:
                desc_parts.append(f"Library: {lib}")
            if kept_tags:
                desc_parts.append("Tags: " + ", ".join(kept_tags[:10]))

            metrics: dict[str, float] = {}
            if item.get("likes") is not None:
                metrics["likes"] = float(item["likes"])
            if item.get("downloads") is not None:
                metrics["downloads"] = float(item["downloads"])
            if item.get("trendingScore") is not None:
                metrics["hf_trending_score"] = float(item["trendingScore"])

            records.append(
                RawRecord(
                    source_name=self.name,
                    platform=self.platform,
                    entity_type=self.entity_type,
                    source_record_id=artifact_id.lower(),
                    title=artifact_id,
                    url=f"{self.url_prefix}/{artifact_id}",
                    description=" | ".join(desc_parts),
                    tags=kept_tags,
                    created_at_utc=created_at,
                    published_at_utc=created_at,
                    fetched_at_utc=as_of_utc,
                    hf_model_id=artifact_id.lower(),
                    is_private=bool(item.get("private", False)),
                    is_frontier_source=True,
                    metrics=metrics,
                )
            )

        status = SourceStatus.OK if records else SourceStatus.OK_EMPTY
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message=f"{len(records)} {self.item_label}",
            started_at_utc=as_of_utc,
        )


class HuggingFaceModelsCollector(_BaseHuggingFaceArtifactCollector):
    name = "huggingface_models"
    entity_type = EntityType.MODEL
    url_prefix = "https://huggingface.co"
    item_label = "models"


class HuggingFaceSpacesCollector(_BaseHuggingFaceArtifactCollector):
    name = "huggingface_spaces"
    entity_type = EntityType.SPACE
    url_prefix = "https://huggingface.co/spaces"
    item_label = "spaces"
