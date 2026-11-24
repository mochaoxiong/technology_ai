"""Deterministic 5-domain classification and manufacturing relevance scoring."""

from __future__ import annotations

import re

from tech_radar.config import DomainsConfig
from tech_radar.models import CanonicalEntity


def _compile_kw_pattern(keyword: str) -> re.Pattern[str]:
    kw = keyword.strip().lower()
    escaped = re.escape(kw)
    # Word boundaries on alphanumeric edges prevent substring hits (e.g. 'mes' in 'times')
    prefix = r"\b" if kw and kw[0].isalnum() else ""
    suffix = r"\b" if kw and kw[-1].isalnum() else ""
    return re.compile(f"{prefix}{escaped}{suffix}", re.IGNORECASE)


class DomainClassifier:
    """Pre-compiled deterministic classifier over the 5 radar domains."""

    def __init__(self, config: DomainsConfig) -> None:
        self._config = config
        self._domain_patterns: dict[str, dict[str, list[re.Pattern[str]]]] = {}
        for dkey, drule in config.domains.items():
            self._domain_patterns[dkey] = {
                "strong": [_compile_kw_pattern(k) for k in drule.strong_keywords],
                "medium": [_compile_kw_pattern(k) for k in drule.medium_keywords],
                "weak": [_compile_kw_pattern(k) for k in drule.weak_keywords],
            }
        self._mfg_patterns = {
            "strong": [_compile_kw_pattern(k) for k in config.manufacturing_relevance_terms.strong],
            "medium": [_compile_kw_pattern(k) for k in config.manufacturing_relevance_terms.medium],
            "weak": [_compile_kw_pattern(k) for k in config.manufacturing_relevance_terms.weak],
        }
        self._exclude_patterns = [_compile_kw_pattern(k) for k in config.exclude_keywords]
        self._frontier_patterns = [_compile_kw_pattern(k) for k in config.frontier_keywords]

    def count_frontier_hits(self, ent: CanonicalEntity) -> int:
        text = self._entity_text(ent)
        return sum(1 for pat in self._frontier_patterns if pat.search(text))

    @staticmethod
    def _entity_text(ent: CanonicalEntity) -> str:
        parts = [ent.title, ent.description, " ".join(ent.tags)]
        if ent.language:
            parts.append(ent.language)
        return " \n ".join(parts)

    def classify(self, entities: list[CanonicalEntity]) -> None:
        priority_index = {d: idx for idx, d in enumerate(self._config.tie_break_priority)}
        for ent in entities:
            text = self._entity_text(ent)
            exclude_hits = sum(1 for pat in self._exclude_patterns if pat.search(text))
            penalty = exclude_hits * 60

            scores: dict[str, int] = {}
            for dkey, tiers in self._domain_patterns.items():
                raw_score = 0
                raw_score += sum(30 for pat in tiers["strong"] if pat.search(text))
                raw_score += sum(15 for pat in tiers["medium"] if pat.search(text))
                raw_score += sum(8 for pat in tiers["weak"] if pat.search(text))
                if dkey in ent.domain_hints:
                    raw_score += 25
                scores[dkey] = max(0, min(100, raw_score - penalty))

            max_score = max(scores.values()) if scores else 0
            # Deterministic tie-breaking by tie_break_priority
            primary = min(
                scores.keys(),
                key=lambda d: (-scores[d], priority_index.get(d, 999), d),
            )
            matched = [d for d in self._config.tie_break_priority if scores.get(d, 0) >= 25]

            mfg_raw = 0
            mfg_raw += sum(30 for pat in self._mfg_patterns["strong"] if pat.search(text))
            mfg_raw += sum(15 for pat in self._mfg_patterns["medium"] if pat.search(text))
            mfg_raw += sum(8 for pat in self._mfg_patterns["weak"] if pat.search(text))
            if "manufacturing_physical_ai" in ent.domain_hints:
                mfg_raw += 20
            mfg_score = max(0, min(100, mfg_raw - penalty))

            ent.domain_scores = scores
            ent.primary_domain = primary
            ent.matched_domains = matched
            ent.domain_relevance = max_score
            ent.manufacturing_score = mfg_score
