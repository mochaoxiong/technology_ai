"""Read-only LLM presentation assembly and strict public allowlist projection."""

from __future__ import annotations

import hashlib
import urllib.parse
from datetime import datetime
from zoneinfo import ZoneInfo

from tech_radar.config import DomainsConfig
from tech_radar.models import (
    BoardEntry,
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


def build_deterministic_brief(
    entities: list[CanonicalEntity],
    boards: dict[str, list[BoardEntry]],
    report_date: str,
) -> ExecutiveBrief:
    by_id = {e.entity_id: e for e in entities}
    highlights: list[str] = []

    for bkey, label in [
        ("rising", "增长最快"),
        ("hot", "高关注"),
        ("latest", "最新发布"),
        ("future", "未来前沿"),
    ]:
        entries = boards.get(bkey, [])
        if entries:
            top = by_id.get(entries[0].entity_id)
            if top:
                highlights.append(f"{label} Top1：{top.title}（{entries[0].basis_badge}）")

    mfg_top = sorted(
        [e for e in entities if e.manufacturing_score >= 30],
        key=lambda e: (-e.manufacturing_score, -e.hotness_score, e.entity_id),
    )
    if mfg_top:
        names = "、".join(e.title for e in mfg_top[:3])
        mfg_focus = f"制造/视觉/物理AI高相关动态共 {len(mfg_top)} 项，重点关注：{names}。"
    else:
        mfg_focus = "本期暂未命中高权重工业制造直接条目，建议查看视觉与边缘推理前沿信号。"

    return ExecutiveBrief(
        headline=f"{report_date} 技术情报雷达：覆盖 {len(entities)} 条公开技术信号",
        highlights=highlights or ["已完成多源技术情报采集与确定性分层。"],
        manufacturing_focus=mfg_focus,
        generated_by="deterministic",
    )


_PILLAR_TAKEAWAYS: dict[str, str] = {
    "manufacturing_physical_ai": (
        "建议优先评估产线质检、设备协议互联（Hermes/SMEMA/Modbus/OPC-UA）或工控机端侧部署验证"
    ),
    "ai_agent": (
        "可评估用于多智能体编排、MCP/Skills 工具集成、AI Coding 评测与桌面/浏览器 GUI 自动化"
    ),
    "llm_foundation": (
        "可跟踪基座推理精度、对齐微调范式与推理成本变化，作为团队模型底座选型参考"
    ),
    "edge_inference": (
        "适合评估局域网网关、低显存量化压缩与本地推理加速，用于降低终端与工位响应延迟"
    ),
    "multimodal_vision": (
        "聚焦视觉检测/分割/深度估计与 VLM 多模态交互，可评估向工业相机与光学质检迁移"
    ),
    "ml_dl_core": (
        "适合作为时序异常检测、表格建模与科学计算验证底座，可评估用于良率分析与预测性维护"
    ),
    "data_knowledge": (
        "适合作为文档解析、GraphRAG 知识库与设备故障知识图谱底座，助力 SOP 智能检索"
    ),
    "systems_devtools": (
        "聚焦开发工具链、FastAPI/桌面壳层与 Playwright 自动化，可评估用于工程基座与 HMI 提效"
    ),
    "general_tech": (
        "属全网高关注通用技术动向，建议结合研发工程需求与生态成熟度持续跟踪"
    ),
}


def build_deterministic_engineering_takeaway(
    ent: CanonicalEntity, domains_cfg: DomainsConfig
) -> str:
    """Synthesize a specific, non-generic Chinese engineering assessment with zero LLM tokens."""
    parts: list[str] = []
    if ent.manufacturing_score >= 45:
        parts.append(_PILLAR_TAKEAWAYS["manufacturing_physical_ai"])
    elif ent.manufacturing_score >= 30:
        parts.append("具备边缘推理或工业视觉迁移潜力，建议纳入跨产线试点评估")
    else:
        parts.append(
            _PILLAR_TAKEAWAYS.get(ent.primary_domain, _PILLAR_TAKEAWAYS["general_tech"])
        )

    qualifiers: list[str] = []
    if ent.entity_type == EntityType.MODEL and ent.base_model:
        base_org = ent.base_model.split("/", 1)[0].lower()
        cur_org = ent.title.split("/", 1)[0].strip().lower()
        if ent.base_model_relation == "quantized" and base_org and cur_org and base_org != cur_org:
            qualifiers.append("属第三方社区量化版本，落地前建议核验权重校验和与安全性")
    if ent.variant_count > 0:
        qualifiers.append(f"已聚合 {ent.variant_count} 个量化衍生变体，优先验证主干权重即可")
    if ent.license_name and ent.license_name.upper() != "NOASSERTION":
        low_lic = ent.license_name.lower()
        if "gpl" in low_lic or "agpl" in low_lic:
            qualifiers.append(f"{ent.license_name} 传染性协议，商业集成需做好进程隔离")
        else:
            qualifiers.append(f"{ent.license_name} 协议友好")
    if ent.resonance_count >= 2:
        qualifiers.append(f"获 {ent.resonance_count} 个独立平台共振背书")
    elif any(r.relation == "referenced_by_paper" for r in ent.relations):
        qualifiers.append("有权威论文实现引用")

    if qualifiers:
        parts.append("；".join(qualifiers))
    return "；".join(parts) + "。"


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
    zh_ov_map = zh_overview_by_id or {}
    zh_feat_map = zh_features_by_id or {}

    published_entities: list[PublishedEntity] = []
    for ent in entities:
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
                "zh_overview": zh_ov_map.get(ent.entity_id, ent.zh_overview),
                "zh_features": zh_feat_map.get(ent.entity_id, ent.zh_features),
                "engineering_takeaway": takeaway,
            }
        )
        published_entities.append(project_published_entity(copied))

    brief = executive_brief or build_deterministic_brief(entities, boards, report_date)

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
