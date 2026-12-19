"""Thin CLI entry point for TechPulse Radar."""

from __future__ import annotations

import argparse
import contextlib
import json
import sys
from datetime import UTC, datetime
from pathlib import Path

from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.adapters.webhook_client import WebhookClient, infer_webhook_channel
from tech_radar.config import load_app_config
from tech_radar.display.release_builder import load_manifest, rollback_release
from tech_radar.display.server import create_preview_server
from tech_radar.models import RadarBundle
from tech_radar.notify.dispatcher import build_notification_digest, dispatch_notifications
from tech_radar.pipeline import (
    PipelinePaths,
    _run_collectors_concurrent,
    build_default_collectors,
    run_pipeline,
)
from tech_radar.storage.locks import ProcessFileLock
from tech_radar.storage.sqlite_store import SqliteStore


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        reconf = getattr(stream, "reconfigure", None)
        if callable(reconf):
            with contextlib.suppress(Exception):
                reconf(encoding="utf-8", errors="replace")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="tech-radar", description="TechPulse Radar CLI")
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Workspace root directory")
    sub = parser.add_subparsers(dest="command", required=True)

    p_run = sub.add_parser("run", help="Run full ingest -> process -> release pipeline")
    p_run.add_argument("--no-llm", action="store_true", help="Disable LLM presentation enrichment")
    p_run.add_argument(
        "--no-deep-enrich",
        action="store_true",
        help="Disable Stage 2.5 README / Model Card / Article deep content fetching",
    )
    p_run.add_argument(
        "--no-translate",
        action="store_true",
        help="Disable automatic Chinese translation fallback for English excerpts",
    )
    p_run.add_argument("--no-notify", action="store_true", help="Disable post-publish webhook")
    p_run.add_argument(
        "--checkpoint-in", type=Path, default=None, help="Optional checkpoint JSON to hydrate"
    )
    p_run.add_argument(
        "--checkpoint-out", type=Path, default=None, help="Optional checkpoint JSON output"
    )
    p_run.add_argument("--run-id", type=str, default=None, help="Override run_id")

    sub.add_parser("ingest", help="Run ingest collectors only and print source health JSON")

    p_proc = sub.add_parser("process", help="Alias for local processing without remote notify")
    p_proc.add_argument("--no-llm", action="store_true")

    p_serve = sub.add_parser("serve", help="Serve site/ locally on 127.0.0.1")
    p_serve.add_argument("--port", type=int, default=8787)
    p_serve.add_argument(
        "--base-path", type=str, default="", help="Optional subpath e.g. /technology_ai"
    )

    sub.add_parser("status", help="Show latest published manifest & recent source run status")

    p_rb = sub.add_parser("rollback", help="Switch manifest.json pointer back to a prior run_id")
    p_rb.add_argument("--run-id", required=True, help="Target release run_id to activate")

    p_nt = sub.add_parser(
        "notify-test",
        help="Preview or send a post-publish morning brief using the latest release",
    )
    p_nt.add_argument(
        "--dry-run", action="store_true", help="Print formatted brief without sending"
    )
    p_nt.add_argument("--url", type=str, default=None, help="Optional Webhook URL override")

    return parser


def main(argv: list[str] | None = None) -> int:
    _configure_stdio()
    parser = build_parser()
    args = parser.parse_args(argv)
    root: Path = args.root.resolve()
    paths = PipelinePaths.from_root(root)
    cfg = load_app_config(root / "config")

    if args.command == "run":
        outcome = run_pipeline(
            cfg=cfg,
            paths=paths,
            run_id=args.run_id,
            enable_llm=not args.no_llm,
            enable_deep_enrich=not args.no_deep_enrich,
            enable_translate=not args.no_translate,
            enable_notify=not args.no_notify,
            checkpoint_in=args.checkpoint_in,
            checkpoint_out=args.checkpoint_out,
        )
        print(
            json.dumps(
                {
                    "run_id": outcome.run_id,
                    "publish_status": outcome.publish_status.value,
                    "publish_reason": outcome.publish_reason,
                    "report_date": outcome.report_date,
                    "entity_count": outcome.entity_count,
                    "manifest_switched": outcome.manifest_switched,
                    "checkpoint_bytes": outcome.checkpoint_bytes,
                    "notify_status": outcome.notify_status,
                    "audit_warnings": outcome.audit_warnings,
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return outcome.exit_code

    if args.command == "ingest":
        now_utc = datetime.now(UTC)
        with PublicFetchClient(
            allow_proxy_env=cfg.secrets.allow_proxy_env,
            github_token=cfg.secrets.github_token,
        ) as fetcher:
            results = _run_collectors_concurrent(build_default_collectors(cfg, fetcher), now_utc)
        summary = [
            {
                "source_name": r.source_name,
                "platform": r.platform.value,
                "status": r.status.value,
                "records": len(r.records),
                "duration_ms": r.duration_ms,
                "message": r.message,
            }
            for r in results
        ]
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        return 0

    if args.command == "process":
        outcome = run_pipeline(
            cfg=cfg,
            paths=paths,
            enable_llm=not args.no_llm,
            enable_notify=False,
        )
        print(outcome.publish_reason)
        return outcome.exit_code

    if args.command == "serve":
        srv = create_preview_server(paths.site_dir, port=args.port, base_path=args.base_path)
        prefix = "/" + args.base_path.strip("/") + "/" if args.base_path else "/"
        print(f"Serving {paths.site_dir} at http://127.0.0.1:{args.port}{prefix} (Ctrl+C to stop)")
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            pass
        finally:
            srv.server_close()
        return 0

    if args.command == "status":
        manifest = load_manifest(paths.site_dir)
        with SqliteStore(paths.data_dir / "radar.db") as store:
            runs = store.get_latest_source_runs()
        out = {
            "current_run_id": manifest.current_run_id if manifest else None,
            "releases_count": len(manifest.releases) if manifest else 0,
            "latest_source_runs": runs,
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if args.command == "rollback":
        with ProcessFileLock(paths.data_dir / ".radar.lock"):
            updated = rollback_release(paths.site_dir, args.run_id, now_utc=datetime.now(UTC))
        print(f"Rolled back manifest.json pointer to run_id={updated.current_run_id}")
        return 0

    if args.command == "notify-test":
        manifest = load_manifest(paths.site_dir)
        if manifest is None or not manifest.releases:
            print("No published release found under site/data/manifest.json", file=sys.stderr)
            return 1
        entry = manifest.releases[0]
        bundle_file = (paths.site_dir / entry.bundle_path).resolve()
        bundle = RadarBundle.model_validate_json(bundle_file.read_text(encoding="utf-8"))
        dashboard_url = cfg.secrets.public_url or "http://127.0.0.1:8787/"
        digest = build_notification_digest(bundle, dashboard_url=dashboard_url)
        target_url = (args.url or cfg.secrets.webhook_url or "").strip()
        channel = (
            infer_webhook_channel(target_url, cfg.secrets.webhook_channel)
            if target_url
            else "dry_run"
        )
        if args.dry_run or not target_url:
            print(
                json.dumps(
                    {
                        "mode": "dry_run",
                        "run_id": bundle.run_id,
                        "channel": channel,
                        "utf8_bytes": len(digest.encode("utf-8")),
                        "dashboard_url": dashboard_url,
                        "digest": digest,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
            )
            return 0 if args.dry_run else 2
        client = WebhookClient(
            webhook_url=target_url,
            channel=cfg.secrets.webhook_channel,
            allowed_hosts=cfg.secrets.webhook_allowed_hosts,
            allow_proxy_env=cfg.secrets.allow_proxy_env,
        )
        with SqliteStore(paths.data_dir / "radar.db") as store:
            outcome = dispatch_notifications(
                store=store,
                client=client,
                channel=client.channel,
                bundle=bundle,
                report_md=digest,
                now_utc=datetime.now(UTC),
                dashboard_url=dashboard_url,
                force_retry=True,
            )
        print(
            json.dumps(
                {
                    "run_id": bundle.run_id,
                    "channel": client.channel,
                    "status": outcome.status,
                    "message": outcome.message,
                    "utf8_bytes": len(digest.encode("utf-8")),
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0 if outcome.status == "sent" else 1

    return 1


if __name__ == "__main__":
    raise SystemExit(main())
