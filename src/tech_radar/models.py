"""Core data contracts and strict public allowlist models for TechPulse Radar."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Platform(StrEnum):
    GITHUB = "github"
    HUGGINGFACE = "huggingface"
    HACKERNEWS = "hackernews"
    LOBSTERS = "lobsters"
    DEVTO = "devto"
    REDDIT = "reddit"
    V2EX = "v2ex"
    COMMUNITY = "community"
    ARXIV = "arxiv"
    RSS = "rss"
    X = "x"


class EntityType(StrEnum):
    REPO = "repo"
    PAPER = "paper"
    MODEL = "model"
    SPACE = "space"
    ARTICLE = "article"
    POST = "post"
    DISCUSSION = "discussion"


class SourceStatus(StrEnum):
    OK = "ok"
    OK_EMPTY = "ok_empty"
    PARTIAL = "partial"
    SCHEMA_CHANGED = "schema_changed"
    RATE_LIMITED = "rate_limited"
    ERROR = "error"
    DISABLED = "disabled"


class PublishStatus(StrEnum):
    OK = "ok"
    DEGRADED = "degraded"
    REJECTED = "rejected"


class VelocityStatus(StrEnum):
    MEASURED_POSITIVE = "measured_positive"
    FLAT = "flat"
    DECLINING = "declining"
    SOURCE_PERIOD_POSITIVE = "source_period_positive"
    UNKNOWN = "unknown"


class VelocityBasis(StrEnum):
    MEASURED_DELTA = "measured_delta"
    STARS_24H = "stars_24h"
    STARS_7D = "stars_7d"
    NONE = "none"


class SignalTier(StrEnum):
    DEEP_EVAL = "deep_eval"
    TRACK = "track"
    WATCH = "watch"
    HORIZON = "horizon"


class RawRecord(BaseModel):
    """Single item produced by an ingest collector prior to normalization."""

    source_name: str
    platform: Platform
    entity_type: EntityType
    source_record_id: str
    title: str
    url: str
    description: str = ""
    authors: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    language: str | None = None
    license_name: str | None = None
    published_at_utc: datetime | None = None
    created_at_utc: datetime | None = None
    updated_at_utc: datetime | None = None
    fetched_at_utc: datetime
    github_id: int | None = None
    github_slug: str | None = None
    arxiv_id: str | None = None
    arxiv_version: int | None = None
    hf_model_id: str | None = None
    x_tweet_id: str | None = None
    hn_story_id: str | None = None
    linked_github_url: str | None = None
    target_url: str | None = None
    is_private: bool = False
    export_restricted: bool = False
    is_frontier_source: bool = False
    domain_hint: str | None = None
    metrics: dict[str, float] = Field(default_factory=dict)


class SourceResult(BaseModel):
    """Result envelope returned by every SourceCollector."""

    source_name: str
    platform: Platform
    status: SourceStatus
    records: list[RawRecord] = Field(default_factory=list)
    duration_ms: int = 0
    message: str = ""
    started_at_utc: datetime


class MetricObservation(BaseModel):
    """Single bucketed metric observation persisted in SQLite & Checkpoint."""

    model_config = ConfigDict(extra="forbid")

    entity_id: str
    metric_name: str
    metric_unit: str
    bucket_date_utc: str
    observed_at_utc: datetime
    value: float


class EntityAlias(BaseModel):
    """Alias binding e.g. repo:slug:owner/name -> repo:ghid:12345."""

    model_config = ConfigDict(extra="forbid")

    alias_key: str
    canonical_id: str
    active: bool = True
    bound_at_utc: datetime
    created_at_utc: datetime | None = None


class SlugUpgrade(BaseModel):
    """Records in-run migration from slug-only repo entity ID to stable ghid entity ID."""

    model_config = ConfigDict(extra="forbid")

    old_entity_id: str
    new_entity_id: str
    slug_alias_key: str


class EntityRelation(BaseModel):
    """Directed relation between typed entities (e.g. paper -> references_repo -> repo)."""

    model_config = ConfigDict(extra="forbid")

    source_entity_id: str
    relation: str
    target_entity_id: str


class CommunityEvidence(BaseModel):
    """External discussion signal attached to a target entity without erasing discussion ID."""

    model_config = ConfigDict(extra="forbid")

    platform: Platform
    discussion_id: str
    title: str
    discussion_url: str
    points: int = 0
    comments: int = 0
    created_at_utc: datetime | None = None


class VelocityAssessment(BaseModel):
    """Auditable growth calculation output."""

    model_config = ConfigDict(extra="forbid")

    status: VelocityStatus = VelocityStatus.UNKNOWN
    basis: VelocityBasis = VelocityBasis.NONE
    metric_name: str | None = None
    net_rate_per_day: float | None = None
    raw_delta: float | None = None
    dt_hours: float | None = None
    velocity_score: float | None = None
    display_label: str = "增速待积累 (unknown)"


class LlmPresentation(BaseModel):
    """Read-only LLM presentation layer; never overrides factual fields or rankings."""

    model_config = ConfigDict(extra="forbid")

    zh_title: str
    zh_summary: str
    zh_overview: str = ""
    zh_features: list[str] = Field(default_factory=list)
    manufacturing_takeaway: str = ""
    provider: str = ""
    model: str = ""


class BriefMustRead(BaseModel):
    """Actionable single-card highlight in Today's Digest (clickable into Detail Drawer)."""

    model_config = ConfigDict(extra="forbid")

    entity_id: str
    tag: str
    title: str
    summary: str
    reason: str = ""


class BriefThemePulse(BaseModel):
    """Per-domain daily momentum pulse displayed in Today's Digest."""

    model_config = ConfigDict(extra="forbid")

    domain_key: str
    display_name: str
    count: int
    rising_count: int = 0
    summary: str = ""


class ExecutiveBrief(BaseModel):
    """Top-level daily briefing generated deterministically or via LLM."""

    model_config = ConfigDict(extra="forbid")

    headline: str
    highlights: list[str] = Field(default_factory=list)
    manufacturing_focus: str = ""
    must_read: list[BriefMustRead] = Field(default_factory=list)
    theme_pulse: list[BriefThemePulse] = Field(default_factory=list)
    generated_by: str = "deterministic"


class CanonicalEntity(BaseModel):
    """Internal unified entity produced by identity resolution & enrichment."""

    entity_id: str
    entity_type: EntityType
    canonical_url: str
    target_url: str | None = None
    title: str
    description: str = ""
    authors: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    language: str | None = None
    license_name: str | None = None
    created_at_utc: datetime | None = None
    published_at_utc: datetime | None = None
    event_at_utc: datetime | None = None
    activity_at_utc: datetime
    last_seen_utc: datetime
    platforms: list[Platform] = Field(default_factory=list)
    resonance_count: int = 1
    source_names: list[str] = Field(default_factory=list)
    is_frontier_source: bool = False
    domain_hints: list[str] = Field(default_factory=list)
    latest_arxiv_version: int | None = None
    metrics: dict[str, float] = Field(default_factory=dict)
    relations: list[EntityRelation] = Field(default_factory=list)
    community_evidence: list[CommunityEvidence] = Field(default_factory=list)
    near_duplicate_ids: list[str] = Field(default_factory=list)
    slug_alias: str | None = None
    base_model: str | None = None
    base_model_relation: str | None = None
    variant_count: int = 0
    metric_history: list[float] = Field(default_factory=list)

    # Filled by classifier / velocity / boards
    is_excluded: bool = False
    domain_scores: dict[str, int] = Field(default_factory=dict)
    primary_domain: str = "general_tech"
    matched_domains: list[str] = Field(default_factory=list)
    domain_relevance: int = 0
    manufacturing_score: int = 0
    hotness_score: float = 0.0
    frontier_score: float = 0.0
    frontier_reasons: list[str] = Field(default_factory=list)
    hot_topic: str = ""
    velocity: VelocityAssessment = Field(default_factory=VelocityAssessment)
    signal_tier: SignalTier = SignalTier.WATCH
    core_excerpt: str = ""
    zh_excerpt: str = ""
    overview: str = ""
    features: list[str] = Field(default_factory=list)
    zh_title: str = ""
    zh_overview: str = ""
    zh_features: list[str] = Field(default_factory=list)
    engineering_takeaway: str = ""
    llm: LlmPresentation | None = None


class LlmTelemetry(BaseModel):
    """Explicit observability record for Stage 2.5 deep content & LLM/translation enrichment."""

    model_config = ConfigDict(extra="forbid")

    status: Literal["disabled", "ok", "partial", "error"] = "disabled"
    provider: str = ""
    model: str = ""
    protocol: str = ""
    enriched_count: int = 0
    cached_count: int = 0
    failed_count: int = 0
    deep_context_fetched: int = 0
    translated_count: int = 0
    message: str = ""


class PublishedEntity(BaseModel):
    """Strict allowlist projection safe for public JSON export & static site rendering."""

    model_config = ConfigDict(extra="forbid")

    entity_id: str
    entity_type: EntityType
    title: str
    url: str | None
    target_url: str | None = None
    slug_alias: str | None = None
    base_model: str | None = None
    base_model_relation: str | None = None
    variant_count: int = 0
    metric_history: list[float] = Field(default_factory=list)
    description: str
    authors: list[str]
    tags: list[str]
    language: str | None
    license_name: str | None
    published_at_utc: datetime | None
    created_at_utc: datetime | None
    event_at_utc: datetime | None
    activity_at_utc: datetime
    last_seen_utc: datetime
    platforms: list[Platform]
    resonance_count: int
    primary_domain: str
    matched_domains: list[str]
    domain_scores: dict[str, int]
    domain_relevance: int
    manufacturing_score: int
    hotness_score: float
    frontier_score: float
    frontier_reasons: list[str]
    hot_topic: str = ""
    velocity: VelocityAssessment
    metrics: dict[str, float]
    relations: list[EntityRelation]
    community_evidence: list[CommunityEvidence]
    near_duplicate_ids: list[str]
    signal_tier: SignalTier
    core_excerpt: str = ""
    zh_excerpt: str = ""
    overview: str = ""
    features: list[str] = Field(default_factory=list)
    zh_title: str = ""
    zh_overview: str = ""
    zh_features: list[str] = Field(default_factory=list)
    engineering_takeaway: str = ""
    llm: LlmPresentation | None = None


class BoardEntry(BaseModel):
    """Single ranked entry in one of the 4 boards."""

    model_config = ConfigDict(extra="forbid")

    entity_id: str
    rank: int
    metric_summary: str
    basis_badge: str


class SourceRunStatus(BaseModel):
    """Publicly safe source health summary (never exposes tokens or raw URLs with secrets)."""

    model_config = ConfigDict(extra="forbid")

    source_name: str
    platform: Platform
    status: SourceStatus
    fetched_count: int
    duration_ms: int
    message: str


class DomainMeta(BaseModel):
    model_config = ConfigDict(extra="forbid")

    key: str
    display_name: str
    sector_index: int
    group: str = "ai_models"
    group_label: str = ""
    icon: str = ""
    description: str = ""


class HotTopic(BaseModel):
    """Cross-platform breaking topic automatically converged across >=2 platforms."""

    model_config = ConfigDict(extra="forbid")

    topic: str
    entity_count: int
    platform_count: int
    platforms: list[str] = Field(default_factory=list)
    entity_ids: list[str] = Field(default_factory=list)
    sample_titles: list[str] = Field(default_factory=list)


class RadarBundle(BaseModel):
    """Immutable self-contained release payload for a single run."""

    model_config = ConfigDict(extra="forbid")

    schema_version: Literal[1] = 1
    run_id: str
    as_of_utc: datetime
    report_date: str
    publish_status: PublishStatus
    publish_reason: str
    domains: list[DomainMeta]
    executive_brief: ExecutiveBrief
    boards: dict[Literal["latest", "hot", "rising", "future"], list[BoardEntry]]
    hot_topics: list[HotTopic] = Field(default_factory=list)
    entities: list[PublishedEntity]
    source_runs: list[SourceRunStatus]
    llm_telemetry: LlmTelemetry = Field(default_factory=LlmTelemetry)
    stats: dict[str, int]


class ManifestEntry(BaseModel):
    model_config = ConfigDict(extra="forbid")

    run_id: str
    report_date: str
    as_of_utc: datetime
    publish_status: PublishStatus
    bundle_path: str
    report_path: str
    bundle_sha256: str
    entity_count: int


class ReleaseManifest(BaseModel):
    """Single atomic pointer file consumed by the static dashboard."""

    model_config = ConfigDict(extra="forbid")

    schema_version: Literal[1] = 1
    current_run_id: str
    updated_at_utc: datetime
    releases: list[ManifestEntry]


class CheckpointEntityMeta(BaseModel):
    model_config = ConfigDict(extra="forbid")

    entity_id: str
    last_seen_utc: datetime


class CheckpointFile(BaseModel):
    """Explicit CI cross-run baseline stored outside site/."""

    model_config = ConfigDict(extra="forbid")

    schema_version: Literal[1] = 1
    as_of_utc: datetime
    entities: list[CheckpointEntityMeta] = Field(default_factory=list)
    aliases: list[EntityAlias] = Field(default_factory=list)
    observations: list[MetricObservation] = Field(default_factory=list)


class AttemptSummary(BaseModel):
    """Sanitized status of the most recent run attempt (written on rejection too)."""

    model_config = ConfigDict(extra="forbid")

    run_id: str
    as_of_utc: datetime
    report_date: str
    publish_status: PublishStatus
    reason: str
    source_runs: list[SourceRunStatus]
    valid_entity_count: int
    core_ok_count: int
    checkpoint_bytes: int | None = None
    audit_warnings: list[str] = Field(default_factory=list)
