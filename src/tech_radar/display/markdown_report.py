"""Safe GitHub Markdown report renderer with Chinese-first deep technical paragraphs."""

from __future__ import annotations

import html
import re

from tech_radar.adapters.content_enricher import clean_rss_boilerplate, trim_sentence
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
    escaped = escaped.replace("\\", "\\\\")
    escaped = escaped.replace("](", "]\\(")
    for ch in ("[", "]", "`", "|"):
        escaped = escaped.replace(ch, f"\\{ch}")
    return escaped


def _ensure_sentence_end(text: str) -> str:
    s = text.strip()
    if not s:
        return ""
    if s[-1] in ("。", "！", "？", ".", "!", "?"):
        return s
    return s + "。"


def _domain_engineering_hint(ent: PublishedEntity) -> str:
    if ent.manufacturing_score >= 45 or ent.primary_domain == "manufacturing_physical_ai":
        return "与制造业产线、工业视觉或物理AI场景高度契合，建议纳入工程验证候选"
    if ent.primary_domain == "computer_vision":
        return "聚焦视觉感知与多模态理解，可评估向产线外观检测及边缘推理迁移"
    if ent.primary_domain == "ai_infra":
        return "聚焦模型推理优化与算力工程底座，有助于降低私有化部署延迟与显存成本"
    if ent.primary_domain == "llm_agent":
        return "聚焦大模型能力演进或Agent工程工作流，可评估用于研发提效与智能排障"
    return "聚焦云原生、数据库或研发架构基础设施，适合关注系统稳定性与可观测性演进"


def _synthesize_cn_traits(ent: PublishedEntity, domain_labels: dict[str, str]) -> str:
    type_label = _ENTITY_TYPE_LABELS.get(ent.entity_type, "技术项目")
    dom_label = domain_labels.get(ent.primary_domain, ent.primary_domain)

    facts: list[str] = [f"属{dom_label}{type_label}"]
    if ent.language:
        facts.append(f"主力语言 {ent.language}")
    if ent.license_name and ent.license_name.upper() != "NOASSERTION":
        facts.append(f"开源协议 {ent.license_name}")
    if ent.tags:
        facts.append(f"核心技术涉及 {', '.join(ent.tags[:5])}")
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
        facts.append(f"获 {'/'.join(p.value for p in ent.platforms)} 多源共振关注")

    hint = _domain_engineering_hint(ent)
    return f"特点与工程视角：{'，'.join(facts)}；{hint}。"


def _build_item_paragraph(ent: PublishedEntity, domain_labels: dict[str, str]) -> str:
    """Build a complete one-paragraph Chinese-first 'Core & Characteristics' description."""
    if ent.llm and ent.llm.zh_summary.strip():
        parts = [_ensure_sentence_end(ent.llm.zh_summary)]
        if ent.llm.manufacturing_takeaway.strip():
            parts.append(f"产线与工程视角：{_ensure_sentence_end(ent.llm.manufacturing_takeaway)}")
        return " ".join(parts)

    traits = _synthesize_cn_traits(ent, domain_labels)
    if ent.zh_excerpt.strip():
        return f"{_ensure_sentence_end(ent.zh_excerpt)} {traits}"

    fallback_core = ent.core_excerpt.strip() or trim_sentence(
        clean_rss_boilerplate(ent.description), max_chars=360
    )
    if fallback_core:
        return f"{_ensure_sentence_end(fallback_core)} {traits}"
    return f"围绕「{ent.title}」展开的公开技术动态。{traits}"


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
    lt = bundle.llm_telemetry

    lines: list[str] = [
        f"# TechPulse Radar 技术情报日报 ({bundle.report_date})",
        "",
        f"- **Run ID**: `{bundle.run_id}`",
        f"- **基准时间 (UTC)**: `{bundle.as_of_utc.isoformat()}`",
        f"- **发布状态**: `{bundle.publish_status.value}` — "
        f"{escape_md_text(bundle.publish_reason)}",
        f"- **有效公开信号**: {bundle.stats.get('total_entities', len(bundle.entities))} 条"
        f"（制造与物理AI相关 ≥30 分: {bundle.stats.get('manufacturing_relevant_count', 0)} 条）",
        f"- **内容与中文增强**: 状态 `{lt.status}` · 深度正文提取 {lt.deep_context_fetched} 条"
        f" · LLM增强 {lt.enriched_count} 条 · 中文翻译 {lt.translated_count} 条"
        + (f"（{escape_md_text(lt.message)}）" if lt.message else ""),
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
