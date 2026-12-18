"""Configuration loading and validation from YAML files and environment variables."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any

import yaml
from pydantic import BaseModel, Field


class GitHubTrendingConfig(BaseModel):
    enabled: bool = True
    since: list[str] = Field(default_factory=lambda: ["daily", "weekly"])
    languages: list[str] = Field(
        default_factory=lambda: ["", "python", "rust", "cpp", "typescript"]
    )
    deadline_seconds: float = 25.0
    max_items_per_query: int = 25


class GitHubQueryConfig(BaseModel):
    name: str
    q: str = ""
    mode: str = "created"  # "created" (new repos) | "pushed" (active mainstream repos)
    min_stars: int | None = None
    lookback_days: int | None = None
    pushed_within_days: int | None = None


class GitHubRisingConfig(BaseModel):
    enabled: bool = True
    lookback_days: int = 30
    min_stars: int = 30
    per_page: int = 25
    min_interval_seconds: float = 0.0
    deadline_seconds: float = 25.0
    queries: list[GitHubQueryConfig] = Field(default_factory=list)


class SimpleEndpointConfig(BaseModel):
    enabled: bool = True
    url: str
    deadline_seconds: float = 20.0


class HackerNewsConfig(BaseModel):
    enabled: bool = True
    front_page_url: str = "https://hn.algolia.com/api/v1/search?tags=front_page&hitsPerPage=35"
    recent_url: str = "https://hn.algolia.com/api/v1/search_by_date"
    firebase_top_url: str = "https://hacker-news.firebaseio.com/v0/topstories.json"
    firebase_item_url_template: str = (
        "https://hacker-news.firebaseio.com/v0/item/{item_id}.json"
    )
    firebase_fallback_limit: int = 30
    min_points: int = 60
    lookback_hours: int = 48
    deadline_seconds: float = 35.0


class ArxivConfig(BaseModel):
    enabled: bool = True
    base_url: str = "https://export.arxiv.org/api/query"
    categories: list[str] = Field(
        default_factory=lambda: ["cs.CV", "cs.CL", "cs.AI", "cs.RO", "cs.LG"]
    )
    max_results_per_category: int = 15
    min_interval_seconds: float = 3.1
    deadline_seconds: float = 40.0


class RssFeedItemConfig(BaseModel):
    name: str
    url: str
    domain_hint: str | None = None
    is_frontier_source: bool = False
    max_entries_override: int | None = None


class RssFeedsConfig(BaseModel):
    enabled: bool = True
    deadline_seconds: float = 45.0
    max_entries_per_feed: int = 15
    max_age_days: int = 30
    max_workers: int = 6
    feeds: list[RssFeedItemConfig] = Field(default_factory=list)


class XSourceConfig(BaseModel):
    enabled: bool = True
    allow_public_export: bool = False
    mode: str = "auto"
    deadline_seconds: float = 20.0
    custom_rss_urls: list[str] = Field(default_factory=list)
    search_queries: list[str] = Field(default_factory=list)
    handles: list[str] = Field(default_factory=list)


class LobstersConfig(BaseModel):
    enabled: bool = True
    url: str = "https://lobste.rs/hottest.json"
    min_score: int = 5
    max_items: int = 30
    deadline_seconds: float = 15.0


class DevToConfig(BaseModel):
    enabled: bool = True
    base_url: str = "https://dev.to/api/articles"
    tags: list[str] = Field(
        default_factory=lambda: [
            "llm",
            "machinelearning",
            "computervision",
            "rag",
            "ai",
            "devops",
            "kubernetes",
            "rust",
        ]
    )
    excluded_tags: list[str] = Field(
        default_factory=lambda: [
            "beginners",
            "codenewbie",
            "watercooler",
            "discuss",
            "career",
            "memes",
            "jokes",
            "challenge",
        ]
    )
    top_days: int = 7
    per_tag: int = 12
    min_reactions: int = 8
    max_items: int = 35
    deadline_seconds: float = 35.0


class RedditConfig(BaseModel):
    enabled: bool = True
    mode: str = "auto"
    allow_public_json: bool = False
    oauth_token_url: str = "https://www.reddit.com/api/v1/access_token"
    oauth_base_url: str = "https://oauth.reddit.com"
    public_base_url: str = "https://www.reddit.com"
    subreddits: list[str] = Field(
        default_factory=lambda: [
            "LocalLLaMA",
            "MachineLearning",
            "computervision",
            "robotics",
            "PLC",
            "rag",
            "kubernetes",
        ]
    )
    sort: str = "hot"
    per_subreddit: int = 12
    min_upvotes: int = 20
    min_interval_seconds: float = 1.1
    max_items: int = 40
    deadline_seconds: float = 30.0


class V2exHotConfig(BaseModel):
    enabled: bool = False
    url: str = "https://www.v2ex.com/api/topics/hot.json"
    node_url_template: str = "https://www.v2ex.com/api/topics/show.json?node_name={node}"
    extra_nodes: list[str] = Field(default_factory=list)
    min_replies: int = 10
    allowed_nodes: list[str] = Field(
        default_factory=lambda: [
            "programmer",
            "python",
            "ai",
            "create",
            "linux",
            "devops",
            "cloud",
            "hardware",
            "rust",
            "go",
        ]
    )
    max_items: int = 20
    deadline_seconds: float = 15.0


class DiscourseForumItemConfig(BaseModel):
    name: str
    base_url: str
    period: str = "weekly"
    domain_hint: str | None = None
    min_likes: int = 3
    min_posts: int = 4
    max_items: int = 12


class DiscourseForumsConfig(BaseModel):
    enabled: bool = True
    deadline_seconds: float = 25.0
    max_workers: int = 4
    forums: list[DiscourseForumItemConfig] = Field(default_factory=list)


class ExternalHotlistEndpointConfig(BaseModel):
    name: str
    url: str
    format: str = "auto"
    max_items: int = 20


class ExternalHotlistConfig(BaseModel):
    enabled: bool = False
    deadline_seconds: float = 20.0
    endpoints: list[ExternalHotlistEndpointConfig] = Field(default_factory=list)


class HelloGitHubConfig(BaseModel):
    enabled: bool = True
    url: str = "https://abroad.hellogithub.com/v1/"
    sort_by: str = "featured"
    pages: int = 1
    max_items: int = 20
    max_age_days: int = 45
    deadline_seconds: float = 15.0


class SourcesConfig(BaseModel):
    github_trending: GitHubTrendingConfig = Field(default_factory=GitHubTrendingConfig)
    github_rising: GitHubRisingConfig = Field(default_factory=GitHubRisingConfig)
    huggingface_papers: SimpleEndpointConfig = Field(
        default_factory=lambda: SimpleEndpointConfig(
            url="https://huggingface.co/api/daily_papers?limit=40"
        )
    )
    huggingface_models: SimpleEndpointConfig = Field(
        default_factory=lambda: SimpleEndpointConfig(
            url="https://huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40"
        )
    )
    huggingface_spaces: SimpleEndpointConfig = Field(
        default_factory=lambda: SimpleEndpointConfig(
            url="https://huggingface.co/api/spaces?sort=trendingScore&direction=-1&limit=30"
        )
    )
    hackernews: HackerNewsConfig = Field(default_factory=HackerNewsConfig)
    lobsters: LobstersConfig = Field(default_factory=LobstersConfig)
    devto: DevToConfig = Field(default_factory=DevToConfig)
    reddit: RedditConfig = Field(default_factory=RedditConfig)
    v2ex_hot: V2exHotConfig = Field(default_factory=V2exHotConfig)
    discourse_forums: DiscourseForumsConfig = Field(default_factory=DiscourseForumsConfig)
    hellogithub: HelloGitHubConfig = Field(default_factory=HelloGitHubConfig)
    external_hotlist: ExternalHotlistConfig = Field(default_factory=ExternalHotlistConfig)
    arxiv: ArxivConfig = Field(default_factory=ArxivConfig)
    rss_feeds: RssFeedsConfig = Field(default_factory=RssFeedsConfig)
    x: XSourceConfig = Field(default_factory=XSourceConfig)


class DomainRuleConfig(BaseModel):
    display_name: str
    sector_index: int
    group: str = "ai_models"
    group_label: str = ""
    icon: str = ""
    description: str = ""
    match_threshold: int = 25
    strong_keywords: list[str] = Field(default_factory=list)
    medium_keywords: list[str] = Field(default_factory=list)
    weak_keywords: list[str] = Field(default_factory=list)


class ManufacturingTermsConfig(BaseModel):
    strong: list[str] = Field(default_factory=list)
    medium: list[str] = Field(default_factory=list)
    weak: list[str] = Field(default_factory=list)


class DomainsConfig(BaseModel):
    tie_break_priority: list[str]
    domains: dict[str, DomainRuleConfig]
    manufacturing_relevance_terms: ManufacturingTermsConfig
    frontier_keywords: list[str] = Field(default_factory=list)
    exclude_keywords: list[str] = Field(default_factory=list)


class HotnessAnchors(BaseModel):
    github_stars: float = 50000.0
    hn_points: float = 600.0
    lobsters_points: float = 120.0
    reddit_upvotes: float = 400.0
    devto_reactions: float = 120.0
    v2ex_replies: float = 120.0
    hf_upvotes: float = 120.0
    hf_likes: float = 2000.0
    rss_base: float = 30.0


class VelocityAnchors(BaseModel):
    stars_per_day: float = 500.0
    upvotes_per_day: float = 80.0
    likes_per_day: float = 200.0
    points_per_day: float = 300.0


class BoardsRulesConfig(BaseModel):
    min_domain_relevance: int = 25
    latest_window_hours: int = 72
    latest_future_skew_hours: int = 1
    hot_window_days: int = 14
    future_window_days: int = 14
    future_new_repo_days: int = 30
    future_new_repo_min_stars: int = 50
    velocity_min_hours: float = 12.0
    velocity_max_hours: float = 168.0
    board_size: int = 30


class LlmBudgetConfig(BaseModel):
    max_llm_items: int = 25
    max_total_calls: int = 26
    max_input_chars: int = 1800
    max_output_tokens: int = 450
    max_retries: int = 1
    prompt_version: str = "v1"
    schema_version: str = "v1"


class CheckpointConfig(BaseModel):
    retention_days: int = 30
    max_entities: int = 4000
    max_bytes: int = 2097152


class PublishGateConfig(BaseModel):
    core_sources: list[str] = Field(
        default_factory=lambda: [
            "github_trending",
            "github_rising",
            "huggingface_papers",
            "huggingface_models",
            "hackernews",
            "arxiv",
            "rss_feeds",
        ]
    )
    ok_min_sources: int = 3
    ok_min_entities: int = 10
    degraded_min_sources: int = 2
    degraded_min_entities: int = 5
    release_retention: int = 30


class ContentEnrichConfig(BaseModel):
    max_items: int = 55
    deadline_seconds: float = 35.0
    cache_hours: int = 72
    translate_enabled: bool = True
    translate_deadline_seconds: float = 25.0


class ScoringConfig(BaseModel):
    hotness_anchors: HotnessAnchors = Field(default_factory=HotnessAnchors)
    velocity_anchors: VelocityAnchors = Field(default_factory=VelocityAnchors)
    boards: BoardsRulesConfig = Field(default_factory=BoardsRulesConfig)
    llm: LlmBudgetConfig = Field(default_factory=LlmBudgetConfig)
    content_enrich: ContentEnrichConfig = Field(default_factory=ContentEnrichConfig)
    checkpoint: CheckpointConfig = Field(default_factory=CheckpointConfig)
    publish_gate: PublishGateConfig = Field(default_factory=PublishGateConfig)


class RuntimeSecrets(BaseModel):
    """Runtime credentials loaded purely from environment; never serialized to exports."""

    github_token: str | None = None
    allow_proxy_env: bool = False
    llm_api_key: str | None = None
    llm_base_url: str = "https://api.openai.com/v1"
    llm_model: str = "gpt-4o-mini"
    llm_protocol: str = "auto"
    allow_local_llm: bool = False
    x_bearer_token: str | None = None
    tavily_api_key: str | None = None
    reddit_client_id: str | None = None
    reddit_client_secret: str | None = None
    webhook_url: str | None = None
    webhook_channel: str = "generic"
    webhook_allowed_hosts: list[str] = Field(default_factory=list)
    public_url: str | None = None


class AppConfig(BaseModel):
    sources: SourcesConfig
    domains: DomainsConfig
    scoring: ScoringConfig
    secrets: RuntimeSecrets = Field(default_factory=RuntimeSecrets)


def _read_yaml(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        data = yaml.safe_load(fh)
    return data if isinstance(data, dict) else {}


def _env_truthy(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"}


def _load_dotenv(env_path: Path) -> None:
    """Load simple KEY=VALUE lines from .env without overriding explicit shell env vars."""
    if not env_path.is_file():
        return
    try:
        raw = env_path.read_text(encoding="utf-8")
    except OSError:
        return
    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("export "):
            stripped = stripped[7:].strip()
        if "=" not in stripped:
            continue
        key, val = stripped.split("=", 1)
        key = key.strip()
        val = val.strip()
        if len(val) >= 2 and val[0] == val[-1] and val[0] in {"'", '"'}:
            val = val[1:-1]
        if key and key not in os.environ:
            os.environ[key] = val


def load_secrets_from_env() -> RuntimeSecrets:
    allowed_hosts_raw = os.environ.get("TECH_RADAR_WEBHOOK_ALLOWED_HOSTS", "")
    allowed_hosts = [h.strip().lower() for h in allowed_hosts_raw.split(",") if h.strip()]
    proto = os.environ.get("TECH_RADAR_LLM_PROTOCOL", "").strip().lower() or "auto"
    if proto not in {"auto", "openai", "anthropic"}:
        proto = "auto"
    return RuntimeSecrets(
        github_token=os.environ.get("GITHUB_TOKEN", "").strip() or None,
        allow_proxy_env=_env_truthy("TECH_RADAR_ALLOW_PROXY"),
        llm_api_key=os.environ.get("TECH_RADAR_LLM_API_KEY", "").strip() or None,
        llm_base_url=(
            os.environ.get("TECH_RADAR_LLM_BASE_URL", "").strip() or "https://api.openai.com/v1"
        ),
        llm_model=os.environ.get("TECH_RADAR_LLM_MODEL", "").strip() or "gpt-4o-mini",
        llm_protocol=proto,
        allow_local_llm=_env_truthy("TECH_RADAR_ALLOW_LOCAL_LLM"),
        x_bearer_token=os.environ.get("X_BEARER_TOKEN", "").strip() or None,
        tavily_api_key=os.environ.get("TAVILY_API_KEY", "").strip() or None,
        reddit_client_id=os.environ.get("REDDIT_CLIENT_ID", "").strip() or None,
        reddit_client_secret=os.environ.get("REDDIT_CLIENT_SECRET", "").strip() or None,
        webhook_url=os.environ.get("TECH_RADAR_WEBHOOK_URL", "").strip() or None,
        webhook_channel=(
            os.environ.get("TECH_RADAR_WEBHOOK_CHANNEL", "").strip().lower() or "generic"
        ),
        webhook_allowed_hosts=allowed_hosts,
        public_url=os.environ.get("TECH_RADAR_PUBLIC_URL", "").strip() or None,
    )


def load_app_config(config_dir: Path | None = None) -> AppConfig:
    root = config_dir or (Path.cwd() / "config")
    _load_dotenv(root.parent / ".env")
    sources = SourcesConfig.model_validate(_read_yaml(root / "sources.yaml"))
    domains = DomainsConfig.model_validate(_read_yaml(root / "domains.yaml"))
    scoring = ScoringConfig.model_validate(_read_yaml(root / "scoring.yaml"))
    secrets = load_secrets_from_env()
    return AppConfig(sources=sources, domains=domains, scoring=scoring, secrets=secrets)
