"""Compliant Subreddit collector supporting official OAuth2 (CI-safe) and paced public JSON."""

from __future__ import annotations

import base64
import json
import re
import time
import urllib.parse
from collections.abc import Callable
from datetime import UTC, datetime

from tech_radar.adapters.http_fetch import PublicFetchClient, sanitize_error_text
from tech_radar.config import RedditConfig
from tech_radar.ingest.base import SourceCollector, classify_http_error, elapsed_ms
from tech_radar.models import EntityType, Platform, RawRecord, SourceResult, SourceStatus
from tech_radar.process.grounding import contains_link_shortener, extract_grounded_target_url

_NOISY_FLAIR_RE = re.compile(
    r"\b(?:meme|memes|funny|humor|humour|shitpost|joke|jokes|off[- ]topic|rant|meta)\b",
    re.I,
)
_VALID_SUB_RE = re.compile(r"^[A-Za-z0-9_]{2,32}$")

_SUBREDDIT_DOMAIN_HINTS: dict[str, str] = {
    "localllama": "edge_inference",
    "machinelearning": "ml_dl_core",
    "computervision": "multimodal_vision",
    "robotics": "manufacturing_physical_ai",
    "plc": "manufacturing_physical_ai",
    "rag": "data_knowledge",
    "kubernetes": "systems_devtools",
}


class RedditCollector(SourceCollector):
    """Collects top technical discussions from curated subreddits with Entity Grounding."""

    name = "reddit"
    platform = Platform.REDDIT

    def __init__(
        self,
        fetcher: PublicFetchClient,
        config: RedditConfig,
        *,
        client_id: str | None = None,
        client_secret: str | None = None,
        clock: Callable[[], float] = time.monotonic,
        sleeper: Callable[[float], None] = time.sleep,
    ) -> None:
        super().__init__(fetcher)
        self._config = config
        self._client_id = client_id
        self._client_secret = client_secret
        self._clock = clock
        self._sleeper = sleeper

    def _resolve_mode(self) -> str:
        if not self._config.enabled:
            return "disabled"
        mode = self._config.mode.strip().lower()
        if mode == "auto":
            if self._client_id and self._client_secret:
                return "oauth"
            if self._config.allow_public_json:
                return "public_json"
            return "disabled"
        if mode == "oauth":
            return "oauth" if (self._client_id and self._client_secret) else "missing_oauth"
        if mode == "public_json":
            return "public_json"
        return f"unsupported:{mode}"

    def _acquire_oauth_token(self, deadline: float) -> tuple[str | None, SourceStatus | None, str]:
        assert self._client_id and self._client_secret
        raw_creds = f"{self._client_id}:{self._client_secret}".encode()
        basic_b64 = base64.b64encode(raw_creds).decode("ascii")
        token_host = (
            urllib.parse.urlparse(self._config.oauth_token_url).hostname or ""
        ).lower()
        try:
            resp = self._fetcher.post_form(
                self._config.oauth_token_url,
                form_body={"grant_type": "client_credentials"},
                auth_header=f"Basic {basic_b64}",
                allowed_auth_host=token_host,
                deadline_monotonic=deadline,
            )
        except Exception as exc:
            return None, SourceStatus.ERROR, f"OAuth token error: {sanitize_error_text(exc)}"

        if resp.status_code != 200:
            st = classify_http_error(resp.status_code, resp.text)
            return None, st, f"Reddit OAuth HTTP {resp.status_code}"

        try:
            payload = json.loads(resp.text)
        except Exception as exc:
            return None, SourceStatus.SCHEMA_CHANGED, f"Invalid OAuth JSON: {exc}"

        token = str(payload.get("access_token") or "").strip() if isinstance(payload, dict) else ""
        if not token:
            return None, SourceStatus.ERROR, "Reddit OAuth response missing access_token"
        return token, None, ""

    def collect(self, as_of_utc: datetime) -> SourceResult:
        start_mono = self._clock()
        mode = self._resolve_mode()
        if mode == "disabled":
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                duration_ms=elapsed_ms(start_mono) if self._clock is time.monotonic else 0,
                message=(
                    "Disabled: configure REDDIT_CLIENT_ID + REDDIT_CLIENT_SECRET for CI OAuth, "
                    "or set sources.yaml reddit.allow_public_json=true for local paced runs"
                ),
                started_at_utc=as_of_utc,
            )
        if mode == "missing_oauth":
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                message="REDDIT_CLIENT_ID or REDDIT_CLIENT_SECRET missing for oauth mode",
                started_at_utc=as_of_utc,
            )
        if mode.startswith("unsupported:"):
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                message=f"Unsupported Reddit mode: {mode.split(':', 1)[1]}",
                started_at_utc=as_of_utc,
            )

        subs = [s.strip() for s in self._config.subreddits if _VALID_SUB_RE.match(s.strip())]
        if not subs:
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=SourceStatus.DISABLED,
                message="Disabled: reddit.subreddits is empty",
                started_at_utc=as_of_utc,
            )

        deadline = start_mono + self._config.deadline_seconds
        http_deadline = time.monotonic() + self._config.deadline_seconds
        access_token: str | None = None
        oauth_host = (urllib.parse.urlparse(self._config.oauth_base_url).hostname or "").lower()

        if mode == "oauth":
            access_token, err_status, err_msg = self._acquire_oauth_token(http_deadline)
            if access_token is None:
                return SourceResult(
                    source_name=self.name,
                    platform=self.platform,
                    status=err_status or SourceStatus.ERROR,
                    duration_ms=max(0, int((self._clock() - start_mono) * 1000)),
                    message=err_msg,
                    started_at_utc=as_of_utc,
                )

        sort = self._config.sort.strip().lower()
        if sort not in {"hot", "top", "new", "rising"}:
            sort = "hot"

        by_id: dict[str, RawRecord] = {}
        ok_subs = 0
        schema_errors = 0
        errors: list[str] = []
        last_req_at: float | None = None

        for sub in subs:
            now_mono = self._clock()
            if now_mono >= deadline:
                errors.append(f"r/{sub}: deadline exceeded")
                break

            if mode == "public_json" and last_req_at is not None:
                wait_s = self._config.min_interval_seconds - (now_mono - last_req_at)
                if wait_s > 0:
                    if now_mono + wait_s >= deadline:
                        errors.append(f"r/{sub}: deadline exceeded before rate spacing")
                        break
                    self._sleeper(wait_s)

            params_dict = {"limit": str(self._config.per_subreddit), "raw_json": "1"}
            if sort == "top":
                params_dict["t"] = "week"
            query_str = urllib.parse.urlencode(params_dict)

            if mode == "oauth":
                url = f"{self._config.oauth_base_url.rstrip('/')}/r/{sub}/{sort}?{query_str}"
                req_kwargs = {
                    "bearer_token": access_token,
                    "allowed_bearer_host": oauth_host,
                    "deadline_monotonic": http_deadline,
                }
            else:
                url = f"{self._config.public_base_url.rstrip('/')}/r/{sub}/{sort}.json?{query_str}"
                req_kwargs = {"deadline_monotonic": http_deadline}

            last_req_at = self._clock()
            try:
                resp = self._fetcher.get(url, **req_kwargs)
            except Exception as exc:
                errors.append(f"r/{sub}: {sanitize_error_text(exc)}")
                continue

            if resp.status_code != 200:
                st = classify_http_error(resp.status_code, resp.text)
                if st == SourceStatus.RATE_LIMITED and ok_subs == 0:
                    return SourceResult(
                        source_name=self.name,
                        platform=self.platform,
                        status=SourceStatus.RATE_LIMITED,
                        duration_ms=max(0, int((self._clock() - start_mono) * 1000)),
                        message=f"Reddit HTTP {resp.status_code} ({mode})",
                        started_at_utc=as_of_utc,
                    )
                errors.append(f"r/{sub}: HTTP {resp.status_code}")
                continue

            try:
                payload = json.loads(resp.text)
            except Exception as exc:
                schema_errors += 1
                errors.append(f"r/{sub}: invalid JSON ({exc})")
                continue

            listing_data = payload.get("data") if isinstance(payload, dict) else None
            children = listing_data.get("children") if isinstance(listing_data, dict) else None
            if not isinstance(children, list):
                schema_errors += 1
                errors.append(f"r/{sub}: missing data.children listing")
                continue

            ok_subs += 1
            for child in children:
                if not isinstance(child, dict):
                    continue
                post = child.get("data")
                if not isinstance(post, dict):
                    continue
                if (
                    bool(post.get("stickied"))
                    or bool(post.get("pinned"))
                    or bool(post.get("over_18"))
                    or bool(post.get("quarantine"))
                    or bool(post.get("promoted"))
                ):
                    continue

                pid = str(post.get("id") or "").strip()
                title = str(post.get("title") or "").strip()
                ups = int(post.get("ups") or post.get("score") or 0)
                comments = int(post.get("num_comments") or 0)
                if not pid or not title or ups < self._config.min_upvotes:
                    continue

                flair = str(post.get("link_flair_text") or "").strip()
                if flair and _NOISY_FLAIR_RE.search(flair):
                    continue

                selftext = str(post.get("selftext") or "").strip()
                is_self = bool(post.get("is_self"))
                ext_raw = (
                    ""
                    if is_self
                    else str(post.get("url_overridden_by_dest") or post.get("url") or "").strip()
                )

                if (
                    contains_link_shortener(title)
                    or contains_link_shortener(selftext[:1000])
                    or contains_link_shortener(ext_raw)
                ):
                    continue

                permalink = str(post.get("permalink") or "").strip()
                disc_url = (
                    f"https://www.reddit.com{permalink}"
                    if permalink.startswith("/")
                    else f"https://www.reddit.com/r/{sub}/comments/{pid}"
                )

                target_url, linked_gh = extract_grounded_target_url(
                    title=title,
                    body_text=selftext[:4000],
                    direct_url=ext_raw or None,
                )

                created_utc = post.get("created_utc")
                pub_at: datetime | None = None
                if isinstance(created_utc, (int, float)) and 946684800 < created_utc < 4102444800:
                    pub_at = datetime.fromtimestamp(float(created_utc), tz=UTC)

                author = str(post.get("author") or "").strip()
                if author.lower() in {"[deleted]", "automoderator"}:
                    author = ""

                sub_clean = str(post.get("subreddit") or sub).strip()
                tags = [f"r/{sub_clean}"]
                if flair and len(flair) <= 32:
                    tags.append(flair)

                rec = RawRecord(
                    source_name=f"reddit_{mode}",
                    platform=self.platform,
                    entity_type=EntityType.DISCUSSION,
                    source_record_id=pid,
                    title=title,
                    url=disc_url,
                    target_url=target_url,
                    linked_github_url=linked_gh,
                    description=selftext[:600],
                    authors=[f"u/{author}"] if author else [],
                    tags=tags,
                    published_at_utc=pub_at,
                    created_at_utc=pub_at,
                    fetched_at_utc=as_of_utc,
                    domain_hint=_SUBREDDIT_DOMAIN_HINTS.get(sub_clean.lower()),
                    metrics={
                        "points": float(ups),
                        "num_comments": float(comments),
                    },
                )
                prev = by_id.get(pid)
                if prev is None or ups > prev.metrics.get("points", 0.0):
                    by_id[pid] = rec

        duration_ms = max(0, int((self._clock() - start_mono) * 1000))
        if ok_subs == 0:
            status = SourceStatus.SCHEMA_CHANGED if schema_errors > 0 else SourceStatus.ERROR
            return SourceResult(
                source_name=self.name,
                platform=self.platform,
                status=status,
                duration_ms=duration_ms,
                message="; ".join(errors[:3]) or f"No subreddits succeeded ({mode})",
                started_at_utc=as_of_utc,
            )

        sorted_records = sorted(
            by_id.values(),
            key=lambda r: (
                -r.metrics.get("points", 0.0),
                -r.metrics.get("num_comments", 0.0),
                r.source_record_id,
            ),
        )[: self._config.max_items]

        status = (
            SourceStatus.PARTIAL
            if errors
            else (SourceStatus.OK if sorted_records else SourceStatus.OK_EMPTY)
        )
        return SourceResult(
            source_name=self.name,
            platform=self.platform,
            status=status,
            records=sorted_records,
            duration_ms=duration_ms,
            message="; ".join(errors[:3])
            if errors
            else f"{len(sorted_records)} Reddit threads ({mode})",
            started_at_utc=as_of_utc,
        )
