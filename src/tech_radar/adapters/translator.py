"""Cached Chinese translation adapter using hardened PublicFetchClient."""

from __future__ import annotations

import hashlib
import json
import re
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime

from tech_radar.adapters.http_fetch import PublicFetchClient
from tech_radar.storage.sqlite_store import SqliteStore

_CJK_RE = re.compile(r"[\u4e00-\u9fff]")
_ASCII_ALPHA_RE = re.compile(r"[A-Za-z]")


def needs_chinese_translation(text: str) -> bool:
    """Return True if text is predominantly non-Chinese prose worth translating."""
    s = (text or "").strip()
    if not s:
        return False
    ascii_cnt = len(_ASCII_ALPHA_RE.findall(s))
    if ascii_cnt < 18:
        return False
    cjk_cnt = len(_CJK_RE.findall(s))
    return (cjk_cnt / max(1, len(s))) < 0.18


def text_hash_key(text: str) -> str:
    return hashlib.sha256(text.strip().encode("utf-8")).hexdigest()[:24]


class ChineseTranslator:
    """Translates English technical summaries to Chinese with SQLite caching."""

    def __init__(self, fetcher: PublicFetchClient) -> None:
        self._fetcher = fetcher

    def _translate_via_gtx(self, text: str, deadline_monotonic: float) -> str | None:
        q = urllib.parse.quote(text[:1100])
        url = (
            "https://translate.googleapis.com/translate_a/single"
            f"?client=gtx&sl=auto&tl=zh-CN&dt=t&q={q}"
        )
        resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
        if resp.status_code != 200:
            return None
        data = json.loads(resp.text)
        if not isinstance(data, list) or not data or not isinstance(data[0], list):
            return None
        parts = [str(seg[0]) for seg in data[0] if isinstance(seg, list) and seg and seg[0]]
        joined = "".join(parts).strip()
        return joined or None

    def _translate_via_mymemory(self, text: str, deadline_monotonic: float) -> str | None:
        params = urllib.parse.urlencode({"q": text[:480], "langpair": "en|zh-CN"})
        url = f"https://api.mymemory.translated.net/get?{params}"
        resp = self._fetcher.get(url, deadline_monotonic=deadline_monotonic)
        if resp.status_code != 200:
            return None
        data = json.loads(resp.text)
        translated = str((data.get("responseData") or {}).get("translatedText") or "").strip()
        if not translated or "MYMEMORY WARNING" in translated.upper():
            return None
        return translated

    def _fetch_translation(self, text: str, deadline_monotonic: float) -> tuple[str, str] | None:
        if time.monotonic() >= deadline_monotonic:
            return None
        try:
            res = self._translate_via_gtx(text, deadline_monotonic)
            if res:
                return res, "gtx"
        except Exception:
            pass
        if time.monotonic() >= deadline_monotonic:
            return None
        try:
            res = self._translate_via_mymemory(text, deadline_monotonic)
            if res:
                return res, "mymemory"
        except Exception:
            pass
        return None

    def translate_batch(
        self,
        *,
        items: dict[str, str],
        store: SqliteStore,
        now_utc: datetime,
        deadline_seconds: float = 25.0,
    ) -> dict[str, str]:
        """Translate key -> English text into Chinese, checking SQLite cache first."""
        results: dict[str, str] = {}
        pending: list[tuple[str, str, str]] = []  # (key, hash, source_text)

        for key, raw_text in items.items():
            cleaned = (raw_text or "").strip()
            if not needs_chinese_translation(cleaned):
                continue
            thash = text_hash_key(cleaned)
            cached = store.get_translation_cache(thash, "zh-CN")
            if cached is not None:
                results[key] = cached
            else:
                pending.append((key, thash, cleaned))

        if not pending:
            return results

        deadline = time.monotonic() + deadline_seconds
        to_cache: list[tuple[str, str, str]] = []  # (thash, zh_text, provider)
        consecutive_failures = 0

        with ThreadPoolExecutor(max_workers=5) as pool:
            fut_map = {
                pool.submit(self._fetch_translation, src, deadline): (key, thash)
                for key, thash, src in pending
            }
            for fut in as_completed(fut_map):
                key, thash = fut_map[fut]
                try:
                    out = fut.result()
                except Exception:
                    out = None
                if out is None:
                    consecutive_failures += 1
                    if consecutive_failures >= 5:
                        for rem in fut_map:
                            rem.cancel()
                        break
                    continue
                consecutive_failures = 0
                zh_text, provider = out
                results[key] = zh_text
                to_cache.append((thash, zh_text, provider))

        for thash, zh_text, provider in to_cache:
            store.put_translation_cache(
                text_hash=thash,
                target_lang="zh-CN",
                translated_text=zh_text,
                provider=provider,
                created_at_utc=now_utc,
            )
        return results
