"""Safe Markdown report renderer: global trend boards + overlapping focus channels."""

from __future__ import annotations

import html
import re

from tech_radar.adapters.content_enricher import clean_rss_boilerplate, trim_sentence
from tech_radar.models import EntityType, PublishedEntity, RadarBundle
from tech_radar.process.identity import _HF_PACKAGING_SUFFIX_RE
from tech_radar.process.presenter import sanitize_public_url

_WS_RE = re.compile(r"\s+")

_TIER_ZH = {
    "deep_eval": "重点评估",
    "track": "持续跟踪",
    "watch": "早期观察",
    "horizon": "远期风向",
}
_STATUS_ZH = {
    "ok": "正常",
    "degraded": "降级",
    "rejected": "已拒绝",
    "disabled": "未启用",
    "partial": "部分成功",
}

_ENTITY_TYPE_LABELS = {
    EntityType.REPO: "开源项目",
    EntityType.PAPER: "研究论文",
    EntityType.MODEL: "开源模型",
    EntityType.SPACE: "AI应用/Space",
    EntityType.ARTICLE: "工程资讯",
    EntityType.DISCUSSION: "社区讨论",
    EntityType.POST: "社交动态",
}

_PLATFORM_SHORT = {
    "hackernews": "HN",
    "lobsters": "Lobsters",
    "reddit": "Reddit",
    "devto": "DEV.to",
    "v2ex": "V2EX",
    "community": "Community",
}

_ENGINEERING_HINTS = {
    "manufacturing_physical_ai": (
        "与 SMT/AOI 产线质检、工位互联（Hermes/SMEMA/Modbus/OPC-UA）或物理AI契合，"
        "建议纳入验证候选"
    ),
    "ai_agent": (
        "聚焦 AI Agent 编排、MCP/PydanticAI 工具链、AI Coding 评测或 GUI/Browser 自动化，"
        "可评估用于研发与智慧工位提效"
    ),
    "llm_foundation": (
        "聚焦基座大模型、推理对齐与微调技术演进，可作为团队模型选型与内部知识底座参考"
    ),
    "edge_inference": (
        "聚焦端侧小模型（SLM/GGUF）、llama.cpp/TensorRT/ONNX 本地推理与局域网网关，"
        "有助于降低工位端侧部署延迟"
    ),
    "multimodal_vision": (
        "聚焦计算机视觉、AOI 光学/热成像工业检测、VLM 多模态理解与交互，可评估向产线视觉检测迁移"
    ),
    "ml_dl_core": (
        "聚焦机器学习、深度学习算法、科学智能或时序/异常检测能力，可评估用于良率分析与预测性维护"
    ),
    "data_knowledge": (
        "聚焦数据库、知识图谱、GraphRAG 与文档检索解析工程，可评估用于设备故障知识库与 SOP 问答"
    ),
    "systems_devtools": (
        "聚焦 Python/FastAPI/uv 工程基座、桌面-Web 壳层、Playwright 测试与基础设施，"
        "可评估用于工具链与 HMI 升级"
    ),
    "general_tech": (
        "属全网高关注通用技术创新或工程工具，建议结合团队工具链与工程实践持续观察"
    ),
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
    if ent.manufacturing_score >= 45:
        return _ENGINEERING_HINTS["manufacturing_physical_ai"]
    return _ENGINEERING_HINTS.get(ent.primary_domain, _ENGINEERING_HINTS["general_tech"])


def _channel_tags_label(ent: PublishedEntity, domain_labels: dict[str, str]) -> str:
    if not ent.matched_domains:
        return "全网趋势"
    names = [domain_labels.get(d, d) for d in ent.matched_domains[:3]]
    return " / ".join(names)


_RELATION_LABELS = {
    "references_repo": "关联代码仓",
    "referenced_by_paper": "被论文引用",
    "referenced_by_article": "关联工程文章",
    "discusses": "讨论指向",
}


def _format_relation_text(
    rel_type: str, target_id: str, by_id: dict[str, PublishedEntity]
) -> str:
    label = _RELATION_LABELS.get(rel_type, rel_type)
    target_ent = by_id.get(target_id)
    if target_ent is not None:
        return f"{label} {target_ent.title}"
    clean_id = (
        target_id.removeprefix("repo:slug:")
        .removeprefix("repo:ghid:")
        .removeprefix("paper:arxiv:")
        .removeprefix("article:url:")
    )
    if target_id.startswith("repo:ghid:"):
        clean_id = f"GitHub#{clean_id}"
    return f"{label} {clean_id}"


def _synthesize_cn_traits(
    ent: PublishedEntity,
    domain_labels: dict[str, str],
    *,
    has_body: bool,
    by_id: dict[str, PublishedEntity] | None = None,
) -> str:
    facts: list[str] = []
    if ent.language:
        facts.append(f"主力语言 {ent.language}")
    if ent.license_name and ent.license_name.upper() != "NOASSERTION":
        facts.append(f"协议 {ent.license_name}")
    if ent.tags:
        facts.append(f"标签 {', '.join(ent.tags[:4])}")
    if ent.relations:
        entity_map = by_id or {}
        rel_strs = [
            _format_relation_text(r.relation, r.target_entity_id, entity_map)
            for r in ent.relations[:2]
        ]
        facts.append("；".join(rel_strs))
    if ent.community_evidence:
        best_ev = max(ent.community_evidence, key=lambda ev: ev.points)
        plat = _PLATFORM_SHORT.get(best_ev.platform.value, best_ev.platform.value)
        facts.append(f"{plat} 社区 {best_ev.points} 赞 / {best_ev.comments} 评")
    if ent.resonance_count > 1:
        facts.append(f"多源共振（{'/'.join(p.value for p in ent.platforms)}）")

    if not has_body:
        type_label = _ENTITY_TYPE_LABELS.get(ent.entity_type, "技术项目")
        if ent.matched_domains:
            ch_names = "、".join(domain_labels.get(d, d) for d in ent.matched_domains[:2])
            facts.insert(0, f"{ch_names}领域{type_label}")
        facts.append(_domain_engineering_hint(ent))
    elif not facts:
        return ""

    return f"特点：{'，'.join(facts)}。"


def _render_item_summary_lines(
    ent: PublishedEntity,
    domain_labels: dict[str, str],
    *,
    by_id: dict[str, PublishedEntity] | None = None,
) -> list[str]:
    """Render crisp Chinese Overview sentence + structured Features bullets."""
    if ent.llm and (ent.llm.zh_overview.strip() or ent.llm.zh_summary.strip()):
        ov = (ent.llm.zh_overview or ent.llm.zh_summary).strip()
        feats = [f.strip() for f in ent.llm.zh_features if f.strip()][:3]
        takeaway = (ent.llm.manufacturing_takeaway or ent.engineering_takeaway).strip()
    else:
        ov = (
            ent.zh_overview.strip()
            or ent.overview.strip()
            or ent.zh_excerpt.strip()
            or ent.core_excerpt.strip()
            or trim_sentence(clean_rss_boilerplate(ent.description), max_chars=240)
        )
        raw_feats = (
            ent.zh_features if (ent.zh_overview.strip() or ent.zh_features) else ent.features
        )
        feats = [f.strip() for f in raw_feats if f.strip()][:3]
        takeaway = ent.engineering_takeaway.strip()

    lines: list[str] = []
    if ov:
        lines.append(f"- **概述**：{escape_md_text(_ensure_sentence_end(ov))}")
    if feats:
        lines.append("- **核心与特点**：")
        for feat in feats:
            lines.append(f"  - {escape_md_text(feat)}")
    else:
        traits = _synthesize_cn_traits(ent, domain_labels, has_body=bool(ov), by_id=by_id)
        fallback_line = traits or f"「{ent.title}」高关注技术动态。"
        lines.append(f"- **核心与特点**：{escape_md_text(fallback_line)}")
    if takeaway:
        lines.append(f"- **工程评估**：{escape_md_text(_ensure_sentence_end(takeaway))}")
    return lines


def _format_entity_link(ent: PublishedEntity) -> str:
    raw_label = (
        ent.llm.zh_title
        if ent.llm and ent.llm.zh_title
        else (
            ent.zh_title
            if ent.entity_type in {EntityType.PAPER, EntityType.ARTICLE, EntityType.DISCUSSION}
            and ent.zh_title
            else ent.title
        )
    )
    label = escape_md_text(html.unescape(raw_label))
    safe_url = sanitize_public_url(ent.url)
    if safe_url is None:
        return f"**{label}**"
    safe_href = safe_url.replace("(", "%28").replace(")", "%29").replace(" ", "%20")
    return f"[{label}]({safe_href})"


def _dedup_channel_models(items: list[PublishedEntity]) -> list[PublishedEntity]:
    out: list[PublishedEntity] = []
    seen_fams: set[str] = set()
    for ent in items:
        if ent.entity_type == EntityType.MODEL:
            leaf = ent.title.strip().lower().split("/", 1)[-1]
            is_clone = ent.base_model_relation == "quantized" or bool(
                _HF_PACKAGING_SUFFIX_RE.search(leaf)
            )
            fam = (
                ent.base_model.strip().lower()
                if ent.base_model and is_clone
                else (
                    _HF_PACKAGING_SUFFIX_RE.sub("", leaf).strip("-_.")
                    if is_clone
                    else ent.title.strip().lower()
                )
            )
            if fam in seen_fams:
                continue
            seen_fams.add(fam)
        out.append(ent)
    return out


def render_markdown_report(bundle: RadarBundle) -> str:
    by_id = {e.entity_id: e for e in bundle.entities}
    domain_labels = {d.key: d.display_name for d in bundle.domains}
    lt = bundle.llm_telemetry

    pub_status_zh = _STATUS_ZH.get(bundle.publish_status.value, bundle.publish_status.value)
    lt_status_zh = _STATUS_ZH.get(lt.status, lt.status)
    lt_note = (
        "零费用直译模式"
        if "TECH_RADAR_LLM_API_KEY" in (lt.message or "")
        else (lt.message or "")
    )

    lines: list[str] = [
        f"# TechPulse Radar 技术情报日报 ({bundle.report_date})",
        "",
        f"- **Run ID**: `{bundle.run_id}`",
        f"- **基准时间 (UTC)**: `{bundle.as_of_utc.isoformat()}`",
        f"- **发布状态**: `{pub_status_zh}` — "
        f"{escape_md_text(bundle.publish_reason)}",
        f"- **有效公开信号**: {bundle.stats.get('total_entities', len(bundle.entities))} 条"
        f"（制造/物理AI ≥30 分: {bundle.stats.get('manufacturing_relevant_count', 0)} 条）",
        f"- **内容与中文增强**: 状态 `{lt_status_zh}` · 深度正文提取 {lt.deep_context_fetched} 条"
        f" · LLM增强 {lt.enriched_count} 条 · 中文翻译 {lt.translated_count} 条"
        + (f"（{escape_md_text(lt_note)}）" if lt_note else ""),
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

    lines.extend(["## 第一部分：全网技术趋势大盘（不区分行业）", ""])
    board_specs = [
        ("latest", "### 1. 最新技术发布榜 (Latest ≤72h)"),
        ("rising", "### 2. 增长最快榜 (Rising — 实测净增速 / 有界周期增量)"),
        ("hot", "### 3. 社区高关注榜 (Hot — 社区热度 + 跨源共振)"),
        ("future", "### 4. 未来前沿技术风向 (Future Frontier)"),
    ]
    for bkey, heading in board_specs:
        lines.extend([heading, ""])
        entries = bundle.boards.get(bkey, [])
        if not entries:
            lines.extend(["*本期暂无满足该榜单准入阈值的条目。*", ""])
            continue
        for item in entries[:15]:
            ent = by_id.get(item.entity_id)
            if not ent:
                continue
            link_md = _format_entity_link(ent)
            ch_tags = escape_md_text(_channel_tags_label(ent, domain_labels))
            tier = escape_md_text(_TIER_ZH.get(ent.signal_tier.value, ent.signal_tier.value))
            basis = escape_md_text(f"{item.metric_summary} · {item.basis_badge}")
            mfg_part = (
                f" · 🏭 制造 `{ent.manufacturing_score}`"
                if ent.manufacturing_score >= 30
                else ""
            )
            lines.extend(
                [
                    f"#### {item.rank}. {link_md}",
                    f"- **标签 / 分级 / 依据**：`{ch_tags}` · `{tier}` · {basis}{mfg_part}",
                    *_render_item_summary_lines(ent, domain_labels, by_id=by_id),
                    "",
                ]
            )

    # Part 2: Overlapping Watchlist Channels (grouped across 3 strategic layers)
    lines.extend(["## 第二部分：八大技术支柱与分层关注频道（允许跨界重叠）", ""])
    ordered_domains = sorted(bundle.domains, key=lambda d: d.sector_index)
    last_group = ""
    for dom in ordered_domains:
        if dom.group_label and dom.group_label != last_group:
            last_group = dom.group_label
            lines.extend([f"### {escape_md_text(last_group)}", ""])
        if dom.key == "manufacturing_physical_ai":
            ch_items = [
                e
                for e in bundle.entities
                if dom.key in e.matched_domains or e.manufacturing_score >= 30
            ]
        else:
            ch_items = [e for e in bundle.entities if dom.key in e.matched_domains]
        ch_items.sort(
            key=lambda e: (
                -e.hotness_score,
                -(e.velocity.velocity_score or 0.0),
                -e.frontier_score,
                e.entity_id,
            )
        )
        ch_items = _dedup_channel_models(ch_items)
        prefix = f"{dom.icon} " if dom.icon else ""
        heading_level = "####" if last_group else "###"
        lines.extend(
            [
                f"{heading_level} {prefix}{escape_md_text(dom.display_name)}"
                f"（匹配 {len(ch_items)} 条 · 精选 Top {min(5, len(ch_items))}）",
                "",
            ]
        )
        if not ch_items:
            lines.extend(["*本期暂无命中该关注频道的高信号条目。*", ""])
            continue
        for idx, ent in enumerate(ch_items[:5], start=1):
            link_md = _format_entity_link(ent)
            vel_lbl = ent.velocity.display_label if ent.velocity else "unknown"
            meta_bits = [
                f"热度 `{ent.hotness_score:.1f}`",
                f"分级 `{_TIER_ZH.get(ent.signal_tier.value, ent.signal_tier.value)}`",
                escape_md_text(vel_lbl),
            ]
            if dom.key == "manufacturing_physical_ai" and ent.manufacturing_score > 0:
                meta_bits.insert(0, f"制造相关 `{ent.manufacturing_score}`")
            lines.extend(
                [
                    f"#### {idx}. {link_md}",
                    f"- **信号指标**：{' · '.join(meta_bits)}",
                    *_render_item_summary_lines(ent, domain_labels, by_id=by_id),
                    "",
                ]
            )

    # Part 3: Source health telemetry
    lines.extend(
        [
            "## 数据源健康度 (Source Telemetry)",
            "",
            "| 数据源 | 平台 | 状态 | 抓取数 | 耗时(ms) | 说明 |",
            "|---|---|---|---:|---:|---|",
        ]
    )
    for sr in bundle.source_runs:
        sr_status_zh = _STATUS_ZH.get(sr.status.value, sr.status.value)
        sr_msg = (
            "可选扩展源（当前未启用）"
            if sr.status.value == "disabled"
            or any(
                tok in (sr.message or "")
                for tok in ("X_BEARER_TOKEN", "REDDIT_CLIENT_ID", "TAVILY_API_KEY")
            )
            else sr.message
        )
        lines.append(
            f"| `{escape_md_text(sr.source_name)}` | `{sr.platform.value}` | `{sr_status_zh}` "
            f"| {sr.fetched_count} | {sr.duration_ms} | {escape_md_text(sr_msg)} |"
        )
    lines.extend(
        [
            "",
            "---",
            "*注：分级（deep_eval / track / watch / horizon）"
            "仅反映公开技术信号强度与关注频道匹配度，"
            "不替代企业许可证合规、产线兼容性及安全验收。*",
            "",
        ]
    )
    return "\n".join(lines)
