"""Deterministic cross-platform breaking topic aggregation (zero-LLM, topic-agnostic)."""

from __future__ import annotations

import re
from collections import Counter
from datetime import UTC, datetime, timedelta

from tech_radar.models import CanonicalEntity, EntityType, HotTopic, Platform
from tech_radar.process.identity import _HF_PACKAGING_SUFFIX_RE

_URL_RE = re.compile(r"https?://\S+", re.I)
# ASCII alphanumeric boundaries so product tokens embedded inside Chinese prose
# (e.g. "OpenAI Skydive刚发就被逆向") are extracted cleanly without spaces.
_TOKEN_RE = re.compile(
    r"(?<![A-Za-z0-9])([A-Za-z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+){0,2})(?![A-Za-z0-9])"
)
_BIGRAM_PHRASE_RE = re.compile(
    r"(?<![A-Za-z0-9])"
    r"(?=([A-Z][A-Za-z0-9]*(?:[-.][A-Za-z0-9]+)?\s+[A-Z][A-Za-z0-9]{2,18})(?![A-Za-z0-9]))"
)
_MAJOR_BRAND_PREFIXES = frozenset(
    {
        "gemini", "claude", "gpt", "deepseek", "qwen", "llama", "gemma", "nano",
        "openai", "anthropic", "nvidia", "mistral", "kimi", "muse",
    }
)
_BIGRAM_TAIL_BLOCK = frozenset(
    {
        "blog", "news", "post", "posts", "team", "labs", "research", "cloud", "model", "models",
        "agent", "agents", "api", "app", "apps", "paper", "papers", "release", "releases",
        "update", "updates", "report", "server", "client", "system", "systems", "platform",
        "framework", "tool", "tools", "project", "projects", "data", "guide", "docs", "demo",
        "chat", "pro", "plus", "max", "mini", "lite", "ultra", "free", "open", "new", "with",
        "from", "into", "over", "for", "and", "the", "users", "user", "using", "based", "built",
        "account", "plan", "pricing", "support", "review", "benchmark", "benchmarks",
        "cyber", "today", "weekly", "official", "developer", "developers", "engineering",
    }
)
_DIGIT_RE = re.compile(r"\d")
_LETTER_RE = re.compile(r"[A-Za-z]")
_PURE_VERSION_RE = re.compile(r"^(?:v|rc|beta|alpha)?\d+(?:\.\d+)*$", re.I)
_YEAR_OR_DATE_RE = re.compile(r"^(?:20\d{2}|19\d{2})(?:-\d{2})?$")
_CJK_RE = re.compile(r"[\u4e00-\u9fff]")
_ASCII_WORD_RE = re.compile(r"[A-Za-z]{4,}")
_ENGLISH_PROSE_SUFFIXES: tuple[str, ...] = (
    "tion", "sion", "ment", "ness", "ity", "able", "ible", "ical",
    "ious", "eous", "ally", "ency", "ancy", "ative", "itive",
)

# High-frequency English prose, generic tech words, languages, major companies,
# and evergreen model families (bare names excluded; versioned releases like Qwen4
# or DeepSeek-V4 remain eligible!).
_TOPIC_STOPWORDS: frozenset[str] = frozenset(
    {
        # Common English / headlines
        "about", "after", "again", "against", "almost", "already", "also", "always",
        "among", "another", "anyone", "anything", "around", "back", "based", "because",
        "been", "before", "being", "below", "best", "better", "between", "beyond",
        "both", "bring", "brings", "build", "building", "built", "call", "called",
        "calls", "came", "cannot", "case", "cases", "change", "changes", "check",
        "clean", "clear", "click", "clicks", "close", "come", "comes", "coming",
        "complete", "could", "create", "created", "creating", "current", "currently",
        "daily", "days", "deep", "default", "demo", "demos", "design", "designed",
        "detail", "details", "different", "direct", "directly", "docs", "document",
        "documentation", "does", "doing", "done", "down", "download", "driven", "drop",
        "dual", "during", "each", "early", "easier", "easily", "easy", "edition",
        "efficient", "either", "else", "enable", "enables", "enough", "entire", "even",
        "ever", "every", "everyone", "everything", "example", "examples", "existing",
        "experience", "explain", "explained", "explore", "extra", "face", "fact",
        "fail", "failed", "fast", "faster", "fastest", "feature", "features", "feel",
        "file", "files", "final", "find", "first", "five", "fixed", "fixes", "focus",
        "following", "form", "found", "four", "free", "from", "front", "full", "fully",
        "future", "general", "getting", "give", "given", "gives", "global", "going",
        "good", "great", "group", "grow", "growing", "guide", "hand", "handle", "hands",
        "hard", "have", "having", "help", "helps", "here", "high", "higher", "highly",
        "history", "home", "hours", "however", "huge", "human", "humans", "idea",
        "ideas", "impact", "implement", "implementation", "improve", "improved",
        "improvement", "improvements", "include", "includes", "including", "index",
        "info", "inside", "install", "instead", "into", "intro", "introduce",
        "introduced", "introduces", "introducing", "issue", "issues", "item", "items",
        "january", "february", "march", "april", "june", "july", "august", "september",
        "october", "november", "december", "monday", "tuesday", "wednesday", "thursday",
        "friday", "saturday", "sunday",
        "just", "keep", "keeps", "kind", "know", "known", "knows", "labs", "large",
        "larger", "largest", "last", "late", "later", "latest", "launch", "launched",
        "launches", "launching", "lead", "leading", "learn", "learned", "learning",
        "least", "left", "less", "level", "life", "light", "lightweight", "like",
        "likely", "limit", "limits", "line", "lines", "link", "links", "list", "little",
        "live", "load", "local", "locally", "long", "longer", "look", "looking", "looks",
        "made", "main", "major", "make", "makes", "making", "manage", "management",
        "many", "mark", "market", "mass", "match", "matter", "maybe", "mean", "means",
        "meet", "meeting", "member", "might", "million", "mind", "mini", "minimal",
        "missing", "mode", "modern", "month", "months", "more", "most", "mostly",
        "move", "moving", "much", "multi", "must", "name", "named", "names", "native",
        "natural", "near", "need", "needed", "needs", "never", "news", "next", "nice",
        "nine", "none", "normal", "note", "notes", "nothing", "number", "numbers",
        "official", "office", "offline", "often", "once", "ones", "online", "only", "onto",
        "archive", "archives", "anna", "health", "helium", "friends", "phone", "phones", "billing",
        "finance", "financial", "banking", "trading", "commerce", "retail", "medical", "legal",
        "safeguards", "safeguard", "outputs", "classroom", "settlement",
        "open", "opened", "opening", "opens", "operate", "operating", "option",
        "options", "order", "original", "other", "others", "otherwise", "ours", "over",
        "overview", "page", "pages", "paid", "paper", "papers", "part", "parts", "pass",
        "past", "path", "paths", "pattern", "patterns", "people", "percent", "perfect",
        "perform", "performance", "period", "person", "personal", "phase", "place",
        "plan", "plans", "play", "plus", "point", "points", "popular", "port",
        "portable", "possible", "post", "posts", "power", "powered", "powerful",
        "practical", "practice", "present", "pretty", "preview", "previous", "price",
        "pricing", "primary", "private", "problem", "problems", "process", "processing",
        "product", "production", "products", "profile", "program", "progress", "project",
        "projects", "promise", "proof", "proper", "provide", "provides", "public",
        "publish", "published", "pull", "pure", "push", "quality", "question",
        "questions", "quick", "quickly", "quite", "rather", "reach", "read", "reading",
        "ready", "real", "really", "reason", "reasons", "recent", "recently", "record",
        "reduce", "reduced", "reference", "related", "release", "released", "releases",
        "releasing", "reliable", "remain", "remote", "remove", "replace", "replacing",
        "reply", "report", "reports", "request", "require", "requires", "research",
        "researchers", "resource", "resources", "response", "rest", "result", "results",
        "return", "review", "rewrite", "right", "rise", "rising", "road", "roadmap",
        "role", "round", "rule", "rules", "running", "runs", "safe", "safety", "said",
        "same", "sample", "save", "says", "scale", "scaling", "scene", "score", "scores",
        "screen", "second", "section", "secure", "security", "seem", "seems", "seen",
        "self", "self-hosted", "send", "sense", "series", "serious", "serve", "server",
        "servers", "service", "services", "serving", "session", "sets", "setting",
        "settings", "setup", "seven", "several", "share", "shared", "sharing", "shell",
        "shift", "ship", "shipped", "shipping", "short", "should", "show", "showing",
        "shown", "shows", "side", "sign", "signal", "signals", "simple", "simply",
        "since", "single", "site", "sites", "size", "small", "smaller", "smart", "some",
        "someone", "something", "sometimes", "soon", "sort", "sound", "source", "sources",
        "space", "spaces", "speak", "special", "specific", "speed", "spend", "stack",
        "stage", "standard", "standards", "star", "stars", "start", "started", "starter",
        "starting", "starts", "state", "static", "status", "stay", "step", "steps",
        "still", "stop", "store", "story", "stories", "stream", "streaming", "strong",
        "structure", "structured", "study", "style", "such", "suite", "summary", "super",
        "support", "supported", "supporting", "supports", "sure", "surface", "switch",
        "sync", "system", "systems", "table", "take", "taken", "takes", "taking", "talk",
        "talking", "target", "task", "tasks", "team", "teams", "tech", "technical",
        "technique", "techniques", "technology", "tell", "template", "templates", "term",
        "terms", "test", "tested", "testing", "tests", "text", "than", "that", "their",
        "them", "themselves", "then", "there", "these", "they", "thing", "things",
        "think", "thinking", "third", "this", "those", "though", "thought", "thousand",
        "thread", "three", "through", "time", "times", "tiny", "title", "today",
        "together", "told", "tool", "toolkit", "tools", "topic", "topics", "total",
        "toward", "towards", "track", "tracking", "trade", "train", "trained", "training",
        "tree", "trend", "trending", "trends", "true", "truly", "trust", "trying",
        "turn", "turns", "tutorial", "twice", "type", "types", "ultra", "under",
        "understand", "understanding", "unified", "unit", "universal", "university",
        "until", "update", "updated", "updates", "upgrade", "upon", "usage", "used",
        "useful", "user", "users", "uses", "using", "usually", "utility", "valid",
        "value", "values", "various", "version", "versions", "very", "video", "videos",
        "view", "views", "virtual", "vision", "visual", "voice", "wait", "want", "wants",
        "watch", "ways", "week", "weekly", "weeks", "weight", "weights", "welcome",
        "well", "went", "were", "what", "whatever", "when", "where", "whether", "which",
        "while", "white", "whole", "whom", "whose", "wide", "will", "with", "within",
        "without", "word", "words", "work", "worked", "worker", "workers", "workflow",
        "workflows", "working", "works", "world", "worth", "would", "write", "writing",
        "written", "wrong", "year", "years", "your", "yourself", "zero",
        # Generic technical domains, ecosystems, languages, platforms, companies, evergreen families
        "agent", "agents", "agentic", "ai-agent", "algorithm", "algorithms", "alibaba",
        "alignment", "alpha", "alternative", "alternatives", "amazon", "amd", "analysis",
        "analytics", "android", "anthropic", "apache", "api", "apis", "app", "apple",
        "application", "applications", "apps", "architecture", "arm", "article", "articles",
        "artificial", "arxiv", "assistant", "assistants", "async", "attention", "audio",
        "audit", "auth", "auto", "automated", "automation", "autonomous", "aws", "azure",
        "backend", "baidu", "base", "bash", "batch", "benchmark", "benchmarks", "berkeley",
        "beta", "billion", "binary", "blog", "blogs", "browser", "browsers", "bug", "bugs",
        "bytedance", "cache", "camera", "canvas", "causal", "chain", "changelog", "chat",
        "chatbot", "chatgpt", "checkpoint", "chip", "chips", "chrome", "chromium", "claude",
        "cli", "client", "clients", "clone", "cloud", "cloudflare", "cluster", "cncf", "code",
        "codebase",
        "coder", "codex", "coding", "cohere", "command", "compiler", "component", "components",
        "compression", "compute", "computer", "computer-use", "config", "console",
        "container", "containers", "content", "context", "control", "copilot", "core",
        "corpus", "cost", "cpp", "cpu", "cpus", "cross-platform", "cuda", "cursor",
        "custom", "cyber", "daemon", "dashboard", "data", "database", "databases", "dataset",
        "datasets", "debug", "debugger", "debugging", "decoder", "deepmind", "deepseek",
        "defect", "deploy", "deployment", "desktop", "detection", "dev", "developer",
        "developers", "development", "device", "devices", "devops", "devto", "devtools",
        "diff", "diffusers", "diffusion", "digital", "discord", "discourse", "distillation",
        "distributed", "django", "docker", "driver", "duckdb", "dynamic", "edge", "editor",
        "electron", "embedded", "embedding", "embeddings", "embodied", "encoder", "endpoint",
        "engine", "engineer", "engineering", "engineers", "engines", "enterprise", "entity",
        "error", "eval", "evals", "evaluation", "event", "events", "exec", "execution",
        "extension", "extensions", "facebook", "factory", "fastapi", "feed", "figma",
        "finding", "findings", "fine-tuning", "finetune", "finetuning", "firefox", "firmware",
        "flash", "flask", "flow", "font",
        "fork", "format", "forum", "forums", "foundation", "frame", "framework", "frameworks",
        "frontend", "function", "functions", "fusion", "game", "games", "gateway", "gemini",
        "gemma", "generate", "generated", "generation", "generative", "ggml", "gguf", "git",
        "github", "gitlab", "golang", "google", "gpt", "gpu", "gpus", "gradio", "graph",
        "graphql", "graphrag", "grid", "grpc", "gui", "hacker", "hackernews", "hardware",
        "harness", "helm", "host", "hosted", "hosting", "html", "http", "https", "huawei",
        "huggingface", "hybrid", "ide", "ieee", "image", "images", "images-to-video",
        "indexing", "industrial", "inference", "infoq", "infra", "infrastructure", "input",
        "inspection", "instance", "instruct", "instruction", "intel", "intelligence",
        "interactive", "interface", "internet", "ios", "iot", "java", "javascript", "jax",
        "jetson", "json", "jupyter", "kafka", "kernel", "knowledge", "kotlin", "kubernetes",
        "langchain", "langgraph", "language", "languages", "latency", "layer", "layers",
        "lean", "library", "libraries", "license", "lidar", "linux", "llama", "llama.cpp",
        "llm", "llms", "lobsters", "log", "logging", "logs", "lora", "lwn", "mac", "machine",
        "macos", "mamba", "manufacturing", "markdown", "math", "matrix", "mcp", "media",
        "medium", "meituan", "memory", "mesh", "meta", "metadata", "metric", "metrics",
        "micro", "microservices", "microsoft", "milvus", "minimax", "mistral", "mit", "mlx",
        "mobile", "modbus", "model", "models", "module", "modules", "monitor", "monitoring",
        "mozilla", "multi-agent", "multimodal", "mysql", "nano", "neo4j", "network", "networks",
        "neural", "nextjs", "nginx", "nixos", "node", "nodejs", "nodes", "notebook",
        "notion", "npu", "nvidia", "oauth", "object", "observability", "ocr", "ollama",
        "on-device", "onnx", "onnxruntime", "ontology", "opc-ua", "openai", "open-source",
        "open-weight", "opencv", "opensource", "opentelemetry", "openvino", "optimization",
        "optimize", "optimized", "orchestration", "orchestrator", "oschina", "output",
        "package", "packages", "packaging", "parallel", "parameter", "parameters", "parse",
        "parser", "parsing", "patch", "patches", "pcb", "pdf", "peft", "perl", "pgvector",
        "php", "physical", "pipeline", "pipelines", "pixel", "platform", "platforms",
        "playwright", "plc", "plugin", "plugins", "policy", "pose", "post-training",
        "postgres", "postgresql", "prediction", "pretraining", "privacy", "pro", "prompt",
        "prompts", "protocol", "protocols", "proxy", "pruning", "pydantic", "pytest",
        "python", "pytorch", "qbitai", "qdrant", "qlora", "qualcomm", "quantization",
        "quantized", "query", "queue", "qwen", "radar", "rag", "react", "realtime",
        "real-time", "reasoning", "reddit", "redis", "regression", "reinforcement", "render",
        "rendering", "repo", "repos", "repository", "repositories", "reranker", "retrieval",
        "rlhf", "rlvr", "robot", "robotics", "robots", "rocm", "ros2", "router", "rss",
        "ruby", "ruanyifeng", "runner", "runtime", "rust", "safari", "safetensors",
        "sandbox", "scada", "scala", "scalable", "scheduler", "schema", "science",
        "scientific", "scraping", "script", "scripts", "sdk", "search", "segmentation",
        "selenium", "semantic", "sensor", "sglang", "silicon", "sim2real", "simulation",
        "skill", "skills", "slack", "slm", "smt", "software", "solver", "sparse", "spec",
        "speech", "sql", "sqlite", "sre", "stanford", "storage", "streamlit", "stripe",
        "studio", "subagent", "substack", "swift", "synthesis", "tabular", "tauri",
        "telemetry", "tencent", "tensorflow", "tensorrt", "terminal", "terraform",
        "text-generation", "text-to-image", "text-to-speech", "text-to-video", "theorem",
        "thermal", "throughput", "time-series", "token", "tokenizer", "tokens", "toml",
        "trace", "tracing", "transformer", "transformers", "triton", "tts", "tui", "turbo",
        "twitter", "typescript", "ui", "unsloth", "url", "uvicorn", "vector", "vercel",
        "verification", "vla", "vlm", "vllm", "vram", "vscode", "vue", "v2ex", "wasm",
        "web", "webassembly", "webkit", "webpage", "website", "websocket", "webview",
        "weaviate", "wikipedia", "window", "windows", "workbench", "workstation", "wrapper",
        "xai", "xgboost", "xml", "yaml", "yolo", "youtube", "zenoh", "zig",
    }
)


def _entity_topic_text(ent: CanonicalEntity) -> str:
    """Build clean text for topic extraction without owner handles or URL domains."""
    title = ent.title.strip()
    if ent.entity_type in {EntityType.REPO, EntityType.MODEL, EntityType.SPACE} and "/" in title:
        # Exclude owner/org prefix so prolific orgs don't masquerade as breaking topics
        title = title.split("/", 1)[1]
    desc = _URL_RE.sub(" ", (ent.description or "")[:240])
    clean_title = _URL_RE.sub(" ", title)
    return f"{clean_title}\n{desc}"


def _is_candidate_token(raw: str) -> bool:
    tok = raw.strip("-.")
    if len(tok) < 4 or len(tok) > 28:
        return False
    low = tok.lower()
    if low in _TOPIC_STOPWORDS:
        return False
    if _PURE_VERSION_RE.match(low) or _YEAR_OR_DATE_RE.match(low):
        return False
    if len(_LETTER_RE.findall(tok)) < 2:
        return False
    # Filter plain English prose inflections/derivations (e.g. "Finding", "Scaling", "Adaptive")
    # while keeping digits ("Qwen4"), hyphens ("DeepSeek-V4"), and CamelCase ("DeskDive").
    has_struct_marker = (
        bool(_DIGIT_RE.search(tok))
        or ("-" in tok)
        or ("." in tok)
        or any(ch.isupper() for ch in tok[1:])
    )
    if not has_struct_marker:
        if len(low) >= 6 and low.endswith("ing"):
            return False
        if len(low) >= 7 and low.endswith(_ENGLISH_PROSE_SUFFIXES):
            return False
    # Reject hyphenated compound if every non-digit piece is a stopword (e.g. "open-source")
    parts = [p for p in re.split(r"[-.]", low) if p]
    if len(parts) >= 2 and all(
        (p in _TOPIC_STOPWORDS or len(p) <= 2 or p.isdigit()) for p in parts
    ):
        # Allow explicit major model-family version drops like "Qwen-4", "DeepSeek-V4", "GPT-5.4"
        has_version_digit = any(_DIGIT_RE.search(p) for p in parts[1:])
        major_family_prefix = parts[0] in {
            "qwen", "deepseek", "llama", "gemma", "claude", "gemini", "gpt", "mistral", "glm",
            "kimi", "minimax", "sam", "yolo", "flux",
        }
        if not (has_version_digit and major_family_prefix):
            return False
    return True


def _is_title_case_line(line: str) -> bool:
    """True when an English headline capitalizes almost every content word (Title Case)."""
    if _CJK_RE.search(line):
        return False
    words = _ASCII_WORD_RE.findall(line)
    if len(words) < 4:
        return False
    cap_cnt = sum(1 for w in words if w[0].isupper())
    return (cap_cnt / len(words)) >= 0.72


def _has_strong_proper_noun_cue(raw: str, line: str, start_in_line: int) -> bool:
    """True if token is structurally branded (digit/hyphen/CamelCase) or capitalized outside
    Title-Case headlines / sentence starts (e.g. mid-sentence prose or Chinese headlines)."""
    tok = raw.strip("-.")
    if not tok:
        return False
    if _DIGIT_RE.search(tok) or "-" in tok or "." in tok or any(ch.isupper() for ch in tok[1:]):
        return True
    if not tok[0].isupper():
        return False
    if _CJK_RE.search(line):
        return True
    if _is_title_case_line(line):
        return False
    # In sentence-case prose or short launch titles (e.g. "Meet Skydive"), mid-line caps are strong
    if start_in_line > 0:
        return True
    return len(_ASCII_WORD_RE.findall(line)) <= 3


def _is_brand_styled(raw: str) -> bool:
    """True if token starts uppercase, is CamelCase, or carries a version digit."""
    tok = raw.strip("-.")
    if not tok:
        return False
    if _DIGIT_RE.search(tok):
        return True
    if tok[0].isupper() and not tok.isupper():
        return True
    if tok.isupper() and len(tok) >= 4:
        return True
    return any(ch.isupper() for ch in tok[1:])


def _entity_strength(ent: CanonicalEntity) -> float:
    m = ent.metrics
    score = 0.0
    if m.get("stars_total", 0.0) >= 300.0:
        score += min(40.0, m["stars_total"] / 250.0)
    if m.get("points", 0.0) >= 60.0:
        score += min(30.0, m["points"] / 15.0)
    if m.get("likes", 0.0) >= 80.0:
        score += min(25.0, m["likes"] / 40.0)
    if m.get("upvotes", 0.0) >= 20.0:
        score += min(25.0, m["upvotes"] / 5.0)
    if ent.is_frontier_source and ent.entity_type == EntityType.ARTICLE:
        score += 45.0
    if Platform.V2EX in ent.platforms and m.get("points", 0.0) >= 25.0:
        score += 12.0
    return score


def _has_strong_cluster_evidence(ents: list[CanonicalEntity]) -> bool:
    for e in ents:
        m = e.metrics
        if m.get("stars_total", 0.0) >= 300.0:
            return True
        if m.get("likes", 0.0) >= 100.0 or m.get("upvotes", 0.0) >= 25.0:
            return True
        if Platform.HACKERNEWS in e.platforms and m.get("points", 0.0) >= 80.0:
            return True
        if Platform.V2EX in e.platforms and m.get("points", 0.0) >= 25.0:
            return True
        if e.is_frontier_source and e.entity_type == EntityType.ARTICLE:
            return True
    return False


def detect_hot_topics(
    entities: list[CanonicalEntity],
    as_of_utc: datetime,
    *,
    max_topics: int = 6,
) -> list[HotTopic]:
    """Detect breaking cross-platform topics and annotate matched entities with ent.hot_topic."""
    if as_of_utc.tzinfo is None:
        as_of_utc = as_of_utc.replace(tzinfo=UTC)

    for ent in entities:
        ent.hot_topic = ""

    recent_cutoff = as_of_utc - timedelta(days=14)
    fresh_cutoff = as_of_utc - timedelta(hours=96)
    active_ents: list[CanonicalEntity] = []
    for ent in entities:
        if ent.is_excluded:
            continue
        ts = ent.event_at_utc or ent.published_at_utc or ent.created_at_utc or ent.activity_at_utc
        if (
            ts.astimezone(UTC) >= recent_cutoff
            or ent.activity_at_utc.astimezone(UTC) >= fresh_cutoff
        ):
            active_ents.append(ent)

    total_active = max(1, len(active_ents))
    # key -> list of (entity, surface_token, is_brand, in_title, strong_proper)
    token_hits: dict[str, list[tuple[CanonicalEntity, str, bool, bool, bool]]] = {}

    for ent in active_ents:
        text = _entity_topic_text(ent)
        title_line, _, desc_line = text.partition("\n")
        seen_in_ent: dict[str, tuple[str, bool, bool, bool]] = {}
        for line_idx, line_str in enumerate((title_line, desc_line)):
            if not line_str:
                continue
            in_title = line_idx == 0
            for m in _TOKEN_RE.finditer(line_str):
                raw = m.group(1).strip("-.")
                cand_tokens: list[str] = []
                if _is_candidate_token(raw):
                    cand_tokens.append(raw)
                # For hyphenated model/product compounds (e.g. "Muse-Glimmer-1.5"), also emit
                # their capitalized non-stopword brand root ("Muse") so HF/HN/Blog converge!
                if "-" in raw:
                    root = raw.split("-", 1)[0].strip(".")
                    if (
                        root
                        and root != raw
                        and root[0].isupper()
                        and _is_candidate_token(root)
                    ):
                        cand_tokens.append(root)
                for tok_raw in cand_tokens:
                    # For plain alphabetic words (no digit/hyphen/CamelCase), ignore deep mentions
                    # past char 140 of description (e.g. long lists of supported model providers).
                    is_plain_word = (
                        not _DIGIT_RE.search(tok_raw)
                        and "-" not in tok_raw
                        and "." not in tok_raw
                        and not any(ch.isupper() for ch in tok_raw[1:])
                    )
                    if not in_title and is_plain_word and m.start() > 140:
                        continue
                    key = tok_raw.lower()
                    is_brand = _is_brand_styled(tok_raw)
                    strong_proper = _has_strong_proper_noun_cue(tok_raw, line_str, m.start())
                    prev = seen_in_ent.get(key)
                    if prev is None:
                        seen_in_ent[key] = (tok_raw, is_brand, in_title, strong_proper)
                    else:
                        p_raw, p_brand, p_title, p_strong = prev
                        best_raw = tok_raw if (is_brand and not p_brand) else p_raw
                        seen_in_ent[key] = (
                            best_raw,
                            p_brand or is_brand,
                            p_title or in_title,
                            p_strong or strong_proper,
                        )
            # Also extract 2-word branded product phrases (e.g. "Gemini Live", "DeepSeek Flash")
            for bm in _BIGRAM_PHRASE_RE.finditer(line_str):
                phrase = re.sub(r"\s+", " ", bm.group(1).strip())
                w1, w2 = phrase.split(" ", 1)
                w1_root = re.split(r"[-.\d]", w1.lower(), maxsplit=1)[0]
                if w1_root not in _MAJOR_BRAND_PREFIXES:
                    continue
                if w2.lower() in _BIGRAM_TAIL_BLOCK or len(w2) < 4:
                    continue
                if not in_title and bm.start() > 180:
                    continue
                bkey = phrase.lower()
                prev = seen_in_ent.get(bkey)
                if prev is None:
                    seen_in_ent[bkey] = (phrase, True, in_title, True)
                else:
                    seen_in_ent[bkey] = (prev[0], True, prev[2] or in_title, True)
        for key, (surf, is_brand, in_title, strong_proper) in seen_in_ent.items():
            token_hits.setdefault(key, []).append((ent, surf, is_brand, in_title, strong_proper))

    candidates: list[tuple[float, HotTopic, set[str]]] = []
    idf_cap = max(15, int(total_active * 0.12))

    for _key, hits in token_hits.items():
        if len(hits) < 3 or len(hits) > idf_cap:
            continue
        brand_hits = sum(1 for _, _, is_brand, _, _ in hits if is_brand)
        title_hits = sum(1 for _, _, _, in_title, _ in hits if in_title)
        strong_proper_hits = sum(1 for _, _, _, _, sp in hits if sp)
        # Require consistent proper-noun casing (>=72%) + genuine non-Title-Case proper-noun cue
        if (
            brand_hits == 0
            or (brand_hits / len(hits)) < 0.72
            or title_hits < 1
            or strong_proper_hits < 1
        ):
            continue

        ents = [h[0] for h in hits]
        # Collapse HF quantization/packaging clones to 1 vote per base model so GGUF spam
        # cannot artificially inflate topic counts
        effective_ents: list[CanonicalEntity] = []
        seen_hf_roots: set[str] = set()
        for e in ents:
            if e.entity_type == EntityType.MODEL:
                leaf = e.title.strip().lower().split("/", 1)[-1]
                is_clone = e.base_model_relation == "quantized" or bool(
                    _HF_PACKAGING_SUFFIX_RE.search(leaf)
                )
                if is_clone:
                    root_key = (
                        e.base_model.strip().lower()
                        if e.base_model
                        else _HF_PACKAGING_SUFFIX_RE.sub("", leaf).strip("-_.")
                    )
                    if root_key in seen_hf_roots:
                        continue
                    seen_hf_roots.add(root_key)
                else:
                    seen_hf_roots.add(e.title.strip().lower())
            effective_ents.append(e)
        if len(effective_ents) < 3:
            continue

        platforms_set: set[str] = set()
        for e in effective_ents:
            for p in e.platforms:
                platforms_set.add(p.value)
        if len(platforms_set) < 2:
            continue

        has_fresh = any(
            (e.event_at_utc or e.published_at_utc or e.created_at_utc or e.activity_at_utc)
            .astimezone(UTC)
            >= fresh_cutoff
            for e in effective_ents
        )
        if not has_fresh:
            continue

        if (
            len(platforms_set) == 2
            and len(effective_ents) < 4
            and not _has_strong_cluster_evidence(effective_ents)
        ):
            continue

        # Canonical display name: prefer capitalized/mixed-case brand form over all-lowercase
        surf_counts = Counter(surf for _, surf, is_brand, _, _ in hits if is_brand)
        cap_counts = Counter(
            surf for _, surf, is_brand, _, _ in hits if is_brand and any(c.isupper() for c in surf)
        )
        canonical_name = (
            cap_counts.most_common(1)[0][0]
            if cap_counts
            else (surf_counts.most_common(1)[0][0] if surf_counts else hits[0][1])
        )

        # Rank cluster by platform convergence + unique entity breadth + engagement strength
        strength_sum = sum(_entity_strength(e) for e in effective_ents)
        rank_score = (
            len(platforms_set) * 35.0
            + min(15, len(effective_ents)) * 5.0
            + min(60.0, strength_sum * 0.6)
            + (6.0 if title_hits >= 2 else 0.0)
        )

        ordered_ents = sorted(
            ents,
            key=lambda e: (-_entity_strength(e), -e.resonance_count, e.entity_id),
        )
        ht = HotTopic(
            topic=canonical_name,
            entity_count=len(ordered_ents),
            platform_count=len(platforms_set),
            platforms=sorted(platforms_set),
            entity_ids=[e.entity_id for e in ordered_ents],
            sample_titles=[e.title[:100] for e in ordered_ents[:3]],
        )
        candidates.append((rank_score, ht, {e.entity_id for e in ordered_ents}))

    candidates.sort(
        key=lambda item: (
            -item[0],
            -item[1].platform_count,
            -item[1].entity_count,
            item[1].topic,
        )
    )

    selected: list[HotTopic] = []
    selected_id_sets: list[set[str]] = []
    for _score, ht, id_set in candidates:
        # Suppress smaller sub-clusters OR redundant versioned family siblings
        # (e.g. "Qwen4" and "Qwen4-35B-A3B")
        ht_low = ht.topic.lower()
        is_subset = False
        for prev_ht, prev_ids in zip(selected, selected_id_sets, strict=True):
            prev_low = prev_ht.topic.lower()
            overlap = len(id_set & prev_ids) / max(1, min(len(id_set), len(prev_ids)))
            is_family_dup = (
                ht_low == prev_low
                or ht_low.startswith(f"{prev_low}-")
                or prev_low.startswith(f"{ht_low}-")
                or ht_low.startswith(f"{prev_low} ")
                or prev_low.startswith(f"{ht_low} ")
            )
            if overlap >= 0.65 or is_family_dup:
                is_subset = True
                break
        if is_subset:
            continue
        selected.append(ht)
        selected_id_sets.append(id_set)
        if len(selected) >= max_topics:
            break

    # Annotate matched entities with their highest-ranked breaking hot topic
    by_id = {e.entity_id: e for e in entities}
    for ht in selected:
        for eid in ht.entity_ids:
            ent = by_id.get(eid)
            if ent is not None and not ent.hot_topic:
                ent.hot_topic = ht.topic

    return selected
