"""Safe GitHub Markdown report renderer with per-item core & characteristics paragraphs."""

from __future__ import annotations

import html
import re

from tech_radar.models import EntityType, PublishedEntity, RadarBundle
from tech_radar.process.presenter import sanitize_public_url

_WS_RE = re.compile(r"\s+")

_ENTITY_TYPE_LABELS = {
    EntityType.REPO: "开源项目",
    EntityType.PAPER: "研究论文",
    EntityType.MODEL: "开源模型",
    EntityType.ARTICLE: "工程资讯",
    EntityType.DISCUSSION: "社区讨论",
    EntityType.POST: "社交动态",
}


def escape_md_text(text: str) -> str:
    """Escape HTML tags and Markdown link/table control syntax while keeping plain text readable."""
    cleaned = _WS_RE.sub(" ", (text or "").strip())
    escaped = html.escape(cleaned, quote=True)
    # Neutralize Markdown link injection `[text](url)` and table/code formatting
    escaped = escaped.replace("\\", "\\\\")
    escaped = escaped.replace("](", "]\\(")
    for ch in ("[", "]", "`", "|"):
        escaped = escaped.replace(ch, f"\\{ch}")
    return escaped


def _trim_paragraph(text: str, max_chars: int = 360) -> str:
    cleaned = _WS_RE.sub(" ", (text or "").strip())
    if len(cleaned) <= max_chars:
        return cleaned
    window = cleaned[:max_chars]
    best_end = -1
    for sep in ("。", "！", "？", "；", ". ", "! ", "? "):
        idx = window.rfind(sep)
        if idx >= max_chars // 2:
            end_pos = idx + len(sep.rstrip())
            if end_pos > best_end:
                best_end = end_pos
    if best_end > 0:
        return window[:best_end].strip()
    sp = window.rfind(" ")
    if sp >= max_chars // 2:
        return window[:sp].strip() + "..."
    return window.strip() + "..."


def _ensure_sentence_end(text: str) -> str:
    s = text.strip()
    if not s:
        return ""
    if s[-1] in ("。", "！", "？", ".", "!", "?"):
        return s
    return s + "。"


def _build_item_paragraph(ent: PublishedEntity, domain_labels: dict[str, str]) -> str:
    """Build a complete one-paragraph 'Core & Characteristics' description for any entity."""
    if ent.llm and ent.llm.zh_summary.strip():
        parts = [_ensure_sentence_end(ent.llm.zh_summary)]
        if ent.llm.manufacturing_takeaway.strip():
            parts.append(f"产线与工程视角：{_ensure_sentence_end(ent.llm.manufacturing_takeaway)}")
        return " ".join(parts)

    desc = _trim_paragraph(ent.description, max_chars=320)
    type_label = _ENTITY_TYPE_LABELS.get(ent.entity_type, "技术项目")
    dom_label = domain_labels.get(ent.primary_domain, ent.primary_domain)

    facts: list[str] = [f"属{dom_label}{type_label}"]
    if ent.language:
        facts.append(f"主语言 {ent.language}")
    if ent.license_name and ent.license_name.upper() != "NOASSERTION":
        facts.append(f"协议 {ent.license_name}")
    if ent.tags:
        facts.append(f"涉及 {', '.join(ent.tags[:5])}")
    if ent.relations:
        targets = [
            r.target_entity_id.replace("repo:slug:", "").replace("repo:ghid:", "GitHub#")
            for r in ent.relations[:2]
        ]
        facts.append(f"关联代码仓 {', '.join(targets)}")
    if ent.community_evidence:
        best_ev = max(ent.community_evidence, key=lambda ev: ev.points)
        facts.append(f"HN 社区获 {best_ev.points} 赞与 {best_ev.comments} 条讨论")
    if ent.resonance_count > 1:
        facts.append(f"获 {'/'.join(p.value for p in ent.platforms)} 多源共振")

    facts_sentence = f"特点与属性：{'，'.join(facts)}。"
    if desc:
        return f"{_ensure_sentence_end(desc)} {facts_sentence}"
    return f"围绕「{ent.title}」展开的公开技术动态。{facts_sentence}"


def _format_entity_link(ent: PublishedEntity) -> str:
    label = escape_md_text(ent.llm.zh_title if ent.llm and ent.llm.zh_title else ent.title)
    safe_url = sanitize_public_url(ent.url)
    if safe_url is None:
        return f"**{label}**"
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
        for item in entries[:15]:
            ent = by_id.get(item.entity_id)
            if not ent:
                continue
            link_md = _format_entity_link(ent)
            dname = escape_md_text(domain_labels.get(ent.primary_domain, ent.primary_domain))
            tier = escape_md_text(ent.signal_tier.value)
            basis = escape_md_text(f"{item.metric_summary} · {item.basis_badge}")
            paragraph = escape_md_text(_build_item_paragraph(ent, domain_labels))
            lines.extend(
                [
                    f"### {item.rank}. {link_md}",
                    f"- **领域 / 分级 / 依据**：`{dname}` · `{tier}` · {basis} "
                    f"· 制造相关度 `{ent.manufacturing_score}`",
                    f"- **核心与特点**：{paragraph}",
                    "",
                ]
            )

    # Manufacturing spotlight
    mfg_items = sorted(
        [e for e in bundle.entities if e.manufacturing_score >= 30],
        key=lambda e: (-e.manufacturing_score, -e.hotness_score, e.entity_id),
    )[:10]
    lines.extend(["## 制造业生产与工业视觉专题 (Manufacturing & Physical AI)", ""])
    if not mfg_items:
        lines.extend(["*本期暂无高相关制造业条目。*", ""])
    else:
        for idx, ent in enumerate(mfg_items, start=1):
            link_md = _format_entity_link(ent)
            dname = escape_md_text(domain_labels.get(ent.primary_domain, ent.primary_domain))
            paragraph = escape_md_text(_build_item_paragraph(ent, domain_labels))
            lines.extend(
                [
                    f"### M{idx}. {link_md}",
                    f"- **制造相关度 / 领域 / 分级**：`{ent.manufacturing_score}` · "
                    f"`{dname}` · `{ent.signal_tier.value}`",
                    f"- **核心与特点**：{paragraph}",
                    "",
                ]
            )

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
