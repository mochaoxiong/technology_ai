"""Scanner, validator, deterministic atomic builder, and scaffolder for TechPulse Hub."""

from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
from dataclasses import dataclass
from datetime import date as date_cls
from pathlib import Path
from typing import Any

import yaml
from pydantic import ValidationError

from tech_hub.ast_compiler import compile_markdown
from tech_hub.models import (
    HUB_AST_VERSION,
    HUB_SCHEMA_VERSION,
    SLUG_RE,
    BuildReport,
    DomainInfo,
    EntryFrontmatter,
    HubDocument,
    HubIndex,
    HubIndexEntry,
    PillarConfig,
    PillarsRegistry,
    ValidationIssue,
    canonicalize_url,
    is_safe_http_url,
)

MAX_TRACKED_FILE_BYTES = 2 * 1024 * 1024  # 2 MB cap per tracked file in research/ & labs/
MAX_COMPILED_DOC_BYTES = 512 * 1024  # 512 KB cap per compiled JSON AST doc

IGNORED_DIR_NAMES = frozenset(
    {
        ".git",
        ".venv",
        "venv",
        "__pycache__",
        "node_modules",
        ".pytest_cache",
        ".ruff_cache",
        ".mypy_cache",
        "dist",
        "build",
    }
)

FORBIDDEN_BINARY_EXTS = frozenset(
    {
        ".gguf",
        ".safetensors",
        ".onnx",
        ".pt",
        ".pth",
        ".ckpt",
        ".h5",
        ".bin",
        ".parquet",
        ".zip",
        ".7z",
        ".gz",
        ".tar",
        ".exe",
        ".dll",
        ".whl",
    }
)

RUNNABLE_MANIFEST_FILES = frozenset(
    {"pyproject.toml", "package.json", "Cargo.toml", "Dockerfile", "Makefile"}
)

TEXT_SCAN_EXTS = frozenset(
    {".md", ".yaml", ".yml", ".toml", ".json", ".py", ".js", ".ts", ".sh", ".ps1", ".txt"}
)

_SECRET_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    (
        "internal_env_var",
        re.compile(
            r"\b(?:TECH_RADAR_LLM_API_KEY|OPENAI_API_KEY|X_BEARER_TOKEN|REDDIT_CLIENT_SECRET)\b"
        ),
    ),
    ("openai_or_anthropic_key", re.compile(r"\bsk-(?:proj-|ant-)?[A-Za-z0-9_-]{20,}\b")),
    ("github_pat", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_block", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("personal_finance_redline", re.compile(r"\bpersonal_finance\b", re.IGNORECASE)),
]


class HubValidationError(RuntimeError):
    """Raised when strict hub validation fails."""

    def __init__(self, report: BuildReport) -> None:
        self.report = report
        summary = "; ".join(f"[{e.code}] {e.path}: {e.message}" for e in report.errors[:5])
        super().__init__(
            f"TechPulse Hub validation failed ({len(report.errors)} errors): {summary}"
        )


def _env_truthy(name: str) -> bool:
    return os.environ.get(name, "").strip().lower() in {"1", "true", "yes", "on"}


def load_pillars_registry(root: Path) -> PillarsRegistry:
    path = root / "config" / "pillars.yaml"
    if not path.is_file():
        raise FileNotFoundError(f"Missing declarative pillar registry: {path}")
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    return PillarsRegistry.model_validate(raw)


def load_domains_map(root: Path) -> list[DomainInfo]:
    """Read canonical 8-domain metadata from config/domains.yaml (zero tech_radar import)."""
    path = root / "config" / "domains.yaml"
    if not path.is_file():
        raise FileNotFoundError(f"Missing shared domains taxonomy: {path}")
    raw = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    domains_dict = raw.get("domains") or {}
    items: list[DomainInfo] = []
    for key, val in domains_dict.items():
        if not isinstance(val, dict):
            continue
        items.append(
            DomainInfo(
                key=str(key),
                display_name=str(val.get("display_name") or key),
                group=str(val.get("group") or "ai_models"),
                group_label=str(val.get("group_label") or ""),
                icon=str(val.get("icon") or ""),
                description=str(val.get("description") or ""),
                sector_index=int(val.get("sector_index") or 0),
            )
        )
    items.sort(key=lambda d: (d.sector_index, d.key))
    return items


def parse_frontmatter(raw_text: str) -> tuple[dict[str, Any] | None, str]:
    """Parse leading YAML frontmatter fenced by `---` lines."""
    text = raw_text.lstrip("\ufeff").replace("\r\n", "\n").replace("\r", "\n")
    if not text.startswith("---\n"):
        return None, text
    lines = text.split("\n")
    end_idx = -1
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end_idx = i
            break
    if end_idx == -1:
        return None, text
    fm_raw = "\n".join(lines[1:end_idx])
    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")
    parsed = yaml.safe_load(fm_raw)
    if parsed is None:
        return {}, body
    if not isinstance(parsed, dict):
        raise ValueError("Frontmatter must be a YAML mapping")
    return parsed, body


@dataclass
class _DiscoveredEntry:
    pillar: PillarConfig
    slug: str
    entry_file: Path
    entry_dir: Path | None  # None for flat single-file research/<slug>.md
    is_local: bool
    rel_source_path: str


def _discover_pillar_entries(
    root: Path,
    pillar: PillarConfig,
    *,
    is_local: bool,
    issues: list[ValidationIssue],
) -> list[_DiscoveredEntry]:
    base_dir = (root / "local" / pillar.dir) if is_local else (root / pillar.dir)
    if not base_dir.is_dir():
        return []

    found: list[_DiscoveredEntry] = []
    seen_slugs: dict[str, str] = {}

    for child in sorted(base_dir.iterdir(), key=lambda p: p.name.lower()):
        name = child.name
        if name.startswith(".") or name.startswith("_") or name in IGNORED_DIR_NAMES:
            continue
        if name.lower() == "readme.md":
            continue

        rel_child = child.relative_to(root).as_posix()
        if child.is_file():
            if child.suffix.lower() != ".md":
                continue
            if pillar.entry_layout == "dir_readme":
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="INVALID_LAYOUT",
                        path=rel_child,
                        message=(
                            f"Pillar '{pillar.id}' requires directory layout "
                            f"'{pillar.dir}/<slug>/README.md', not a loose Markdown file"
                        ),
                    )
                )
                continue
            slug = child.stem
            if not SLUG_RE.match(slug):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="INVALID_SLUG",
                        path=rel_child,
                        message=(
                            f"Slug '{slug}' must match lowercase kebab-case ^[a-z0-9][a-z0-9-]*$"
                        ),
                    )
                )
                continue
            if slug in seen_slugs:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="DUPLICATE_SLUG",
                        path=rel_child,
                        message=f"Duplicate slug '{slug}' conflicts with {seen_slugs[slug]}",
                    )
                )
                continue
            seen_slugs[slug] = rel_child
            found.append(
                _DiscoveredEntry(
                    pillar=pillar,
                    slug=slug,
                    entry_file=child,
                    entry_dir=None,
                    is_local=is_local,
                    rel_source_path=rel_child,
                )
            )
        elif child.is_dir():
            slug = name
            if not SLUG_RE.match(slug):
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="INVALID_SLUG",
                        path=rel_child,
                        message=(
                            f"Directory slug '{slug}' must match lowercase kebab-case "
                            "^[a-z0-9][a-z0-9-]*$"
                        ),
                    )
                )
                continue
            readme = child / "README.md"
            if not readme.is_file():
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="MISSING_README",
                        path=rel_child,
                        message=f"Directory entry '{rel_child}' is missing required README.md",
                    )
                )
                continue
            rel_readme = readme.relative_to(root).as_posix()
            if slug in seen_slugs:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="DUPLICATE_SLUG",
                        path=rel_readme,
                        message=f"Duplicate slug '{slug}' conflicts with {seen_slugs[slug]}",
                    )
                )
                continue
            seen_slugs[slug] = rel_readme
            found.append(
                _DiscoveredEntry(
                    pillar=pillar,
                    slug=slug,
                    entry_file=readme,
                    entry_dir=child,
                    is_local=is_local,
                    rel_source_path=rel_readme,
                )
            )

    return found


def _has_pep723_script(entry_dir: Path) -> bool:
    for py_file in entry_dir.rglob("*.py"):
        if any(
            part in IGNORED_DIR_NAMES or part.startswith(".")
            for part in py_file.relative_to(entry_dir).parts
        ):
            continue
        try:
            head = py_file.read_text(encoding="utf-8", errors="ignore")[:1500]
        except OSError:
            continue
        if "# /// script" in head:
            return True
    return False


def _has_runnable_manifest(entry_dir: Path | None) -> bool:
    if entry_dir is None or not entry_dir.is_dir():
        return False
    for fname in RUNNABLE_MANIFEST_FILES:
        if (entry_dir / fname).is_file():
            return True
    return _has_pep723_script(entry_dir)


def _scan_tracked_hygiene(
    root: Path,
    entry: _DiscoveredEntry,
    issues: list[ValidationIssue],
) -> None:
    """Enforce HUB-04/HUB-05 hygiene (size cap, binary ban, ipynb, secrets) on tracked files."""
    if entry.is_local:
        return

    files_to_check: list[Path] = []
    if entry.entry_dir is not None:
        for p in sorted(entry.entry_dir.rglob("*")):
            rel_parts = p.relative_to(entry.entry_dir).parts
            if any(part in IGNORED_DIR_NAMES for part in rel_parts):
                continue
            if p.is_file():
                files_to_check.append(p)
    else:
        files_to_check.append(entry.entry_file)

    for fpath in files_to_check:
        rel_str = fpath.relative_to(root).as_posix()
        fname = fpath.name

        if fname == ".env" or (fname.startswith(".env.") and fname != ".env.example"):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="SECRET_ENV_FILE",
                    path=rel_str,
                    message=(
                        "Committed .env file is strictly forbidden inside tracked pillar dirs"
                    ),
                )
            )
            continue

        ext = fpath.suffix.lower()
        if ext in FORBIDDEN_BINARY_EXTS:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="FORBIDDEN_BINARY",
                    path=rel_str,
                    message=(
                        f"Heavy binary/weight/archive extension '{ext}' "
                        "is forbidden in Git (HUB-04)"
                    ),
                )
            )
            continue

        try:
            fsize = fpath.stat().st_size
        except OSError:
            continue
        if fsize > MAX_TRACKED_FILE_BYTES:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="FILE_TOO_LARGE",
                    path=rel_str,
                    message=(
                        f"File size {fsize:,} bytes exceeds 2 MB Git hygiene limit "
                        f"({MAX_TRACKED_FILE_BYTES:,} bytes)"
                    ),
                )
            )
            continue

        if ext == ".ipynb":
            try:
                nb = json.loads(fpath.read_text(encoding="utf-8"))
                cells = nb.get("cells") if isinstance(nb, dict) else []
                dirty_cells = [
                    idx
                    for idx, c in enumerate(cells or [])
                    if isinstance(c, dict) and c.get("outputs")
                ]
                if dirty_cells:
                    issues.append(
                        ValidationIssue(
                            severity="error",
                            code="UNSTRIPPED_IPYNB",
                            path=rel_str,
                            message=(
                                f"Notebook has non-empty outputs (cells {dirty_cells[:5]}); "
                                "clear outputs or use PEP 723 .py / Marimo script (HUB-04)"
                            ),
                        )
                    )
            except (OSError, json.JSONDecodeError) as exc:
                issues.append(
                    ValidationIssue(
                        severity="error",
                        code="INVALID_IPYNB",
                        path=rel_str,
                        message=f"Could not parse notebook JSON: {exc}",
                    )
                )
            continue

        if ext in TEXT_SCAN_EXTS:
            try:
                content = fpath.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            for rule_name, pattern in _SECRET_PATTERNS:
                if pattern.search(content):
                    issues.append(
                        ValidationIssue(
                            severity="error",
                            code="SECRET_OR_PRIVACY_LEAK",
                            path=rel_str,
                            message=(
                                f"Matched forbidden secret/privacy pattern '{rule_name}' in public "
                                "tracked file (INV-11 / HUB-05)"
                            ),
                        )
                    )


def _format_card_meta(pillar: PillarConfig, fm: EntryFrontmatter) -> dict[str, str]:
    extra_dump = fm.model_dump()
    out: dict[str, str] = {}
    for spec in pillar.card_fields:
        val = extra_dump.get(spec.key)
        if val is None:
            continue
        if isinstance(val, list):
            joined = " · ".join(str(x).strip() for x in val if str(x).strip())
            if joined:
                out[spec.key] = joined
        else:
            sval = str(val).strip()
            if sval:
                out[spec.key] = sval
    return out


def validate_and_compile(
    root: Path,
    *,
    include_local: bool = False,
    strict: bool = True,
) -> tuple[BuildReport, HubIndex, dict[str, HubDocument]]:
    """Validate all pillars, compile Markdown to safe JSON ASTs, and return in-memory artifacts."""
    if include_local and (_env_truthy("CI") or _env_truthy("GITHUB_ACTIONS")):
        raise RuntimeError(
            "Refusing --include-local in CI/GitHub Actions environment (INV-16 / HUB-05)"
        )

    registry = load_pillars_registry(root)
    domains = load_domains_map(root)
    valid_domain_keys = {d.key for d in domains}

    issues: list[ValidationIssue] = []
    discovered: list[_DiscoveredEntry] = []

    for pillar in registry.pillars:
        discovered.extend(_discover_pillar_entries(root, pillar, is_local=False, issues=issues))
        if include_local:
            discovered.extend(_discover_pillar_entries(root, pillar, is_local=True, issues=issues))

    entries_by_id: dict[str, HubIndexEntry] = {}
    docs_by_id: dict[str, HubDocument] = {}
    pillar_counts: dict[str, int] = {p.id: 0 for p in registry.pillars}
    draft_skipped = 0
    local_count = 0

    for item in discovered:
        entry_id = f"{item.pillar.id}/{item.slug}"
        if entry_id in entries_by_id:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="DUPLICATE_ENTRY_ID",
                    path=item.rel_source_path,
                    message=f"Entry id '{entry_id}' duplicates an existing public or local entry",
                )
            )
            continue

        _scan_tracked_hygiene(root, item, issues)

        try:
            raw_text = item.entry_file.read_text(encoding="utf-8")
        except OSError as exc:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="READ_ERROR",
                    path=item.rel_source_path,
                    message=f"Unable to read file: {exc}",
                )
            )
            continue

        try:
            fm_dict, body_md = parse_frontmatter(raw_text)
        except Exception as exc:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_FRONTMATTER",
                    path=item.rel_source_path,
                    message=f"Invalid YAML frontmatter: {exc}",
                )
            )
            continue

        if fm_dict is None:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="MISSING_FRONTMATTER",
                    path=item.rel_source_path,
                    message="Missing leading YAML frontmatter fenced by `---` (HUB-02)",
                )
            )
            continue

        try:
            fm = EntryFrontmatter.model_validate(fm_dict)
        except ValidationError as exc:
            err_msg = "; ".join(
                f"{'.'.join(str(x) for x in e['loc'])}: {e['msg']}" for e in exc.errors()
            )
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="SCHEMA_VALIDATION_ERROR",
                    path=item.rel_source_path,
                    message=err_msg,
                )
            )
            continue

        # Public/Private hard wall (INV-16 / HUB-05)
        if not item.is_local and fm.visibility != "public":
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="PRIVATE_IN_TRACKED_DIR",
                    path=item.rel_source_path,
                    message=(
                        f"visibility='{fm.visibility}' is forbidden in Git-tracked directory; "
                        f"move private entries to gitignored 'local/{item.pillar.dir}/' (HUB-05)"
                    ),
                )
            )
            continue

        # Domain taxonomy check against shared config/domains.yaml
        bad_domains = [d for d in fm.domains if d not in valid_domain_keys]
        if bad_domains:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="INVALID_DOMAIN",
                    path=item.rel_source_path,
                    message=(
                        f"Unknown domain key(s) {bad_domains}; allowed keys: "
                        f"{sorted(valid_domain_keys)}"
                    ),
                )
            )
            continue

        # External URL validation
        bad_urls = [u for u in fm.related_urls if not is_safe_http_url(u)]
        if bad_urls:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="UNSAFE_RELATED_URL",
                    path=item.rel_source_path,
                    message=f"related_urls must use http:// or https:// (bad: {bad_urls})",
                )
            )
            continue

        # Lab runnable manifest check (HUB-04)
        has_manifest = _has_runnable_manifest(item.entry_dir)
        if item.pillar.require_runnable and not (has_manifest or fm.run_cmd.strip()):
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="MISSING_RUNNABLE_SPEC",
                    path=item.rel_source_path,
                    message=(
                        f"Pillar '{item.pillar.id}' requires an isolated manifest "
                        "(pyproject.toml, PEP 723 # /// script, package.json, Cargo.toml, "
                        "Dockerfile, Makefile) or frontmatter run_cmd (HUB-04)"
                    ),
                )
            )
            continue

        if fm.status == "draft":
            draft_skipped += 1
            continue

        compiled = compile_markdown(body_md, strip_first_h1=True)
        resolved_title = fm.title.strip() or compiled.first_h1.strip()
        if not resolved_title:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="MISSING_TITLE",
                    path=item.rel_source_path,
                    message=(
                        "Provide 'title' in frontmatter or a leading '# H1' heading in Markdown"
                    ),
                )
            )
            continue

        card_meta = _format_card_meta(item.pillar, fm)
        canonical_urls = [cu for cu in (canonicalize_url(u) for u in fm.related_urls) if cu]

        # Build deterministic document payload first to compute exact content hash
        doc_stub = HubDocument(
            schema_version=HUB_SCHEMA_VERSION,
            ast_version=HUB_AST_VERSION,
            id=entry_id,
            pillar=item.pillar.id,
            slug=item.slug,
            title=resolved_title,
            summary=fm.summary,
            date=fm.date,
            updated=fm.updated,
            status=fm.status,
            domains=fm.domains,
            tags=fm.tags,
            authors=fm.authors,
            card_meta=card_meta,
            run_cmd=fm.run_cmd.strip(),
            related_entries=fm.related_entries,
            related_urls=fm.related_urls,
            reading_minutes=compiled.reading_minutes,
            source_path=item.rel_source_path,
            content_hash="",
            is_local=item.is_local,
            toc=compiled.toc,
            blocks=compiled.blocks,
        )
        doc_bytes_no_hash = doc_stub.model_dump_json().encode("utf-8")
        content_hash = hashlib.sha256(doc_bytes_no_hash).hexdigest()[:8]
        doc = doc_stub.model_copy(update={"content_hash": content_hash})
        doc_bytes = doc.model_dump_json().encode("utf-8")
        if len(doc_bytes) > MAX_COMPILED_DOC_BYTES:
            issues.append(
                ValidationIssue(
                    severity="error",
                    code="COMPILED_DOC_TOO_LARGE",
                    path=item.rel_source_path,
                    message=(
                        f"Compiled AST JSON size {len(doc_bytes):,} bytes exceeds "
                        f"{MAX_COMPILED_DOC_BYTES:,} byte cap (INV-17)"
                    ),
                )
            )
            continue

        idx_entry = HubIndexEntry(
            id=entry_id,
            pillar=item.pillar.id,
            slug=item.slug,
            title=resolved_title,
            summary=fm.summary,
            date=fm.date,
            updated=fm.updated,
            status=fm.status,
            domains=fm.domains,
            tags=fm.tags,
            authors=fm.authors,
            headings=compiled.headings[:25],
            card_meta=card_meta,
            run_cmd=fm.run_cmd.strip(),
            has_runnable_manifest=has_manifest,
            related_entries=fm.related_entries,
            related_urls=fm.related_urls,
            canonical_related_urls=canonical_urls,
            reading_minutes=compiled.reading_minutes,
            doc_path=f"data/hub/docs/{item.pillar.id}/{item.slug}.json",
            content_hash=content_hash,
            source_path=item.rel_source_path,
            is_local=item.is_local,
        )
        entries_by_id[entry_id] = idx_entry
        docs_by_id[entry_id] = doc
        pillar_counts[item.pillar.id] = pillar_counts.get(item.pillar.id, 0) + 1
        if item.is_local:
            local_count += 1

    # Verify cross-pillar internal related_entries integrity (0 broken internal links)
    for _eid, entry in entries_by_id.items():
        for ref in entry.related_entries:
            if ref not in entries_by_id:
                issues.append(
                    ValidationIssue(
                        severity="error" if strict else "warning",
                        code="BROKEN_RELATED_ENTRY",
                        path=entry.source_path,
                        message=(
                            f"related_entries target '{ref}' does not exist "
                            "among published entries"
                        ),
                    )
                )

    sorted_entries = sorted(
        entries_by_id.values(),
        key=lambda e: (e.date, e.updated or e.date, e.pillar, e.slug),
        reverse=True,
    )
    index = HubIndex(
        schema_version=HUB_SCHEMA_VERSION,
        ast_version=HUB_AST_VERSION,
        pillars=registry.pillars,
        domains=domains,
        entries=sorted_entries,
    )

    errors = [i for i in issues if i.severity == "error"]
    warnings = [i for i in issues if i.severity == "warning"]
    report = BuildReport(
        ok=len(errors) == 0,
        strict=strict,
        include_local=include_local,
        pillar_counts=pillar_counts,
        total_published=len(sorted_entries),
        draft_skipped=draft_skipped,
        local_count=local_count,
        errors=errors,
        warnings=warnings,
        entries=sorted_entries,
    )
    return report, index, docs_by_id


def build_hub(
    root: Path,
    *,
    include_local: bool = False,
    strict: bool = True,
) -> BuildReport:
    """Validate and atomically rebuild site/data/hub/ cleanly (zero stale orphan docs)."""
    report, index, docs_by_id = validate_and_compile(
        root, include_local=include_local, strict=strict
    )
    if not report.ok:
        raise HubValidationError(report)

    site_data = root / "site" / "data"
    site_data.mkdir(parents=True, exist_ok=True)
    target_dir = site_data / "hub"
    staging_dir = site_data / ".staging_hub"
    backup_dir = site_data / ".backup_hub"

    if staging_dir.exists():
        shutil.rmtree(staging_dir)
    if backup_dir.exists():
        shutil.rmtree(backup_dir)

    staging_dir.mkdir(parents=True, exist_ok=True)
    try:
        (staging_dir / "docs").mkdir(parents=True, exist_ok=True)
        index_json = index.model_dump_json(indent=2) + "\n"
        (staging_dir / "index.json").write_text(index_json, encoding="utf-8")
        # Round-trip verify index
        HubIndex.model_validate_json((staging_dir / "index.json").read_text(encoding="utf-8"))

        for entry_id in sorted(docs_by_id):
            doc = docs_by_id[entry_id]
            doc_file = staging_dir / "docs" / doc.pillar / f"{doc.slug}.json"
            doc_file.parent.mkdir(parents=True, exist_ok=True)
            doc_json = doc.model_dump_json(indent=2) + "\n"
            doc_file.write_text(doc_json, encoding="utf-8")
            HubDocument.model_validate_json(doc_file.read_text(encoding="utf-8"))

        # Atomic swap (cleanly removes deleted/renamed entries)
        if target_dir.exists():
            target_dir.rename(backup_dir)
        staging_dir.rename(target_dir)
        if backup_dir.exists():
            shutil.rmtree(backup_dir, ignore_errors=True)
    except Exception:
        if staging_dir.exists():
            shutil.rmtree(staging_dir, ignore_errors=True)
        if backup_dir.exists() and not target_dir.exists():
            backup_dir.rename(target_dir)
        raise

    return report


def scaffold_entry(
    root: Path,
    pillar_id: str,
    slug: str,
    *,
    title: str = "",
    local_only: bool = False,
) -> Path:
    """Create a starter Research or Lab entry following HUB-01/HUB-02 conventions."""
    norm_slug = slug.strip().lower()
    if not SLUG_RE.match(norm_slug):
        raise ValueError(f"Invalid slug '{slug}': must match ^[a-z0-9][a-z0-9-]*$")

    registry = load_pillars_registry(root)
    pillar = next((p for p in registry.pillars if p.id == pillar_id), None)
    if pillar is None:
        valid = [p.id for p in registry.pillars]
        raise ValueError(f"Unknown pillar '{pillar_id}'; configured pillars: {valid}")

    base = (root / "local" / pillar.dir) if local_only else (root / pillar.dir)
    base.mkdir(parents=True, exist_ok=True)
    today = date_cls.today().isoformat()
    display_title = title.strip() or norm_slug.replace("-", " ").title()

    if pillar.entry_layout == "dir_readme":
        entry_dir = base / norm_slug
        if entry_dir.exists():
            raise FileExistsError(f"Entry directory already exists: {entry_dir}")
        entry_dir.mkdir(parents=True)
        readme = entry_dir / "README.md"
        readme.write_text(
            f"""---
title: "{display_title}"
summary: "用一句话说明实验目标、测试的开源库与核心实测结论。"
domains:
  - ai_agent
date: "{today}"
status: draft
maturity: "POC 验证中"
stack:
  - Python 3.12
  - uv (PEP 723)
run_cmd: "uv run {pillar.dir}/{norm_slug}/run.py"
tags:
  - benchmark
---

# {display_title}

## 1. 实验目标与测试环境

- **目标库与版本**：
- **硬件/系统**：

## 2. 一键复现命令

```bash
uv run {pillar.dir}/{norm_slug}/run.py
```

## 3. 实测数据与对比结果

| 指标 | 基线方案 | 候选方案 | 说明 |
| :--- | ---: | ---: | :--- |
| 延迟 / 吞吐 | -- | -- | -- |

## 4. 踩坑记录与结论

- 
""",
            encoding="utf-8",
        )
        script_file = entry_dir / "run.py"
        script_file.write_text(
            """# /// script
# requires-python = ">=3.12"
# dependencies = []
# ///
\"\"\"Self-contained PEP 723 experiment script (isolated from root uv.lock).\"\"\"

from __future__ import annotations


def main() -> None:
    print("Replace with your reproducible experiment.")


if __name__ == "__main__":
    main()
""",
            encoding="utf-8",
        )
        return readme

    target_md = base / f"{norm_slug}.md"
    if target_md.exists():
        raise FileExistsError(f"Entry file already exists: {target_md}")
    target_md.write_text(
        f"""---
title: "{display_title}"
summary: "用一句话写清核心调研问题、横向对比范围与最终推荐结论。"
domains:
  - ai_agent
date: "{today}"
status: draft
verdict: "推荐主选方案"
confidence: "高置信度（多源实证）"
tags:
  - survey
---

# {display_title}

## 1. 核心问题与硬约束

- **真实问题**：
- **硬约束与不做清单**：

## 2. 候选路线与横向对比

| 维度 | 方案 A | 方案 B | 未来观察项 |
| :--- | :--- | :--- | :--- |
| 底层机制 | -- | -- | -- |
| 工程成本 | -- | -- | -- |
| 风险与反例 | -- | -- | -- |

## 3. 最终选型结论与推翻条件

- **首选方案**：
- **推翻条件**：

## 4. 一手参考来源

- [来源名称](https://example.com)
""",
        encoding="utf-8",
    )
    return target_md


def format_step_summary(report: BuildReport) -> str:
    """Render concise Markdown summary suitable for GitHub Actions $GITHUB_STEP_SUMMARY."""
    lines = [
        "## TechPulse Hub Validation & Build Summary",
        "",
        f"- **Status**: {'PASS' if report.ok else 'FAIL'}",
        f"- **Published Entries**: {report.total_published} "
        f"(Drafts skipped: {report.draft_skipped})",
        "",
        "| Pillar | Published Count |",
        "| :--- | ---: |",
    ]
    for pid, cnt in report.pillar_counts.items():
        lines.append(f"| `{pid}` | {cnt} |")
    if report.entries:
        lines.extend(
            [
                "",
                "| ID | Title | Date | Domains | Hash |",
                "| :--- | :--- | :--- | :--- | :--- |",
            ]
        )
        for e in report.entries[:30]:
            doms = ", ".join(e.domains)
            lines.append(f"| `{e.id}` | {e.title} | {e.date} | {doms} | `{e.content_hash}` |")
    if report.errors:
        lines.extend(["", "### Errors"])
        for err in report.errors:
            lines.append(f"- **[{err.code}]** `{err.path}`: {err.message}")
    return "\n".join(lines) + "\n"
