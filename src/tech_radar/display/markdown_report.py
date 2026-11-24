"""Safe GitHub Markdown report renderer with untrusted text/HTML escaping."""

from __future__ import annotations

import html
import re

from tech_radar.models import PublishedEntity, RadarBundle
from tech_radar.process.presenter import sanitize_public_url

_WS_RE = re.compile(r"\s+")


def escape_md_text(text: str) -> str:
    """Escape HTML tags and Markdown link/control syntax in untrusted strings."""
    cleaned = _WS_RE.sub(" ", (text or "").strip())
    escaped = html.escape(cleaned, quote=True)
    for ch in ("\\", "[", "]", "(", ")", "`", "|"):
        escaped = escaped.replace(ch, f"\\{ch}")
    return escaped


def _format_entity_link(ent: PublishedEntity) -> str:
    label = escape_md_text(ent.llm.zh_title if ent.llm and ent.llm.zh_title else ent.title)
    safe_url = sanitize_public_url(ent.url)
    if safe_url is None:
        return f"**{label}**"
    # Escape parentheses inside URL so Markdown link structure cannot break out
    safe_href = safe_url.replace("(", "%28").replace(")", "%29").replace(" ", "%20")
    return f"[{label}]({safe_href})"


def render_markdown_report(bundle: RadarBundle) -> str:
    by_id = {e.entity_id: e for e in bundle.entities}
    domain_labels = {d.key: d.display_name for d in bundle.domains}

    lines: list[str] = [
        f"# TechPulse Radar 技术情报日报 ({bundle.report_date})",
        "",
        f"- **Run ID**: `{bundle.run_id}`",
        f"- **基准时间 (UTC)**: `{bundle.as_of_utc.isoformat()}`",
        f"- **发布状态**: `{bundle.publish_status.value}` — "
        f"{escape_md_text(bundle.publish_reason)}",
        f"- **有效公开信号**: {bundle.stats.get('total_entities', len(bundle.entities))} 条"
        f"（制造与物理AI相关 ≥30 分: {bundle.stats.get('manufacturing_relevant_count', 0)} 条）",
        "",
        "## 高管总览 (Executive Brief)",
        "",
        f"**{escape_md_text(bundle.executive_brief.headline)}**",
        "",
    ]
    for h in bundle.executive_brief.highlights:
        lines.append(f"- {escape_md_text(h)}")
    lines.extend(
        [
            "",
            f"> 制造业与产线聚焦：{escape_md_text(bundle.executive_brief.manufacturing_focus)}",
            "",
        ]
    )

    board_specs = [
        ("latest", "1. 最新技术发布榜 (Latest ≤72h)"),
        ("rising", "2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)"),
        ("hot", "3. 社区高关注榜 (Hot — 已覆盖社区共振)"),
        ("future", "4. 未来前沿技术风向 (Future Frontier)"),
    ]
    for bkey, heading in board_specs:
        lines.extend([f"## {heading}", ""])
        entries = bundle.boards.get(bkey, [])
        if not entries:
            lines.extend(["*本期暂无满足该榜单准入阈值的条目。*", ""])
            continue
        lines.append("| # | 项目 / 信号 | 领域 | 分级 | 指标与依据 |")
        lines.append("|---:|---|---|---|---|")
        for item in entries[:15]:
            ent = by_id.get(item.entity_id)
            if not ent:
                continue
            link_md = _format_entity_link(ent)
            dname = escape_md_text(domain_labels.get(ent.primary_domain, ent.primary_domain))
            tier = escape_md_text(ent.signal_tier.value)
            basis = escape_md_text(f"{item.metric_summary} · {item.basis_badge}")
            lines.append(f"| {item.rank} | {link_md} | {dname} | `{tier}` | {basis} |")
        lines.append("")

    # Manufacturing spotlight
    mfg_items = sorted(
        [e for e in bundle.entities if e.manufacturing_score >= 30],
        key=lambda e: (-e.manufacturing_score, -e.hotness_score, e.entity_id),
    )[:10]
    lines.extend(["## 制造业生产与工业视觉专题 (Manufacturing & Physical AI)", ""])
    if not mfg_items:
        lines.extend(["*本期暂无高相关制造业条目。*", ""])
    else:
        for ent in mfg_items:
            link_md = _format_entity_link(ent)
            summary_src = (
                ent.llm.manufacturing_takeaway
                if ent.llm and ent.llm.manufacturing_takeaway
                else (ent.llm.zh_summary if ent.llm else ent.description[:180])
            )
            lines.append(
                f"- {link_md} (制造相关度 `{ent.manufacturing_score}` · "
                f"分级 `{ent.signal_tier.value}`): {escape_md_text(summary_src)}"
            )
        lines.append("")

    # Source health telemetry
    lines.extend(
        [
            "## 数据源健康度 (Source Telemetry)",
            "",
            "| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |",
            "|---|---|---|---:|---:|---|",
        ]
    )
    for sr in bundle.source_runs:
        lines.append(
            f"| `{escape_md_text(sr.source_name)}` | `{sr.platform.value}` | `{sr.status.value}` "
            f"| {sr.fetched_count} | {sr.duration_ms} | {escape_md_text(sr.message)} |"
        )
    lines.extend(
        [
            "",
            "---",
            "*注：分级（deep_eval / track / watch / horizon）仅反映公开技术信号强度与领域相关性，"
            "不替代企业许可证合规、产线兼容性及安全验收。*",
            "",
        ]
    )
    return "\n".join(lines)
