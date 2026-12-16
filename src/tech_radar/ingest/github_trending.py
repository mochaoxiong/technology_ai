"""GitHub Trending HTML collector (daily & weekly bounded period deltas)."""

from __future__ import annotations

import re
import time
import urllib.parse
from datetime import datetime

from bs4 import BeautifulSoup

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import GitHubTrendingConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus

_INT_RE = re.compile(r"[\d,]+")
_PERIOD_STARS_RE = re.compile(r"([\d,]+)\s+stars?\s+(today|this week|this month)", re.IGNORECASE)


def _parse_int(text: str) -> float | None:
    m = _INT_RE.search(text or "")
    if not m:
        return None
    try:
        return float(int(m.group(0).replace(",", "")))
    except ValueError:
        return None


class GitHubTrendingCollector(SourceCollector):
    name = "github_trending"
    platform = Platform.GITHUB

    def __init__(self, fetcher: PublicFetchClient, config: GitHubTrendingConfig) -> None:
        super().__init__(fetcher)
        self._config = config

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = time.monotonic()
        if not self._config.enabled:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                started_at_utc=as_of_utc,
                message="Disabled in config",
            )

        deadline = start_mono + self._config.deadline_seconds
        by_slug: dict[str, RawRecord] = {}
        queries_total = 0
        queries_ok = 0
        schema_changed_hits = 0
        rate_limited_hits = 0
        errors: list[str] = []

        for since in self._config.since:
            # For monthly trending, scan all-languages ("") only to capture mainstream giants fast
            langs_for_since = [""] if since == "monthly" else self._config.languages
            for lang in langs_for_since:
                if time.monotonic() >= deadline:
                    errors.append("deadline reached")
                    break
                queries_total += 1
                lang_part = f"/{urllib.parse.quote(lang)}" if lang else ""
                url = f"https://github.com/trending{lang_part}?since={urllib.parse.quote(since)}"
                try:
                    resp = self._fetcher.get(url, deadline_monotonic=deadline)
                except Exception as exc:
                    errors.append(sanitize_error_text(exc))
                    continue

                if resp.status_code != 200:
                    st = classify_http_error(resp.status_code, resp.text)
                    if st == SourceStatus.RATE_LIMITED:
                        rate_limited_hits += 1
                    errors.append(f"HTTP {resp.status_code} ({since}/{lang or 'all'})")
                    continue

                html = resp.text
                soup = BeautifulSoup(html, "html.parser")
                articles = soup.select("article.Box-row")
                if not articles:
                    lower = html.lower()
                    if "it looks like we don\u2019t have any trending" in lower or (
                        "trending repositories" in lower and "blankslate" in lower
                    ):
                        queries_ok += 1
                        continue
                    schema_changed_hits += 1
                    errors.append(f"schema_changed on {since}/{lang or 'all'}")
                    continue

                queries_ok += 1
                for art in articles[: self._config.max_items_per_query]:
                    parsed = self._parse_article(art, since=since, as_of_utc=as_of_utc)
                    if parsed is None:
                        continue
                    slug = parsed.github_slug or parsed.source_record_id
                    if slug in by_slug:
                        existing = by_slug[slug]
                        existing.metrics.update(parsed.metrics)
                        if parsed.language and not existing.language:
                            existing.language = parsed.language
                        if parsed.description and not existing.description:
                            existing.description = parsed.description
                    else:
                        by_slug[slug] = parsed

        records = list(by_slug.values())
        if queries_ok == 0:
            if rate_limited_hits > 0 and rate_limited_hits == queries_total:
                status = SourceStatus.RATE_LIMITED
            elif schema_changed_hits > 0:
                status = SourceStatus.SCHEMA_CHANGED
            else:
                status = SourceStatus.ERROR
        elif errors:
            status = SourceStatus.PARTIAL
        elif not records:
            status = SourceStatus.OK_EMPTY
        else:
            status = SourceStatus.OK

        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=records,
            duration_ms=elapsed_ms(start_mono),
            message="; ".join(errors[:4])
            if errors
            else f"{len(records)} repos across {queries_ok} pages",
            started_at_utc=as_of_utc,
        )

    def _parse_article(
        self, art: BeautifulSoup, *, since: str, as_of_utc: datetime
    ) -> RawRecord | None:
        link = art.select_one("h2 a[href]")
        if not link:
            return None
        href = str(link.get("href") or "").strip()
        parts = [p for p in href.strip("/").split("/") if p]
        if len(parts) < 2:
            return None
        slug = f"{parts[0]}/{parts[1]}"
        desc_el = art.select_one("p")
        description = desc_el.get_text(" ", strip=True) if desc_el else ""
        lang_el = art.select_one('span[itemprop="programmingLanguage"]')
        language = lang_el.get_text(strip=True) if lang_el else None

        metrics: dict[str, float] = {}
        slug_lower = slug.lower()
        for a_tag in art.select("a[href]"):
            a_href = str(a_tag.get("href") or "").lower()
            if a_href.endswith(f"{slug_lower}/stargazers") or a_href.endswith("/stargazers"):
                val = _parse_int(a_tag.get_text(" ", strip=True))
                if val is not None:
                    metrics["stars_total"] = val
            elif a_href.endswith(f"{slug_lower}/forks") or a_href.endswith("/forks"):
                val = _parse_int(a_tag.get_text(" ", strip=True))
                if val is not None:
                    metrics["forks"] = val

        for span in art.select("span.d-inline-block.float-sm-right, span.float-sm-right"):
            m = _PERIOD_STARS_RE.search(span.get_text(" ", strip=True))
            if m:
                val = float(int(m.group(1).replace(",", "")))
                period_word = m.group(2).lower()
                if period_word == "today" or since == "daily":
                    metrics["stars_24h"] = val
                elif period_word == "this week" or since == "weekly":
                    metrics["stars_7d"] = val
                elif period_word == "this month" or since == "monthly":
                    metrics["stars_30d"] = val

        return RawRecord(
            source_name=self.name,
            platform=self.platform,
            entity_type=EntityType.REPO,
            source_record_id=slug.lower(),
            title=slug,
            url=f"https://github.com/{slug}",
            description=description,
            language=language,
            fetched_at_utc=as_of_utc,
            github_slug=slug,
            metrics=metrics,
        )
