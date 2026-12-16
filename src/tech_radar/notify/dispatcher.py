"""Post-publish webhook dispatcher with at-most-once best-effort SQLite log."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from tech_radar.adapters.http_fetch import sanitize_error_text
from tech_radar.adapters.webhook_client import WebhookClient
from tech_radar.models import BoardEntry, PublishedEntity, RadarBundle
from tech_radar.storage.sqlite_store import SqliteStore


@dataclass(frozen=True)
class NotifyOutcome:
    status: str  # skipped | sent | failed
    message: str


def _short_text(text: str, max_chars: int) -> str:
    clean = " ".join((text or "").split()).strip()
    if len(clean) <= max_chars:
        return clean
    return clean[: max(1, max_chars - 1)].rstrip() + "…"


def _trim_utf8_lines(lines: list[str], max_bytes: int) -> str:
    out: list[str] = []
    used = 0
    for line in lines:
        chunk = line + "\n"
        cbytes = len(chunk.encode("utf-8"))
        if used + cbytes > max_bytes:
            break
        out.append(line)
        used += cbytes
    return "\n".join(out).strip()


def build_notification_digest(bundle: RadarBundle, dashboard_url: str | None = None) -> str:
    """Build a compact (<2600 UTF-8 bytes) Chinese morning briefing for IM webhooks."""
    ent_map: dict[str, PublishedEntity] = {e.entity_id: e for e in bundle.entities}
    total = bundle.stats.get("total_entities", len(bundle.entities))
    res_cnt = sum(1 for e in bundle.entities if e.resonance_count >= 2)
    lines: list[str] = [
        f"📡 **TechPulse Radar {bundle.report_date} 技术情报早报**"
        f"（信号 {total} 条 · 跨源共振 {res_cnt} 条）",
        "",
    ]

    def _label(ent: PublishedEntity) -> str:
        if ent.llm and ent.llm.zh_title:
            return ent.llm.zh_title
        if ent.entity_type.value in {"paper", "article", "discussion"} and ent.zh_title:
            return ent.zh_title
        return ent.title

    def _append_board_top(header: str, entries: list[BoardEntry], top_n: int) -> None:
        picked = [be for be in entries[:top_n] if be.entity_id in ent_map]
        if not picked:
            return
        lines.append(header)
        for be in picked:
            ent = ent_map[be.entity_id]
            name = _short_text(_label(ent), 46)
            ov = _short_text(ent.zh_overview or ent.overview or ent.description, 52)
            metric = _short_text(be.basis_badge or be.metric_summary, 30)
            link_part = f"[{name}]({ent.url})" if ent.url else f"**{name}**"
            suffix = f"：{ov}" if ov else ""
            lines.append(f"- #{be.rank} {link_part}（{metric}）{suffix}")
        lines.append("")

    _append_board_top("🚀 **增长最快 Top 3**", bundle.boards.get("rising", []), 3)
    _append_board_top("🔥 **社区最火 Top 3**", bundle.boards.get("hot", []), 3)

    mfg_cands = [
        e
        for e in bundle.entities
        if e.manufacturing_score >= 30
        or e.primary_domain in {"manufacturing_physical_ai", "edge_inference", "multimodal_vision"}
    ]
    mfg_cands.sort(
        key=lambda e: (-e.manufacturing_score, -e.hotness_score, -e.resonance_count, e.entity_id)
    )
    if mfg_cands:
        lines.append("🏭 **工业制造 / 端侧物理 AI 重点**")
        for ent in mfg_cands[:3]:
            name = _short_text(_label(ent), 46)
            note = _short_text(ent.zh_overview or ent.engineering_takeaway or ent.description, 60)
            link_part = f"[{name}]({ent.url})" if ent.url else f"**{name}**"
            lines.append(f"- {link_part}（制造 {ent.manufacturing_score}）：{note}")
        lines.append("")

    _append_board_top("🔮 **未来前沿 Top 2**", bundle.boards.get("future", []), 2)

    clean_url = (dashboard_url or "").strip()
    if clean_url.startswith(("http://", "https://")):
        lines.append(f"🔗 完整榜单与趋势雷达：{clean_url}")

    return _trim_utf8_lines(lines, 2550)


def dispatch_notifications(
    *,
    store: SqliteStore,
    client: WebhookClient,
    channel: str,
    bundle: RadarBundle,
    report_md: str,
    now_utc: datetime,
    dashboard_url: str | None = None,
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
    digest_md = build_notification_digest(bundle, dashboard_url=dashboard_url) or report_md[:2500]
    summary = {
        "run_id": bundle.run_id,
        "report_date": bundle.report_date,
        "publish_status": bundle.publish_status.value,
        "total_entities": bundle.stats.get("total_entities", len(bundle.entities)),
        "headline": bundle.executive_brief.headline,
        "dashboard_url": dashboard_url or "",
    }
    try:
        client.send(title, digest_md, summary)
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
    return NotifyOutcome(status="sent", message=f"Sent via {getattr(client, 'channel', channel)}")
