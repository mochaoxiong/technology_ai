"""Entity grounding and community noise guards inspired by mvanhorn/last30days-skill.

Provides two deterministic safeguards for keyless/API community streams:
1. Grounded target URL extraction: promotes a GitHub/arXiv/HF link inside a self-post or
   article body to ``target_url`` ONLY when grounded by entity tokens in the post title
   (or when a non-listicle post cites a single unambiguous technical artifact).
2. Polysemy grounding guard: prevents everyday polysemous words (e.g. "agent", "memory",
   "skills", "vision", "edge") from qualifying off-topic human-interest discussions into
   technical focus channels without at least one unambiguous technical anchor.
"""

from __future__ import annotations

import re
import urllib.parse

from tech_radar.ingest.huggingface import split_arxiv_id
from tech_radar.models import CanonicalEntity, EntityType, Platform

_SHORTENER_HOSTS = frozenset(
    {
        "bit.ly",
        "tinyurl.com",
        "rb.gy",
        "cutt.ly",
        "is.gd",
        "rebrand.ly",
        "shorturl.at",
        "tiny.cc",
        "ow.ly",
        "lnkd.in",
        "buff.ly",
    }
)

_NON_TARGET_HOSTS = frozenset(
    {
        "reddit.com",
        "old.reddit.com",
        "new.reddit.com",
        "redd.it",
        "i.redd.it",
        "v.redd.it",
        "preview.redd.it",
        "imgur.com",
        "i.imgur.com",
        "giphy.com",
        "youtube.com",
        "youtu.be",
        "v2ex.com",
    }
)

_EXCLUDED_GH_OWNERS = frozenset(
    {
        "topics",
        "trending",
        "explore",
        "search",
        "orgs",
        "users",
        "sponsors",
        "settings",
        "marketplace",
        "features",
        "about",
        "pricing",
        "security",
        "enterprise",
        "gist",
        "notifications",
        "login",
        "signup",
    }
)

_EXCLUDED_HF_ROOTS = frozenset(
    {
        "blog",
        "docs",
        "settings",
        "login",
        "join",
        "pricing",
        "tasks",
        "organizations",
        "chat",
    }
)

_GENERIC_SLUG_AFFIXES = frozenset(
    {
        "ai",
        "ml",
        "dl",
        "llm",
        "llms",
        "py",
        "python",
        "rs",
        "rust",
        "go",
        "golang",
        "js",
        "ts",
        "cpp",
        "cxx",
        "app",
        "cli",
        "sdk",
        "api",
        "lib",
        "core",
        "dev",
        "open",
        "the",
        "new",
        "fast",
        "mini",
        "tiny",
        "pro",
        "plus",
        "official",
        "project",
        "projects",
        "org",
        "lab",
        "labs",
        "team",
        "tech",
        "inc",
        "hub",
        "awesome",
        "demo",
        "tool",
        "tools",
    }
)

_URL_IN_TEXT_RE = re.compile(r"https?://[^\s<>()\[\]\"']+", re.I)
_GH_PATH_RE = re.compile(r"^/([^/]+)/([^/]+?)(?:\.git)?(?:/.*)?$")
_ARXIV_URL_PATH_RE = re.compile(r"^/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5}(?:v\d+)?)(?:\.pdf)?$", re.I)
_LISTICLE_TITLE_RE = re.compile(
    r"(?:\b(?:top\s+\d+|\d+\s+(?:best|top|open[- ]source|github|ai|python|rust)\b|"
    r"awesome\s+|roundup|weekly\s+digest|monthly\s+digest|curated\s+list)\b|"
    r"(?:周刊|月刊|早报|晚报|日报|精选|盘点|汇总|合集|大盘点))",
    re.I,
)
_WORD_TOKEN_RE = re.compile(r"[a-z0-9]{2,}", re.I)

# Everyday English words in domains.yaml that require technical grounding on open discussions
POLYSEMOUS_DOMAIN_KEYWORDS = frozenset(
    {
        "agent",
        "agents",
        "memory",
        "skill",
        "skills",
        "sandbox",
        "workflow",
        "assistant",
        "copilot",
        "planning",
        "automation",
        "vision",
        "visual",
        "image",
        "video",
        "frame",
        "pixel",
        "tracking",
        "camera",
        "detection",
        "edge",
        "local",
        "offline",
        "clustering",
        "optimization",
        "regression",
        "classification",
        "eval",
        "evaluation",
        "benchmark",
        "simulation",
        "sparse",
        "solver",
        "gradient",
        "knowledge",
        "graph",
        "retrieval",
        "indexing",
        "citation",
        "metadata",
        "cloud",
        "server",
        "network",
        "performance",
        "runtime",
        "patch",
        "security",
        "architecture",
        "container",
        "browsers",
        "hardware",
        "industrial",
        "real-time",
    }
)

_UNAMBIGUOUS_TECH_ANCHOR_RE = re.compile(
    r"\b("
    r"ai|llm|llms|vlm|vla|slm|moe|gpt|claude|opus\s*\d|sonnet\s*\d|gemini|qwen|deepseek|llama|mistral|gemma|"
    r"openai|anthropic|nvidia|huggingface|arxiv|pytorch|jax|onnx|tensorrt|openvino|vllm|sglang|"
    r"ollama|grok|deepmind|xai|meta(?:'s)?\s+(?:ai|muse|llama|quest|spies|model|models|open)|"
    r"muse(?:\s+(?:spark|glimmer|ember|video|image|network|conversations?|ai|model)"
    r"|[-_](?:spark|glimmer|ember))|"
    r"gguf|lora|qlora|dpo|grpo|rlhf|rag|graphrag|lightrag|mcp|langgraph|autogen|crewai|"
    r"yolo|opencv|sam2|sam3|gaussian|point\s*cloud|ocr|lidar|ros2|isaac|plc|scada|opc[- ]ua|mes|"
    r"anomalib|genicam|ethercat|profinet|zenoh|a2a|ag[- ]ui|agentgateway|"
    r"python|rust|golang|typescript|javascript|c\+\+|zig|cuda|triton|wasm|webassembly|ebpf|"
    r"linux|ubuntu|kernel|compiler|docker|kubernetes|k8s|devops|sre|terraform|opentelemetry|"
    r"postgresql|duckdb|clickhouse|kafka|neo4j|qdrant|milvus|pgvector|sql|database|gpui|wgpu|webview2|mlx|"
    r"github|git|open[- ]source|cli|sdk|api|http|tls|ssl|ssh|dns|nfs|cve|exploit|vulnerab|root|"
    r"gpu|cpu|npu|vram|quantiz|inference|token|tokens|transformer|neural|diffusion|robotics|robot|"
    r"code|coding|codebase|vibecod\w*|vibe[- ]cod\w*|agentic|software|engineer(?:ing|s)?|"
    r"internal\s+tools?|workflow\s+automation|ide|vscode|cursor|copilot|codex|open[- ]weight|"
    r"developer|programming|firmware|embedded|iot"
    r")\b",
    re.I,
)

_CJK_TECH_ANCHOR_RE = re.compile(
    r"(?:大模型|开源|推理|智能体|算法|量化|部署|架构|数据库|内核|编译器|容器|机器人|"
    r"具身|多模态|知识图谱|向量|微调|算力|端侧|工业视觉|缺陷检测|上位机|边缘计算|"
    r"神经网络|强化学习|代码生成|协议|网关|算子)"
)


def _norm_host(url: str) -> str:
    try:
        host = (urllib.parse.urlparse(url.strip()).hostname or "").lower().rstrip(".")
        return host[4:] if host.startswith("www.") else host
    except Exception:
        return ""


def contains_link_shortener(text_or_url: str) -> bool:
    """Return True if text_or_url contains a known link-shortener URL (spam indicator)."""
    if not text_or_url:
        return False
    candidates = _URL_IN_TEXT_RE.findall(text_or_url)
    if not candidates and text_or_url.startswith(("http://", "https://")):
        candidates = [text_or_url]
    for raw in candidates:
        cleaned = raw.rstrip(".,;:!?)]}\"'")
        host = _norm_host(cleaned)
        if host in _SHORTENER_HOSTS:
            return True
    return False


def _clean_extracted_url(raw: str) -> str:
    return raw.strip().rstrip(".,;:!?)]}\"'`>")


def _parse_technical_artifact(url: str) -> tuple[str, str | None, set[str]] | None:
    """Parse URL into (canonical_artifact_url, github_repo_url_or_none, grounding_tokens)."""
    try:
        p = urllib.parse.urlparse(url)
    except Exception:
        return None
    if p.scheme.lower() not in {"http", "https"}:
        return None
    host = _norm_host(url)
    path = p.path or ""

    if host == "github.com":
        m = _GH_PATH_RE.match(path)
        if not m:
            return None
        owner, repo = m.group(1), m.group(2)
        if owner.lower() in _EXCLUDED_GH_OWNERS or repo.lower() in {"issues", "discussions"}:
            return None
        canon_gh = f"https://github.com/{owner}/{repo}"
        tokens = _derive_slug_tokens(owner, repo)
        return canon_gh, canon_gh, tokens

    if host in {"arxiv.org", "export.arxiv.org"}:
        m = _ARXIV_URL_PATH_RE.match(path)
        if not m:
            return None
        base_id, _ = split_arxiv_id(m.group(1))
        if not base_id:
            return None
        return f"https://arxiv.org/abs/{base_id}", None, {base_id.lower()}

    if host == "huggingface.co":
        parts = [seg for seg in path.strip("/").split("/") if seg]
        if not parts or parts[0].lower() in _EXCLUDED_HF_ROOTS:
            return None
        if parts[0].lower() == "papers" and len(parts) >= 2:
            base_id, _ = split_arxiv_id(parts[1])
            if base_id:
                return f"https://arxiv.org/abs/{base_id}", None, {base_id.lower()}
            return None
        if parts[0].lower() == "spaces" and len(parts) >= 3:
            owner, name = parts[1], parts[2]
            canon_hf = f"https://huggingface.co/spaces/{owner}/{name}"
            return canon_hf, None, _derive_slug_tokens(owner, name)
        if parts[0].lower() == "datasets" and len(parts) >= 3:
            return None
        if len(parts) >= 2 and parts[0].lower() not in {"spaces", "papers", "datasets"}:
            owner, name = parts[0], parts[1]
            canon_hf = f"https://huggingface.co/{owner}/{name}"
            return canon_hf, None, _derive_slug_tokens(owner, name)

    return None


def _derive_slug_tokens(owner: str, name: str) -> set[str]:
    tokens: set[str] = set()
    raw_name = name.lower().removesuffix(".git")
    if len(raw_name) >= 3 and raw_name not in _GENERIC_SLUG_AFFIXES:
        tokens.add(raw_name)
    # Compact alphanumeric form (e.g. "llama.cpp" -> "llamacpp", "sam-2" -> "sam2")
    compact_name = re.sub(r"[^a-z0-9]+", "", raw_name)
    if len(compact_name) >= 4 and compact_name not in _GENERIC_SLUG_AFFIXES:
        tokens.add(compact_name)

    for part in re.split(r"[^a-z0-9]+", raw_name):
        if len(part) >= 4 and part not in _GENERIC_SLUG_AFFIXES:
            tokens.add(part)

    raw_owner = owner.lower()
    for part in re.split(r"[^a-z0-9]+", raw_owner):
        if len(part) >= 5 and part not in _GENERIC_SLUG_AFFIXES:
            tokens.add(part)
    return tokens


def _title_grounds_tokens(title: str, grounding_tokens: set[str]) -> bool:
    if not title or not grounding_tokens:
        return False
    low_title = title.lower()
    compact_title = re.sub(r"[^a-z0-9]+", " ", low_title)
    title_words = set(_WORD_TOKEN_RE.findall(low_title))
    joined_alnum = re.sub(r"[^a-z0-9]+", "", low_title)

    for tok in grounding_tokens:
        if ("." in tok or "-" in tok or "_" in tok) and tok in low_title:
            return True
        if tok in title_words:
            return True
        if len(tok) >= 5 and (tok in compact_title or tok in joined_alnum):
            return True
    return False


def extract_grounded_target_url(
    *,
    title: str,
    body_text: str = "",
    direct_url: str | None = None,
    self_hosts: frozenset[str] = frozenset(),
) -> tuple[str | None, str | None]:
    """Extract (target_url, linked_github_url) with Entity Grounding protection.

    - Direct external link posts are trusted directly (unless pointing to a shortener,
      media host, or the discussion platform itself).
    - Body-extracted URLs must pass title Entity Grounding (or be the sole technical
      artifact in a non-listicle post) so multi-repo roundups and incidental links
      never inflate cross-platform resonance.
    """
    blocked_hosts = _NON_TARGET_HOSTS | self_hosts
    if direct_url:
        cleaned_direct = _clean_extracted_url(direct_url)
        host = _norm_host(cleaned_direct)
        if (
            cleaned_direct.startswith(("http://", "https://"))
            and host
            and host not in blocked_hosts
            and host not in _SHORTENER_HOSTS
        ):
            parsed_art = _parse_technical_artifact(cleaned_direct)
            if parsed_art is not None:
                canon_target, gh_url, _ = parsed_art
                return canon_target, gh_url
            return cleaned_direct, None

    if not body_text:
        return None, None

    seen_canon: set[str] = set()
    candidates: list[tuple[str, str | None, set[str]]] = []
    for m in _URL_IN_TEXT_RE.finditer(body_text):
        cand_url = _clean_extracted_url(m.group(0))
        if _norm_host(cand_url) in _SHORTENER_HOSTS:
            continue
        parsed_art = _parse_technical_artifact(cand_url)
        if parsed_art is None:
            continue
        canon_target, gh_url, toks = parsed_art
        if canon_target in seen_canon:
            continue
        seen_canon.add(canon_target)
        candidates.append((canon_target, gh_url, toks))

    if not candidates:
        return None, None

    # 1. Prefer the first candidate explicitly grounded by entity tokens in the title
    for canon_target, gh_url, toks in candidates:
        if _title_grounds_tokens(title, toks):
            return canon_target, gh_url

    # 2. Single-artifact non-listicle fallback (e.g. "[P] Open-sourced our PLC detector")
    if len(candidates) == 1 and not _LISTICLE_TITLE_RE.search(title or ""):
        canon_target, gh_url, _ = candidates[0]
        return canon_target, gh_url

    # Multiple ungrounded URLs (roundups / awesome lists / comparison footnotes) -> do not bind!
    return None, None


def has_unambiguous_tech_grounding(ent: CanonicalEntity, text: str) -> bool:
    """Return True if an open community/discussion entity has an unambiguous technical anchor."""
    # Structured code/paper/model entities or curated RSS domain_hints are inherently grounded
    if ent.entity_type in {EntityType.REPO, EntityType.PAPER, EntityType.MODEL, EntityType.SPACE}:
        return True
    if ent.domain_hints or ent.is_frontier_source:
        return True
    if any(
        r.target_entity_id.startswith(("repo:", "paper:", "model:", "space:"))
        for r in ent.relations
    ):
        return True
    for u in (ent.canonical_url, ent.target_url):
        if u and _parse_technical_artifact(u) is not None:
            return True
    return bool(_UNAMBIGUOUS_TECH_ANCHOR_RE.search(text) or _CJK_TECH_ANCHOR_RE.search(text))


def requires_polysemy_grounding(ent: CanonicalEntity) -> bool:
    """Open community streams where everyday polysemous words frequently appear out of context."""
    if ent.entity_type == EntityType.DISCUSSION:
        return True
    return any(
        p in ent.platforms
        for p in (Platform.DEVTO, Platform.REDDIT, Platform.V2EX, Platform.COMMUNITY)
    )
