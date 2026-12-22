"""Strict Pydantic contracts and URL canonicalization for TechPulse Hub."""

from __future__ import annotations

import re
import urllib.parse
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, field_validator

SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,79}$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ARXIV_ID_RE = re.compile(r"^/(?:abs|pdf)/(\d{4}\.\d{4,5})(?:v\d+)?(?:\.pdf)?$", re.I)

HUB_SCHEMA_VERSION = 1
HUB_AST_VERSION = 1


def canonicalize_url(raw_url: str) -> str:
    """Normalize an external http(s) URL for stable cross-pillar matching."""
    url = str(raw_url or "").strip()
    if not url:
        return ""
    parsed = urllib.parse.urlsplit(url)
    scheme = parsed.scheme.lower()
    if scheme not in {"http", "https"} or not parsed.netloc:
        return ""
    host = parsed.netloc.lower()
    if host.startswith("www."):
        host = host[4:]
    path = parsed.path.rstrip("/")

    if host == "github.com":
        parts = [p for p in path.split("/") if p]
        if len(parts) >= 2:
            owner = parts[0].lower()
            repo = parts[1].lower()
            if repo.endswith(".git"):
                repo = repo[:-4]
            rest = "/" + "/".join(parts[2:]) if len(parts) > 2 else ""
            return f"https://github.com/{owner}/{repo}{rest}"

    if host == "arxiv.org":
        m = ARXIV_ID_RE.match(path)
        if m:
            return f"https://arxiv.org/abs/{m.group(1)}"

    query = f"?{parsed.query}" if parsed.query else ""
    return f"{scheme}://{host}{path}{query}"


def is_safe_http_url(raw_url: str) -> bool:
    url = str(raw_url or "").strip()
    if not url:
        return False
    parsed = urllib.parse.urlsplit(url)
    return parsed.scheme.lower() in {"http", "https"} and bool(parsed.netloc)


class CardFieldSpec(BaseModel):
    key: str
    label: str


class PillarConfig(BaseModel):
    id: str
    label: str
    short_label: str = ""
    dir: str
    description: str = ""
    entry_layout: Literal["file_or_dir", "dir_readme"] = "file_or_dir"
    require_runnable: bool = False
    card_fields: list[CardFieldSpec] = Field(default_factory=list)
    empty_hint: str = ""

    @field_validator("id")
    @classmethod
    def _validate_id(cls, v: str) -> str:
        val = v.strip().lower()
        if not SLUG_RE.match(val) or val == "radar":
            raise ValueError(f"Invalid pillar id '{v}' (must match slug regex and not be 'radar')")
        return val

    def effective_short_label(self) -> str:
        return self.short_label.strip() or self.label


class PillarsRegistry(BaseModel):
    schema_version: int = 1
    pillars: list[PillarConfig] = Field(default_factory=list)


class DomainInfo(BaseModel):
    key: str
    display_name: str
    group: str = "ai_models"
    group_label: str = ""
    icon: str = ""
    description: str = ""
    sector_index: int = 0


class EntryFrontmatter(BaseModel):
    """Minimal open YAML frontmatter contract (only summary, domains, date are required)."""

    model_config = ConfigDict(extra="allow")

    title: str = ""
    summary: str
    domains: list[str]
    date: str
    updated: str = ""
    status: Literal["published", "draft", "archived"] = "published"
    visibility: Literal["public", "local"] = "public"
    authors: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    related_entries: list[str] = Field(default_factory=list)
    related_urls: list[str] = Field(default_factory=list)
    verdict: str = ""
    confidence: str = ""
    maturity: str = ""
    stack: list[str] | str = Field(default_factory=list)
    run_cmd: str = ""
    ci_smoke: bool = False

    @field_validator("summary")
    @classmethod
    def _validate_summary(cls, v: str) -> str:
        cleaned = " ".join(str(v or "").split()).strip()
        if len(cleaned) < 8:
            raise ValueError("summary must be at least 8 characters")
        if len(cleaned) > 320:
            raise ValueError("summary must be <= 320 characters")
        return cleaned

    @field_validator("domains", mode="before")
    @classmethod
    def _coerce_domains(cls, v: Any) -> list[str]:
        if isinstance(v, str):
            return [v.strip()] if v.strip() else []
        if isinstance(v, list):
            return [str(x).strip() for x in v if str(x).strip()]
        return []

    @field_validator("domains")
    @classmethod
    def _validate_domains_non_empty(cls, v: list[str]) -> list[str]:
        if not v:
            raise ValueError(
                "domains must include at least 1 valid domain key from config/domains.yaml"
            )
        if len(v) > 4:
            raise ValueError("domains must have at most 4 domain keys")
        return v

    @field_validator("date", "updated", mode="before")
    @classmethod
    def _coerce_date_str(cls, v: Any) -> str:
        if v is None:
            return ""
        # PyYAML parses unquoted YYYY-MM-DD directly into datetime.date
        return str(v).strip()

    @field_validator("date")
    @classmethod
    def _validate_date(cls, v: str) -> str:
        if not DATE_RE.match(v):
            raise ValueError(f"date must match YYYY-MM-DD (got '{v}')")
        return v

    @field_validator("updated")
    @classmethod
    def _validate_updated(cls, v: str) -> str:
        if v and not DATE_RE.match(v):
            raise ValueError(f"updated must match YYYY-MM-DD (got '{v}')")
        return v

    @field_validator("authors", "tags", "related_entries", "related_urls", mode="before")
    @classmethod
    def _coerce_str_list(cls, v: Any) -> list[str]:
        if v is None:
            return []
        if isinstance(v, str):
            return [s.strip() for s in v.split(",") if s.strip()]
        if isinstance(v, list):
            return [str(x).strip() for x in v if str(x).strip()]
        return []


class TocItem(BaseModel):
    id: str
    level: int
    text: str


class HubIndexEntry(BaseModel):
    id: str  # "<pillar>/<slug>"
    pillar: str
    slug: str
    title: str
    summary: str
    date: str
    updated: str = ""
    status: Literal["published", "archived"] = "published"
    domains: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    authors: list[str] = Field(default_factory=list)
    headings: list[str] = Field(default_factory=list)
    card_meta: dict[str, str] = Field(default_factory=dict)
    run_cmd: str = ""
    has_runnable_manifest: bool = False
    related_entries: list[str] = Field(default_factory=list)
    related_urls: list[str] = Field(default_factory=list)
    canonical_related_urls: list[str] = Field(default_factory=list)
    reading_minutes: int = 1
    doc_path: str
    content_hash: str
    source_path: str
    is_local: bool = False


class HubIndex(BaseModel):
    schema_version: int = HUB_SCHEMA_VERSION
    ast_version: int = HUB_AST_VERSION
    pillars: list[PillarConfig] = Field(default_factory=list)
    domains: list[DomainInfo] = Field(default_factory=list)
    entries: list[HubIndexEntry] = Field(default_factory=list)


class HubDocument(BaseModel):
    schema_version: int = HUB_SCHEMA_VERSION
    ast_version: int = HUB_AST_VERSION
    id: str
    pillar: str
    slug: str
    title: str
    summary: str
    date: str
    updated: str = ""
    status: Literal["published", "archived"] = "published"
    domains: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    authors: list[str] = Field(default_factory=list)
    card_meta: dict[str, str] = Field(default_factory=dict)
    run_cmd: str = ""
    related_entries: list[str] = Field(default_factory=list)
    related_urls: list[str] = Field(default_factory=list)
    reading_minutes: int = 1
    source_path: str
    content_hash: str
    is_local: bool = False
    toc: list[TocItem] = Field(default_factory=list)
    blocks: list[dict[str, Any]] = Field(default_factory=list)


class ValidationIssue(BaseModel):
    severity: Literal["error", "warning"] = "error"
    code: str
    path: str
    message: str


class BuildReport(BaseModel):
    ok: bool
    strict: bool
    include_local: bool
    pillar_counts: dict[str, int] = Field(default_factory=dict)
    total_published: int = 0
    draft_skipped: int = 0
    local_count: int = 0
    errors: list[ValidationIssue] = Field(default_factory=list)
    warnings: list[ValidationIssue] = Field(default_factory=list)
    entries: list[HubIndexEntry] = Field(default_factory=list)
