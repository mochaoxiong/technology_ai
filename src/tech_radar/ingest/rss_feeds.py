"""Curated RSS / Atom feed collector with concurrent fetching and HTML link grounding."""

from __future__ import annotations

import hashlib
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta

import feedparser
from bs4 import BeautifulSoup

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import RssFeedItemConfig, RssFeedsConfig
from tech_radar.ingest.base import (
    SourceCollector,
    classify_http_error,
    elapsed_ms,
    parse_struct_time_utc,
)
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus
from tech_radar.process.grounding import extract_grounded_target_url

_RSS_ACCEPT_HEADERS = {
    "Accept": (
        "application/atom+xml, application/rss+xml, application/xml;q=0.9, "
        "text/xml;q=0.8, */*;q=0.5"
    )
}
_GH_RELEASE_PATH_RE = re.compile(r"^/([^/]+)/([^/]+)/releases(?:/|$)", re.I)
_NOISY_GH_RELEASE_RE = re.compile(
    r"(?:\bbleeding\b|\bnightly\b|\bcanary\b|\bsnapshot\b|\bpre[- ]?release\b|"
    r"[-.](?:alpha|beta|rc|dev)\d*\b|^b\d{4,6}\b)",
    re.I,
)


def _extract_html_summary_and_links(raw_html: str) -> tuple[str, str]:
    """Return (cleaned_summary_text, space_joined_href_urls_and_text) before tag stripping."""
    if not raw_html:
        return "", ""
    soup = BeautifulSoup(raw_html, "html.parser")
    hrefs: list[str] = []
    for a_tag in soup.find_all("a", href=True):
        href = str(a_tag.get("href") or "").strip()
        if href.startswith(("http://", "https://")):
            hrefs.append(href)
    for blk in soup.find_all(["li", "p", "h1", "h2", "h3", "h4", "br"]):
        blk.append(". ")
    text = re.sub(r"\s+", " ", soup.get_text(" ", strip=True)).strip()
    text = re.sub(r"(?:[。！？.!?]\s*)\.\s*", ". ", text)
    body_with_links = f"{text} {' '.join(hrefs)}".strip() if hrefs else text
    return text[:900], body_with_links[:4000]


class RssFeedsCollector(SourceCollector):
    name = "rss_feeds"
    platform = Platform.RSS

    def __init__(self, fetcher: PublicFetchClient, config: RssFeedsConfig) -> None:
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
        age_cutoff = (
            as_of_utc - timedelta(days=self._config.max_age_days)
            if self._config.max_age_days > 0
            else None
        )
        feeds = list(self._config.feeds)
        if not feeds:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.OK_EMPTY,
                started_at_utc=as_of_utc,
                message="0 feeds configured",
            )

        def _fetch_feed(
            fcfg: RssFeedItemConfig,
        ) -> tuple[bool, bool, str | None, list[RawRecord]]:
            now_m = time.monotonic()
            if now_m >= deadline:
                return False, False, f"{fcfg.name}: deadline reached", []
            feed_deadline = min(deadline, now_m + 14.0)
            try:
                resp = self._fetcher.get(
                    fcfg.url,
                    headers=_RSS_ACCEPT_HEADERS,
                    deadline_monotonic=feed_deadline,
                )
            except Exception as exc:
                return False, False, f"{fcfg.name}: {sanitize_error_text(exc)}", []

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                return (
                    False,
                    st == SourceStatus.RATE_LIMITED,
                    f"{fcfg.name}: HTTP {resp.status_code}",
                    [],
                )

            parsed = feedparser.parse(resp.content)
            entries = getattr(parsed, "entries", []) or []
            feed_title = getattr(getattr(parsed, "feed", None), "title", None)
            if getattr(parsed, "bozo", False) and not entries:
                return False, False, f"{fcfg.name}: invalid RSS/Atom XML", []
            if not entries and not feed_title:
                return False, False, f"{fcfg.name}: non-feed HTTP 200 response", []

            feed_records: list[RawRecord] = []
            try:
                feed_host = (urllib.parse.urlparse(fcfg.url).hostname or "").lower().removeprefix(
                    "www."
                )
            except Exception:
                feed_host = ""
            self_hosts = (
                frozenset({feed_host}) if feed_host and feed_host != "github.com" else frozenset()
            )

            is_gh_rel_feed = fcfg.url.rstrip("/").lower().endswith("/releases.atom")
            entry_cap = (
                min(2, self._config.max_entries_per_feed)
                if is_gh_rel_feed
                else (fcfg.max_entries_override or self._config.max_entries_per_feed)
            )
            scan_limit = max(entry_cap, 10) if is_gh_rel_feed else entry_cap
            for entry in entries[:scan_limit]:
                if len(feed_records) >= entry_cap:
                    break
                link = str(getattr(entry, "link", "") or "").strip()
                title = re.sub(r"\s+", " ", str(getattr(entry, "title", "") or "")).strip()
                if not link or not title:
                    continue
                if is_gh_rel_feed and _NOISY_GH_RELEASE_RE.search(title):
                    continue
                pub_at = parse_struct_time_utc(
                    getattr(entry, "published_parsed", None)
                    or getattr(entry, "updated_parsed", None)
                )
                if age_cutoff is not None and pub_at is not None and pub_at < age_cutoff:
                    continue

                content_blocks = getattr(entry, "content", None) or []
                content_html = ""
                if isinstance(content_blocks, list) and content_blocks:
                    first_blk = content_blocks[0]
                    if isinstance(first_blk, dict):
                        content_html = str(first_blk.get("value") or "")
                    else:
                        content_html = str(getattr(first_blk, "value", "") or "")
                summary_html = str(
                    getattr(entry, "summary", "") or getattr(entry, "description", "") or ""
                )
                richer_html = (
                    content_html if len(content_html) > len(summary_html) else summary_html
                )
                summary, body_with_links = _extract_html_summary_and_links(richer_html)
                if is_gh_rel_feed and re.search(r"\bnot a release\b", summary[:120], re.I):
                    continue

                # GitHub releases.atom -> enrich title with repo slug & ground directly
                direct_repo_url: str | None = None
                try:
                    p_link = urllib.parse.urlparse(link)
                    if (p_link.hostname or "").lower() in {"github.com", "www.github.com"}:
                        m_rel = _GH_RELEASE_PATH_RE.match(p_link.path or "")
                        if m_rel:
                            owner, repo = m_rel.group(1), m_rel.group(2)
                            direct_repo_url = f"https://github.com/{owner}/{repo}"
                            if repo.lower() not in title.lower():
                                title = f"{owner}/{repo} 发布 {title}"
                except Exception:
                    direct_repo_url = None

                target_url, linked_gh = extract_grounded_target_url(
                    title=title,
                    body_text=body_with_links,
                    direct_url=direct_repo_url,
                    self_hosts=self_hosts,
                )

                tags = [
                    str(t.get("term")).strip()
                    for t in (getattr(entry, "tags", []) or [])
                    if isinstance(t, dict) and t.get("term")
                ]
                rec_id = hashlib.sha256(link.encode("utf-8")).hexdigest()[:16]
                feed_records.append(
                    RawRecord(
                        source_name=fcfg.name,
                        platform=self.platform,
                        entity_type=EntityType.ARTICLE,
                        source_record_id=rec_id,
                        title=title,
                        url=link,
                        target_url=target_url,
                        linked_github_url=linked_gh,
                        description=summary,
                        authors=[fcfg.name],
                        tags=tags[:10],
                        published_at_utc=pub_at,
                        fetched_at_utc=as_of_utc,
                        is_frontier_source=fcfg.is_frontier_source,
                        domain_hint=fcfg.domain_hint,
                    )
                )
            return True, False, None, feed_records

        workers = max(1, min(self._config.max_workers, len(feeds)))
        ordered_outcomes: list[tuple[int, bool, bool, str | None, list[RawRecord]]] = []
        if workers == 1:
            for idx, fcfg in enumerate(feeds):
                ok_f, rl_f, err_f, recs_f = _fetch_feed(fcfg)
                ordered_outcomes.append((idx, ok_f, rl_f, err_f, recs_f))
        else:
            with ThreadPoolExecutor(max_workers=workers) as pool:
                fut_map = {
                    pool.submit(_fetch_feed, fcfg): idx for idx, fcfg in enumerate(feeds)
                }
                for fut in as_completed(fut_map):
                    idx = fut_map[fut]
                    try:
                        ok_f, rl_f, err_f, recs_f = fut.result()
                    except Exception as exc:
                        ok_f, rl_f, err_f, recs_f = (
                            False,
                            False,
                            f"{feeds[idx].name}: {sanitize_error_text(exc)}",
                            [],
                        )
                    ordered_outcomes.append((idx, ok_f, rl_f, err_f, recs_f))
            ordered_outcomes.sort(key=lambda item: item[0])

        records: list[RawRecord] = []
        feeds_ok = 0
        rate_limited = 0
        errors: list[str] = []
        for _, ok_f, rl_f, err_f, recs_f in ordered_outcomes:
            if ok_f:
                feeds_ok += 1
                records.extend(recs_f)
            if rl_f:
                rate_limited += 1
            if err_f:
                errors.append(err_f)

        if feeds_ok == 0:
            status = SourceStatus.RATE_LIMITED if rate_limited > 0 else SourceStatus.ERROR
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
            else f"{len(records)} items across {feeds_ok} feeds",
            started_at_utc=as_of_utc,
        )
