"""Post-publish webhook dispatcher with at-most-once best-effort SQLite log."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from tech_radar.adapters.http_fetch import sanitize_error_text
from tech_radar.adapters.webhook_client import WebhookClient
from tech_radar.models import RadarBundle
from tech_radar.storage.sqlite_store import SqliteStore


@dataclass(frozen=True)
class NotifyOutcome:
    status: str  # skipped | sent | failed
    message: str


def dispatch_notifications(
    *,
    store: SqliteStore,
    client: WebhookClient,
    channel: str,
    bundle: RadarBundle,
    report_md: str,
    now_utc: datetime,
    force_retry: bool = False,
) -> NotifyOutcome:
    """Send post-publish notification once per (run_id, channel); never raises to caller."""
    existing = store.get_notification_status(bundle.run_id, channel)
    if existing == "sent":
        return NotifyOutcome(status="skipped", message="Already sent for this run_id")
    if existing == "sending":
        return NotifyOutcome(status="skipped", message="Send already recorded as in-flight")
    if existing == "failed" and not force_retry:
        return NotifyOutcome(
            status="skipped",
            message="Previous attempt failed; pass force_retry to retry",
        )

    store.set_notification_status(
        run_id=bundle.run_id,
        channel=channel,
        status="sending",
        updated_at_utc=now_utc,
    )

    title = f"TechPulse Radar {bundle.report_date} ({bundle.publish_status.value})"
    summary = {
        "run_id": bundle.run_id,
        "report_date": bundle.report_date,
        "publish_status": bundle.publish_status.value,
        "total_entities": bundle.stats.get("total_entities", len(bundle.entities)),
        "headline": bundle.executive_brief.headline,
    }
    try:
        client.send(title, report_md[:3500], summary)
    except Exception as exc:
        err = sanitize_error_text(exc)
        store.set_notification_status(
            run_id=bundle.run_id,
            channel=channel,
            status="failed",
            updated_at_utc=now_utc,
            error_summary=err,
        )
        return NotifyOutcome(status="failed", message=err)

    store.set_notification_status(
        run_id=bundle.run_id,
        channel=channel,
        status="sent",
        updated_at_utc=now_utc,
    )
    return NotifyOutcome(status="sent", message=f"Sent via {channel}")
