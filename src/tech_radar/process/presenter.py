"""Read-only LLM presentation assembly and strict public allowlist projection."""

from __future__ import annotations

import hashlib
import re
import urllib.parse
from collections.abc import Sequence
from datetime import datetime
from zoneinfo import ZoneInfo

from tech_radar.config import DomainsConfig
from tech_radar.models import (
    BoardEntry,
    BriefMustRead,
    BriefThemePulse,
    CanonicalEntity,
    DomainMeta,
    EntityType,
    ExecutiveBrief,
    LlmPresentation,
    LlmTelemetry,
    PublishedEntity,
    PublishStatus,
    RadarBundle,
    SourceRunStatus,
    VelocityStatus,
)

_SHANGHAI_TZ = ZoneInfo("Asia/Shanghai")


def sanitize_public_url(url: str | None) -> str | None:
    if not url:
        return None
    try:
        parsed = urllib.parse.urlparse(url.strip())
    except Exception:
        return None
    if parsed.scheme.lower() not in {"http", "https"} or not parsed.hostname:
        return None
    return url.strip()


def compute_entity_content_hash(ent: CanonicalEntity, deep_text: str = "") -> str:
    payload = f"{ent.title}\n{ent.description[:600]}\n{deep_text[:800]}\n{','.join(ent.tags[:10])}"
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]


def _short_clause(text: str, max_chars: int) -> str:
    clean = " ".join((text or "").split()).strip()
    if len(clean) <= max_chars:
        return clean
    return clean[: max(1, max_chars - 1)].rstrip() + "…"


def _display_name_for_brief(ent: CanonicalEntity | PublishedEntity) -> str:
    if ent.llm and ent.llm.zh_title:
        return ent.llm.zh_title.strip()
    if (
        ent.entity_type in {EntityType.PAPER, EntityType.ARTICLE, EntityType.DISCUSSION}
        and ent.zh_title
    ):
        return ent.zh_title.strip()
    return ent.title


def _short_overview_for_brief(ent: CanonicalEntity | PublishedEntity, max_chars: int = 62) -> str:
    if ent.llm and (ent.llm.zh_overview or ent.llm.zh_summary):
        return _short_clause(ent.llm.zh_overview or ent.llm.zh_summary, max_chars)
    raw = ent.zh_overview or ent.overview or ent.description
    return _short_clause(raw, max_chars)


# Specific capability cues so cards get concrete per-entity signals instead of parrot templates
_CAPABILITY_CUES: tuple[tuple[re.Pattern[str], str], ...] = (
    (
        re.compile(
            r"\b(?:anomalib|aoi|defect detection|surface inspection|halcon|genicam|gige vision)\b",
            re.I,
        ),
        "直接命中工业视觉质检与异常检测",
    ),
    (
        re.compile(
            r"\b(?:ipc-hermes|hermes-9852|smema|modbus|opc[- ]ua|plc|scada"
            r"|ethercat|profinet|secs/gem|mes)\b",
            re.I,
        ),
        "涉及产线设备协议互联与工控集成",
    ),
    (
        re.compile(
            r"\b(?:vla|vision-language-action|embodied|humanoid|robotic|ros2|sim2real|isaac)\b",
            re.I,
        ),
        "聚焦具身智能 / 机器人控制与产线部署",
    ),
    (
        re.compile(
            r"\b(?:mcp|model context protocol|a2a|agent-to-agent|ag-ui|agentgateway)\b",
            re.I,
        ),
        "聚焦 MCP / A2A 智能体协议与工具接入",
    ),
    (
        re.compile(
            r"\b(?:claude code|codex|coding agent|coding assistant|personal agent"
            r"|autonomous agent|ai coding|eval harness|benchmark harness|code review)\b",
            re.I,
        ),
        "聚焦 AI 编程代理与研发工作流提效",
    ),
    (
        re.compile(
            r"\b(?:browser use|computer use|gui agent|playwright"
            r"|ui automation|desktop automation)\b",
            re.I,
        ),
        "聚焦桌面 / 浏览器 GUI 自动化执行",
    ),
    (
        re.compile(
            r"\b(?:agent memory|memory system|context engineering|context window|hindsight)\b",
            re.I,
        ),
        "聚焦 Agent 长程记忆与上下文管理",
    ),
    (
        re.compile(
            r"\b(?:llama\.cpp|gguf|ollama|mlx|quantiz|4-bit|int4|int8|fp8|edge inference|npu)\b",
            re.I,
        ),
        "聚焦低显存量化压缩与本地端侧推理",
    ),
    (
        re.compile(
            r"\b(?:vllm|sglang|tensorrt|openvino|onnxruntime|kv cache|speculative decoding)\b",
            re.I,
        ),
        "聚焦高吞吐推理引擎与延迟优化",
    ),
    (
        re.compile(
            r"\b(?:graphrag|lightrag|knowledge graph|ontology|neo4j"
            r"|rag|hybrid search|qdrant|milvus)\b",
            re.I,
        ),
        "聚焦 GraphRAG / 知识图谱与混合检索",
    ),
    (
        re.compile(
            r"\b(?:duckdb|clickhouse|postgresql|pgvector|sqlite|parquet|iceberg|lakehouse)\b",
            re.I,
        ),
        "聚焦分析型数据底座与轻量化检索",
    ),
    (
        re.compile(r"\b(?:ocr|document parsing|markdown|pdf|markitdown|docling|mineru)\b", re.I),
        "聚焦多格式文档解析与知识库预处理",
    ),
    (
        re.compile(
            r"\b(?:mixture of experts|moe|reasoning model|rlvr|grpo"
            r"|post-training|base model|open-weight)\b",
            re.I,
        ),
        "开源基座/推理权重演进，可作团队底座选型参考",
    ),
    (
        re.compile(
            r"\b(?:3d|gaussian splat|b-rep|cad|blender|mesh|point cloud|depth estimation)\b",
            re.I,
        ),
        "聚焦 3D 空间建模与几何视觉",
    ),
    (
        re.compile(
            r"\b(?:text-to-video|image-to-video|video generation"
            r"|video editor|flux|diffusion|comfyui)\b",
            re.I,
        ),
        "聚焦视觉/视频生成与多模态创作",
    ),
    (
        re.compile(r"\b(?:tts|text-to-speech|asr|speech|voice|full-duplex|audio)\b", re.I),
        "聚焦语音合成/识别与低延迟交互",
    ),
    (
        re.compile(
            r"\b(?:lean 4|formal verification|theorem|alphafold|protein"
            r"|scientific|time series|forecasting)\b",
            re.I,
        ),
        "聚焦形式化验证、时序建模或科学计算",
    ),
    (
        re.compile(
            r"\b(?:gpui|wgpu|webview2|tauri|wayland|desktop|windows|task manager)\b",
            re.I,
        ),
        "聚焦高性能原生桌面端与交互壳层",
    ),
)


def build_deterministic_engineering_takeaway(
    ent: CanonicalEntity, domains_cfg: DomainsConfig
) -> str:
    """Synthesize a concise, entity-specific fact signal (never repeats generic pillar slogans)."""
    blob = " ".join(
        [
            ent.title,
            ent.description[:400],
            ent.overview[:250],
            " ".join(ent.tags[:10]),
        ]
    )
    parts: list[str] = []

    # 1. Specific capability cue matched from THIS entity's actual text/tags (max 1)
    for pat, label in _CAPABILITY_CUES:
        if pat.search(blob):
            parts.append(label)
            break

    # 2. Concrete verified momentum / consensus / lineage / compliance facts for THIS entity
    facts: list[str] = []
    has_ind_part = any("工业" in p or "产线" in p or "机器人" in p for p in parts)
    if ent.manufacturing_score >= 45 and not has_ind_part:
        facts.append(f"制造/物理 AI 强相关（{ent.manufacturing_score}分）")

    if ent.entity_type == EntityType.MODEL and ent.base_model:
        base_org = ent.base_model.split("/", 1)[0].lower()
        cur_org = ent.title.split("/", 1)[0].strip().lower()
        if ent.base_model_relation == "quantized" and base_org and cur_org and base_org != cur_org:
            facts.append("第三方社区量化版，落地前请核验校验和")
    if ent.variant_count > 0:
        facts.append(f"已聚合同源 {ent.variant_count} 个量化变体，优先验证主干权重")

    if ent.license_name and ent.license_name.upper() != "NOASSERTION":
        low_lic = ent.license_name.lower()
        if "gpl" in low_lic or "agpl" in low_lic:
            facts.append(f"{ent.license_name} 传染性协议，商业集成需进程隔离")
        elif any(k in low_lic for k in ("mit", "apache", "bsd", "isc", "mpl")):
            facts.append(f"{ent.license_name} 可商用")

    if ent.resonance_count >= 2:
        facts.append(f"跨 {ent.resonance_count} 个独立平台共振背书")
    elif any(r.relation == "referenced_by_paper" for r in ent.relations):
        facts.append("含论文官方/引用实现")
    elif any(r.relation == "references_repo" for r in ent.relations):
        facts.append("附带可复现开源代码仓")

    if len(ent.metric_history) >= 5:
        facts.append(f"已连续跟踪 {len(ent.metric_history)} 个观测日")
    elif (
        ent.velocity.status
        in {VelocityStatus.MEASURED_POSITIVE, VelocityStatus.SOURCE_PERIOD_POSITIVE}
        and (ent.velocity.net_rate_per_day or 0.0) >= 500.0
    ):
        facts.append("近 24h 爆发式增长")

    if not parts and not facts:
        return ""
    combined = [*parts, *facts[:3]]
    return " · ".join(combined)


def build_deterministic_brief(
    entities: Sequence[CanonicalEntity | PublishedEntity],
    boards: dict[str, list[BoardEntry]],
    report_date: str,
    domains_cfg: DomainsConfig | None = None,
) -> ExecutiveBrief:
    by_id = {e.entity_id: e for e in entities}
    highlights: list[str] = []
    must_read: list[BriefMustRead] = []
    used_mr_ids: set[str] = set()

    def _add_must_read(tag: str, ent: CanonicalEntity | PublishedEntity, reason: str) -> None:
        if ent.entity_id in used_mr_ids or len(must_read) >= 5:
            return
        used_mr_ids.add(ent.entity_id)
        summary = _short_overview_for_brief(ent, 66) or _short_clause(ent.engineering_takeaway, 66)
        must_read.append(
            BriefMustRead(
                entity_id=ent.entity_id,
                tag=tag,
                title=_short_clause(_display_name_for_brief(ent), 58),
                summary=summary or ent.title,
                reason=reason,
            )
        )

    # Pick up to 5 distinct high-signal "Today's Must-Read" highlights across key angles
    rising_entries = boards.get("rising", [])
    if rising_entries and rising_entries[0].entity_id in by_id:
        r0 = by_id[rising_entries[0].entity_id]
        _add_must_read("飙升领跑", r0, rising_entries[0].basis_badge)
        r0_ov = _short_overview_for_brief(r0, 42)
        highlights.append(
            f"增长领跑：{_display_name_for_brief(r0)}（{rising_entries[0].basis_badge}）"
            + (f" — {r0_ov}" if r0_ov else "")
        )

    hot_entries = boards.get("hot", [])
    hot_pick = next(
        (
            (be, by_id[be.entity_id])
            for be in hot_entries[:10]
            if be.entity_id in by_id and be.entity_id not in used_mr_ids
        ),
        None,
    )
    if hot_pick:
        be_h, ent_h = hot_pick
        reason_h = (
            f"跨 {ent_h.resonance_count} 平台共振 · {be_h.basis_badge}"
            if ent_h.resonance_count >= 2
            else (
                f"聚合衍生×{ent_h.variant_count} · {be_h.basis_badge}"
                if ent_h.variant_count > 0
                else be_h.basis_badge
            )
        )
        _add_must_read("全网焦点", ent_h, reason_h)
        h_ov = _short_overview_for_brief(ent_h, 42)
        highlights.append(
            f"全网焦点：{_display_name_for_brief(ent_h)}（{reason_h}）"
            + (f" — {h_ov}" if h_ov else "")
        )

    mfg_top = sorted(
        [e for e in entities if e.manufacturing_score >= 30],
        key=lambda e: (-e.manufacturing_score, -e.hotness_score, e.entity_id),
    )
    if mfg_top:
        m_pick = next((e for e in mfg_top if e.entity_id not in used_mr_ids), mfg_top[0])
        _add_must_read("制造/物理AI", m_pick, f"制造相关 {m_pick.manufacturing_score}")
        names = "、".join(_short_clause(_display_name_for_brief(e), 32) for e in mfg_top[:3])
        mfg_focus = f"工业制造/物理 AI 高相关动态共 {len(mfg_top)} 项，重点关注：{names}。"
    else:
        mfg_focus = "本期暂未命中高权重工业制造直接条目，建议查看端侧推理与多模态视觉动态。"

    future_entries = boards.get("future", [])
    fut_pick = next(
        (
            (be, by_id[be.entity_id])
            for be in future_entries[:10]
            if be.entity_id in by_id and be.entity_id not in used_mr_ids
        ),
        None,
    )
    if fut_pick:
        be_f, ent_f = fut_pick
        _add_must_read(
            "前沿突破",
            ent_f,
            "高赞论文" if ent_f.entity_type == EntityType.PAPER else "早期爆发新星",
        )
        f_ov = _short_overview_for_brief(ent_f, 44)
        highlights.append(
            f"前沿突破：{_display_name_for_brief(ent_f)}" + (f" — {f_ov}" if f_ov else "")
        )

    latest_entries = boards.get("latest", [])
    lat_pick = next(
        (
            (be, by_id[be.entity_id])
            for be in latest_entries[:12]
            if be.entity_id in by_id
            and be.entity_id not in used_mr_ids
            and not _short_overview_for_brief(by_id[be.entity_id], 40).startswith("发行说明")
            and len(_short_overview_for_brief(by_id[be.entity_id], 40)) >= 12
        ),
        None,
    ) or next(
        (
            (be, by_id[be.entity_id])
            for be in latest_entries[:10]
            if be.entity_id in by_id and be.entity_id not in used_mr_ids
        ),
        None,
    )
    if lat_pick:
        be_l, ent_l = lat_pick
        _add_must_read("最新动态", ent_l, be_l.basis_badge)
        highlights.append(
            f"最新动态：{_display_name_for_brief(ent_l)}（{be_l.basis_badge}）"
        )

    # Theme pulse: top active domains today with rising-board concentration
    rising_ids = {be.entity_id for be in rising_entries}
    theme_pulse: list[BriefThemePulse] = []
    if domains_cfg is not None:
        domain_stats: list[tuple[int, int, str, str, list[CanonicalEntity | PublishedEntity]]] = []
        for dkey, drule in domains_cfg.domains.items():
            matched_ents = [
                e
                for e in entities
                if dkey in e.matched_domains
                or (dkey == "manufacturing_physical_ai" and e.manufacturing_score >= 30)
            ]
            if not matched_ents:
                continue
            r_cnt = sum(1 for e in matched_ents if e.entity_id in rising_ids)
            domain_stats.append((len(matched_ents), r_cnt, dkey, drule.display_name, matched_ents))
        domain_stats.sort(key=lambda x: (-x[1], -x[0], x[2]))
        for cnt, r_cnt, dkey, dname, m_ents in domain_stats[:5]:
            top_rep = sorted(m_ents, key=lambda e: (-e.hotness_score, e.entity_id))[0]
            rep_lbl = _short_clause(_display_name_for_brief(top_rep), 26)
            summary = f"增长榜 {r_cnt} 条 · 代表：{rep_lbl}" if r_cnt > 0 else f"代表：{rep_lbl}"
            theme_pulse.append(
                BriefThemePulse(
                    domain_key=dkey,
                    display_name=dname,
                    count=cnt,
                    rising_count=r_cnt,
                    summary=summary,
                )
            )

    res_cnt = sum(1 for e in entities if e.resonance_count >= 2)
    headline = (
        f"{report_date} 技术情报总览：监测 {len(entities)} 条公开信号"
        f"（跨源共振 {res_cnt} 条）"
    )
    return ExecutiveBrief(
        headline=headline,
        highlights=highlights or ["已完成多源技术情报采集与确定性分层。"],
        manufacturing_focus=mfg_focus,
        must_read=must_read,
        theme_pulse=theme_pulse,
        generated_by="deterministic",
    )


def project_published_entity(ent: CanonicalEntity) -> PublishedEntity:
    safe_evidence = []
    for ev in ent.community_evidence:
        safe_link = sanitize_public_url(ev.discussion_url)
        if safe_link is None:
            continue
        safe_evidence.append(ev.model_copy(update={"discussion_url": safe_link}))

    return PublishedEntity(
        entity_id=ent.entity_id,
        entity_type=ent.entity_type,
        title=ent.title,
        url=sanitize_public_url(ent.canonical_url),
        target_url=sanitize_public_url(ent.target_url),
        slug_alias=ent.slug_alias,
        base_model=ent.base_model,
        base_model_relation=ent.base_model_relation,
        variant_count=ent.variant_count,
        metric_history=ent.metric_history,
        description=ent.description[:900],
        authors=ent.authors[:10],
        tags=ent.tags[:12],
        language=ent.language,
        license_name=ent.license_name,
        published_at_utc=ent.published_at_utc,
        created_at_utc=ent.created_at_utc,
        event_at_utc=ent.event_at_utc,
        activity_at_utc=ent.activity_at_utc,
        last_seen_utc=ent.last_seen_utc,
        platforms=ent.platforms,
        resonance_count=ent.resonance_count,
        primary_domain=ent.primary_domain,
        matched_domains=ent.matched_domains,
        domain_scores=ent.domain_scores,
        domain_relevance=ent.domain_relevance,
        manufacturing_score=ent.manufacturing_score,
        hotness_score=ent.hotness_score,
        frontier_score=ent.frontier_score,
        frontier_reasons=ent.frontier_reasons,
        velocity=ent.velocity,
        metrics=ent.metrics,
        relations=ent.relations,
        community_evidence=safe_evidence,
        near_duplicate_ids=ent.near_duplicate_ids,
        signal_tier=ent.signal_tier,
        core_excerpt=ent.core_excerpt[:900],
        zh_excerpt=ent.zh_excerpt[:900],
        overview=ent.overview[:400],
        features=[f[:220] for f in ent.features[:4]],
        zh_title=ent.zh_title[:160],
        zh_overview=ent.zh_overview[:400],
        zh_features=[f[:220] for f in ent.zh_features[:4]],
        engineering_takeaway=ent.engineering_takeaway[:260],
        llm=ent.llm,
    )


def assemble_radar_bundle(
    *,
    run_id: str,
    as_of_utc: datetime,
    publish_status: PublishStatus,
    publish_reason: str,
    domains_cfg: DomainsConfig,
    entities: list[CanonicalEntity],
    boards: dict[str, list[BoardEntry]],
    source_runs: list[SourceRunStatus],
    llm_presentations: dict[str, LlmPresentation] | None = None,
    core_excerpt_by_id: dict[str, str] | None = None,
    zh_excerpt_by_id: dict[str, str] | None = None,
    overview_by_id: dict[str, str] | None = None,
    features_by_id: dict[str, list[str]] | None = None,
    zh_title_by_id: dict[str, str] | None = None,
    zh_overview_by_id: dict[str, str] | None = None,
    zh_features_by_id: dict[str, list[str]] | None = None,
    llm_telemetry: LlmTelemetry | None = None,
    executive_brief: ExecutiveBrief | None = None,
    dropped_private_count: int = 0,
    export_restricted_count: int = 0,
) -> RadarBundle:
    report_date = as_of_utc.astimezone(_SHANGHAI_TZ).strftime("%Y-%m-%d")
    pres_map = llm_presentations or {}
    core_map = core_excerpt_by_id or {}
    zh_map = zh_excerpt_by_id or {}
    ov_map = overview_by_id or {}
    feat_map = features_by_id or {}
    zh_t_map = zh_title_by_id or {}
    zh_ov_map = zh_overview_by_id or {}
    zh_feat_map = zh_features_by_id or {}

    published_entities: list[PublishedEntity] = []
    # Never expose excluded spam/NSFW/off-topic entities in the public bundle or Explorer
    for ent in entities:
        if ent.is_excluded:
            continue
        # Attach read-only presentation & excerpt fields ONLY; never alters ranks or scores
        pres = pres_map.get(ent.entity_id)
        takeaway = (
            pres.manufacturing_takeaway.strip()
            if pres and pres.manufacturing_takeaway.strip()
            else ent.engineering_takeaway.strip()
            or build_deterministic_engineering_takeaway(ent, domains_cfg)
        )
        copied = ent.model_copy(
            update={
                "llm": pres,
                "core_excerpt": core_map.get(ent.entity_id, ent.core_excerpt),
                "zh_excerpt": zh_map.get(ent.entity_id, ent.zh_excerpt),
                "overview": ov_map.get(ent.entity_id, ent.overview),
                "features": feat_map.get(ent.entity_id, ent.features),
                "zh_title": zh_t_map.get(ent.entity_id, ent.zh_title),
                "zh_overview": zh_ov_map.get(ent.entity_id, ent.zh_overview),
                "zh_features": zh_feat_map.get(ent.entity_id, ent.zh_features),
                "engineering_takeaway": takeaway,
            }
        )
        published_entities.append(project_published_entity(copied))

    det_brief = build_deterministic_brief(published_entities, boards, report_date, domains_cfg)
    if executive_brief is not None:
        brief = executive_brief.model_copy(
            update={
                "must_read": executive_brief.must_read or det_brief.must_read,
                "theme_pulse": executive_brief.theme_pulse or det_brief.theme_pulse,
            }
        )
    else:
        brief = det_brief

    domain_metas = sorted(
        [
            DomainMeta(
                key=dkey,
                display_name=drule.display_name,
                sector_index=drule.sector_index,
                group=drule.group,
                group_label=drule.group_label,
                icon=drule.icon,
                description=drule.description,
            )
            for dkey, drule in domains_cfg.domains.items()
        ],
        key=lambda d: d.sector_index,
    )

    stats = {
        "total_entities": len(published_entities),
        "latest_count": len(boards["latest"]),
        "hot_count": len(boards["hot"]),
        "rising_count": len(boards["rising"]),
        "future_count": len(boards["future"]),
        "dropped_private_count": dropped_private_count,
        "export_restricted_isolated": export_restricted_count,
        "manufacturing_relevant_count": sum(
            1 for e in published_entities if e.manufacturing_score >= 30
        ),
    }
    for dkey in domains_cfg.domains:
        if dkey == "manufacturing_physical_ai":
            cnt = sum(
                1
                for e in published_entities
                if dkey in e.matched_domains or e.manufacturing_score >= 30
            )
        else:
            cnt = sum(1 for e in published_entities if dkey in e.matched_domains)
        stats[f"channel_{dkey}_count"] = cnt

    return RadarBundle(
        schema_version=1,
        run_id=run_id,
        as_of_utc=as_of_utc,
        report_date=report_date,
        publish_status=publish_status,
        publish_reason=publish_reason,
        domains=domain_metas,
        executive_brief=brief,
        boards=boards,  # type: ignore[arg-type]
        entities=published_entities,
        source_runs=source_runs,
        llm_telemetry=llm_telemetry or LlmTelemetry(),
        stats=stats,
    )
