"""Thin CLI entrypoint for TechPulse Hub (`tech-hub validate / build / new`)."""

from __future__ import annotations

import argparse
import contextlib
import json
import sys
from pathlib import Path

from tech_hub.builder import (
    HubValidationError,
    build_hub,
    format_step_summary,
    scaffold_entry,
    validate_and_compile,
)


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconf = getattr(stream, "reconfigure", None)
        if callable(reconf):
            with contextlib.suppress(Exception):
                reconf(encoding="utf-8", errors="replace")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tech-hub",
        description="TechPulse Hub CLI (Research, Labs & Declarative Pillars)",
    )
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Repository root directory")
    sub = parser.add_subparsers(dest="command", required=True)

    p_val = sub.add_parser("validate", help="Validate frontmatter, hygiene, secrets, and links")
    p_val.add_argument("--strict", action="store_true", help="Treat broken internal refs as errors")
    p_val.add_argument(
        "--include-local",
        action="store_true",
        help="Include gitignored local/ entries (forbidden in CI)",
    )

    p_build = sub.add_parser(
        "build",
        help="Validate and atomically compile site/data/hub/ static JSON ASTs",
    )
    p_build.add_argument("--strict", action="store_true", help="Enable strict validation")
    p_build.add_argument(
        "--include-local",
        action="store_true",
        help="Include gitignored local/ entries for 127.0.0.1 preview (forbidden in CI)",
    )
    p_build.add_argument(
        "--summary-out",
        type=Path,
        default=None,
        help="Optional file path (e.g. $GITHUB_STEP_SUMMARY) to append Markdown summary",
    )

    p_new = sub.add_parser("new", help="Scaffold a new entry for any pillar in config/pillars.yaml")
    p_new.add_argument("pillar", help="Pillar id (e.g. research, labs)")
    p_new.add_argument("slug", help="Lowercase kebab-case slug (e.g. edge-slm-2026)")
    p_new.add_argument("--title", default="", help="Optional initial title")
    p_new.add_argument(
        "--local",
        action="store_true",
        help="Create under gitignored local/<pillar>/ for private work",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.command == "validate":
        report, _, _ = validate_and_compile(
            root,
            include_local=bool(args.include_local),
            strict=bool(args.strict),
        )
        print(
            json.dumps(
                {
                    "ok": report.ok,
                    "pillar_counts": report.pillar_counts,
                    "total_published": report.total_published,
                    "draft_skipped": report.draft_skipped,
                    "local_count": report.local_count,
                    "errors": [e.model_dump() for e in report.errors],
                    "warnings": [w.model_dump() for w in report.warnings],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0 if report.ok else 1

    if args.command == "build":
        try:
            report = build_hub(
                root,
                include_local=bool(args.include_local),
                strict=bool(args.strict),
            )
        except HubValidationError as exc:
            report = exc.report
            if args.summary_out:
                args.summary_out.parent.mkdir(parents=True, exist_ok=True)
                with args.summary_out.open("a", encoding="utf-8") as fh:
                    fh.write(format_step_summary(report))
            print(
                json.dumps(
                    {
                        "ok": False,
                        "errors": [e.model_dump() for e in report.errors],
                        "warnings": [w.model_dump() for w in report.warnings],
                    },
                    ensure_ascii=False,
                    indent=2,
                ),
                file=sys.stderr,
            )
            return 1

        if args.summary_out:
            args.summary_out.parent.mkdir(parents=True, exist_ok=True)
            with args.summary_out.open("a", encoding="utf-8") as fh:
                fh.write(format_step_summary(report))

        print(
            json.dumps(
                {
                    "ok": True,
                    "pillar_counts": report.pillar_counts,
                    "total_published": report.total_published,
                    "draft_skipped": report.draft_skipped,
                    "local_count": report.local_count,
                    "warnings": [w.model_dump() for w in report.warnings],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    if args.command == "new":
        created = scaffold_entry(
            root,
            args.pillar,
            args.slug,
            title=args.title,
            local_only=bool(args.local),
        )
        print(f"Created {created.relative_to(root).as_posix()}")
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
