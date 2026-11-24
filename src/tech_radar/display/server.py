"""Local read-only HTTP preview server (127.0.0.1 only, path-traversal safe)."""

from __future__ import annotations

import mimetypes
import posixpath
import urllib.parse
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

_EXTRA_MIME = {
    ".js": "application/javascript; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".html": "text/html; charset=utf-8",
    ".md": "text/markdown; charset=utf-8",
    ".svg": "image/svg+xml",
}


def resolve_site_asset(site_root: Path, url_path: str, base_path: str = "") -> Path | None:
    """Resolve URL path safely inside site_root, preventing traversal outside site_root."""
    root = site_root.resolve()
    parsed_path = urllib.parse.urlparse(url_path).path
    if base_path:
        norm_base = "/" + base_path.strip("/")
        if parsed_path == norm_base:
            parsed_path = "/"
        elif parsed_path.startswith(norm_base + "/"):
            parsed_path = parsed_path[len(norm_base) :]
        else:
            return None

    clean_rel = posixpath.normpath(urllib.parse.unquote(parsed_path)).lstrip("/")
    if clean_rel in {"", "."}:
        clean_rel = "index.html"

    candidate = (root / clean_rel).resolve()
    if not candidate.is_relative_to(root):
        return None
    if candidate.is_dir():
        candidate = (candidate / "index.html").resolve()
        if not candidate.is_relative_to(root):
            return None
    if not candidate.is_file():
        return None
    return candidate


def create_preview_server(
    site_dir: Path,
    *,
    port: int = 8787,
    base_path: str = "",
) -> ThreadingHTTPServer:
    root = site_dir.resolve()

    class _Handler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            resolved = resolve_site_asset(root, self.path, base_path=base_path)
            if resolved is None:
                self.send_error(HTTPStatus.NOT_FOUND, "Not Found")
                return
            data = resolved.read_bytes()
            ext = resolved.suffix.lower()
            ctype = (
                _EXTRA_MIME.get(ext)
                or mimetypes.guess_type(str(resolved))[0]
                or "application/octet-stream"
            )
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(data)

        def log_message(self, format: str, *args: object) -> None:
            return

    return ThreadingHTTPServer(("127.0.0.1", port), _Handler)
