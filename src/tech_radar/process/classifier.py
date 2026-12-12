"""Deterministic 5-domain classification and manufacturing relevance scoring."""

from __future__ import annotations

import re

from tech_radar.config import DomainsConfig
from tech_radar.models import CanonicalEntity
from tech_radar.process.grounding import (
    POLYSEMOUS_DOMAIN_KEYWORDS,
    has_unambiguous_tech_grounding,
    requires_polysemy_grounding,
)


def _compile_kw_pattern(keyword: str) -> re.Pattern[str]:
    kw = keyword.strip().lower()
    escaped = re.escape(kw)
    # Word boundaries on alphanumeric edges prevent substring hits (e.g. 'mes' in 'times')
    prefix = r"\b" if kw and kw[0].isalnum() else ""
    suffix = r"\b" if kw and kw[-1].isalnum() else ""
    return re.compile(f"{prefix}{escaped}{suffix}", re.IGNORECASE)


def _compile_kw_entry(keyword: str) -> tuple[bool, re.Pattern[str]]:
    kw = keyword.strip().lower()
    return kw in POLYSEMOUS_DOMAIN_KEYWORDS, _compile_kw_pattern(kw)


class DomainClassifier:
    """Pre-compiled deterministic classifier over the 8 radar domains with polysemy guard."""

    def __init__(self, config: DomainsConfig) -> None:
        self._config = config
        self._domain_patterns: dict[str, dict[str, list[tuple[bool, re.Pattern[str]]]]] = {}
        for dkey, drule in config.domains.items():
            self._domain_patterns[dkey] = {
                "strong": [_compile_kw_entry(k) for k in drule.strong_keywords],
                "medium": [_compile_kw_entry(k) for k in drule.medium_keywords],
                "weak": [_compile_kw_entry(k) for k in drule.weak_keywords],
            }
        self._mfg_patterns: dict[str, list[tuple[bool, re.Pattern[str]]]] = {
            "strong": [_compile_kw_entry(k) for k in config.manufacturing_relevance_terms.strong],
            "medium": [_compile_kw_entry(k) for k in config.manufacturing_relevance_terms.medium],
            "weak": [_compile_kw_entry(k) for k in config.manufacturing_relevance_terms.weak],
        }
        self._exclude_patterns = [_compile_kw_pattern(k) for k in config.exclude_keywords]
        self._frontier_patterns = [_compile_kw_pattern(k) for k in config.frontier_keywords]

    def count_frontier_hits(self, ent: CanonicalEntity) -> int:
        text = self._entity_text(ent)
        return sum(1 for pat in self._frontier_patterns if pat.search(text))

    @staticmethod
    def _entity_text(ent: CanonicalEntity) -> str:
        raw_parts = [ent.title, ent.description, " ".join(ent.tags), " ".join(ent.authors)]
        if ent.language:
            raw_parts.append(ent.language)
        raw_blob = re.sub(r"[\u2010-\u2015\u2212]", "-", " \n ".join(raw_parts))
        # Normalize separators (-/_/.) and letter-to-digit boundaries (e.g. Qwen3 -> Qwen 3)
        norm = re.sub(r"[-_/]+", " ", raw_blob)
        norm = re.sub(r"([a-zA-Z])(\d)", r"\1 \2", norm)
        return f"{raw_blob} \n {norm}"

    def classify(self, entities: list[CanonicalEntity]) -> None:
        priority_index = {d: idx for idx, d in enumerate(self._config.tie_break_priority)}
        for ent in entities:
            text = self._entity_text(ent)
            exclude_hits = sum(1 for pat in self._exclude_patterns if pat.search(text))
            penalty = exclude_hits * 60
            tech_grounded = (not requires_polysemy_grounding(ent)) or (
                has_unambiguous_tech_grounding(ent, text)
            )

            scores: dict[str, int] = {}
            for dkey, tiers in self._domain_patterns.items():
                strong_hits = [is_poly for is_poly, pat in tiers["strong"] if pat.search(text)]
                medium_hits = [is_poly for is_poly, pat in tiers["medium"] if pat.search(text)]
                weak_hits = [is_poly for is_poly, pat in tiers["weak"] if pat.search(text)]

                # Entity-grounding polysemy guard: reject domain score built purely from
                # everyday polysemous words ("agent", "memory", "skills", "vision") when
                # an open discussion/community post lacks any technical anchor.
                all_hits = strong_hits + medium_hits + weak_hits
                if (
                    not tech_grounded
                    and dkey not in ent.domain_hints
                    and not strong_hits
                    and all_hits
                    and all(all_hits)
                ):
                    raw_score = 0
                else:
                    raw_score = 30 * len(strong_hits) + 15 * len(medium_hits) + 8 * len(weak_hits)
                    if dkey in ent.domain_hints:
                        raw_score += 15
                scores[dkey] = max(0, min(100, raw_score - penalty))

            max_score = max(scores.values()) if scores else 0
            matched = sorted(
                [
                    d
                    for d, drule in self._config.domains.items()
                    if scores.get(d, 0) >= drule.match_threshold
                ],
                key=lambda d: (-scores[d], priority_index.get(d, 999), d),
            )
            primary = matched[0] if matched else "general_tech"

            mfg_strong = [
                is_poly for is_poly, pat in self._mfg_patterns["strong"] if pat.search(text)
            ]
            mfg_med = [is_poly for is_poly, pat in self._mfg_patterns["medium"] if pat.search(text)]
            mfg_weak = [is_poly for is_poly, pat in self._mfg_patterns["weak"] if pat.search(text)]
            mfg_all = mfg_strong + mfg_med + mfg_weak
            if (
                not tech_grounded
                and "manufacturing_physical_ai" not in ent.domain_hints
                and not mfg_strong
                and mfg_all
                and all(mfg_all)
            ):
                mfg_raw = 0
            else:
                mfg_raw = 30 * len(mfg_strong) + 15 * len(mfg_med) + 8 * len(mfg_weak)
                if "manufacturing_physical_ai" in ent.domain_hints:
                    mfg_raw += 15
                if (
                    not mfg_strong
                    and "manufacturing_physical_ai" not in ent.domain_hints
                    and "manufacturing_physical_ai" not in matched
                ):
                    mfg_raw = min(mfg_raw, 22)
            mfg_score = max(0, min(100, mfg_raw - penalty))

            ent.is_excluded = exclude_hits > 0
            ent.domain_scores = scores
            ent.primary_domain = primary
            ent.matched_domains = matched
            ent.domain_relevance = max_score
            ent.manufacturing_score = mfg_score
