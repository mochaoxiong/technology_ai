"""Safe build-time Markdown -> typed JSON Block AST compiler (INV-10 / HUB-06).

Uses markdown-it-py (`commonmark` preset + `table` + `strikethrough`, `html=False`) and
`SyntaxTreeNode` allowlist traversal so the browser renders strictly through safe DOM APIs
(`createElement` / `textContent`) with zero `innerHTML`, zero raw HTML, and zero dynamic `<img>`.
"""

from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from typing import Any

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

from tech_hub.models import TocItem, is_safe_http_url

MAX_AST_DEPTH = 16
_FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
_HTML_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_TABLE_BR_RE = re.compile(r"<br\s*/?>", re.IGNORECASE)
_CALLOUT_RE = re.compile(r"^\[!(NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*(.*)$", re.IGNORECASE)
_NON_SLUG_RE = re.compile(r"[^\w\u4e00-\u9fff-]+", re.UNICODE)
_BR_SENTINEL = "\u241e"  # ASCII Record Separator graphic placeholder for table <br>


@dataclass
class CompiledMarkdown:
    first_h1: str
    toc: list[TocItem]
    blocks: list[dict[str, Any]]
    headings: list[str]
    reading_minutes: int
    plain_word_count: int


def _create_md_parser() -> MarkdownIt:
    # Explicitly avoid "gfm-like" preset because it requires optional linkify-it-py.
    return MarkdownIt("commonmark", {"html": False, "breaks": False}).enable(
        ["table", "strikethrough"]
    )


_INLINE_CODE_RE = re.compile(r"(`+)(?:(?!\1).)+?\1")


def _strip_comments_outside_inline_code(line: str) -> tuple[str, bool]:
    """Strip <!-- ... --> outside inline backtick code spans; return (cleaned, opened_multiline)."""
    out: list[str] = []
    pos = 0
    opened_multiline = False
    for m in _INLINE_CODE_RE.finditer(line):
        seg = _HTML_COMMENT_RE.sub("", line[pos : m.start()])
        c_idx = seg.find("<!--")
        if c_idx != -1:
            out.append(seg[:c_idx])
            return "".join(out), True
        out.append(seg)
        out.append(m.group(0))
        pos = m.end()
    tail = _HTML_COMMENT_RE.sub("", line[pos:])
    c_idx = tail.find("<!--")
    if c_idx != -1:
        out.append(tail[:c_idx])
        opened_multiline = True
    else:
        out.append(tail)
    return "".join(out), opened_multiline


def preprocess_markdown(raw_md: str) -> str:
    """Strip HTML comments outside code fences/spans and normalize <br> inside GFM table rows."""
    lines = raw_md.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    out: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    in_html_comment = False

    for line in lines:
        m = _FENCE_RE.match(line)
        if m and not in_html_comment:
            marker = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            elif marker[0] == fence_char and len(marker) >= fence_len and line.strip() == marker:
                in_fence = False
                fence_char = ""
                fence_len = 0
            out.append(line)
            continue

        if in_fence:
            out.append(line)
            continue

        cur = line
        if in_html_comment:
            end_idx = cur.find("-->")
            if end_idx == -1:
                continue
            cur = cur[end_idx + 3 :]
            in_html_comment = False

        cur, in_html_comment = _strip_comments_outside_inline_code(cur)

        # Normalize <br> inside pipe-table rows into sentinel converted to AST hardbreak
        if "|" in cur and "<br" in cur.lower():
            cur = _TABLE_BR_RE.sub(_BR_SENTINEL, cur)

        out.append(cur)

    return "\n".join(out)


def _slugify_heading(text: str, seen: dict[str, int]) -> str:
    base = _NON_SLUG_RE.sub("-", text.strip().lower()).strip("-")
    base = re.sub(r"-{2,}", "-", base) or "section"
    base = base[:64].rstrip("-") or "section"
    count = seen.get(base, 0) + 1
    seen[base] = count
    return base if count == 1 else f"{base}-{count}"


def _extract_plain_text(inlines: list[dict[str, Any]]) -> str:
    parts: list[str] = []
    for node in inlines:
        ntype = node.get("type")
        if ntype in {"text", "code"}:
            parts.append(str(node.get("text") or ""))
        elif ntype in {"strong", "em", "del", "link"}:
            parts.append(_extract_plain_text(node.get("children") or []))
        elif ntype == "hardbreak":
            parts.append(" ")
        elif ntype == "figure_inline":
            parts.append(str(node.get("alt") or ""))
    return "".join(parts).strip()


def _split_br_text(text: str) -> list[dict[str, Any]]:
    if _BR_SENTINEL not in text:
        return [{"type": "text", "text": text}] if text else []
    parts = text.split(_BR_SENTINEL)
    nodes: list[dict[str, Any]] = []
    for idx, part in enumerate(parts):
        if idx > 0:
            nodes.append({"type": "hardbreak"})
        if part:
            nodes.append({"type": "text", "text": part})
    return nodes


@dataclass
class _CompilerState:
    seen_slugs: dict[str, int] = field(default_factory=dict)
    toc: list[TocItem] = field(default_factory=list)
    headings: list[str] = field(default_factory=list)
    first_h1: str = ""
    plain_chunks: list[str] = field(default_factory=list)


def _compile_inlines(children: list[SyntaxTreeNode], depth: int) -> list[dict[str, Any]]:
    if depth > MAX_AST_DEPTH:
        return [{"type": "text", "text": "".join(c.content for c in children if c.content)}]

    result: list[dict[str, Any]] = []
    for node in children:
        ntype = node.type
        if ntype == "text":
            result.extend(_split_br_text(node.content))
        elif ntype == "code_inline":
            result.append({"type": "code", "text": node.content})
        elif ntype == "softbreak":
            result.append({"type": "text", "text": " "})
        elif ntype == "hardbreak":
            result.append({"type": "hardbreak"})
        elif ntype == "strong":
            result.append(
                {"type": "strong", "children": _compile_inlines(node.children, depth + 1)}
            )
        elif ntype == "em":
            result.append({"type": "em", "children": _compile_inlines(node.children, depth + 1)})
        elif ntype == "s":
            result.append({"type": "del", "children": _compile_inlines(node.children, depth + 1)})
        elif ntype == "link":
            href = str(node.attrGet("href") or "").strip()
            inner = _compile_inlines(node.children, depth + 1)
            if is_safe_http_url(href):
                result.append({"type": "link", "href": href, "children": inner})
            else:
                # Degrade non-http(s) links (javascript:, data:, relative #) safely to text
                result.extend(inner)
        elif ntype == "image":
            alt = _extract_plain_text(_compile_inlines(node.children, depth + 1)) or str(
                node.content or "附图"
            )
            src = str(node.attrGet("src") or "").strip()
            result.append(
                {
                    "type": "figure_inline",
                    "alt": alt,
                    "url": src if is_safe_http_url(src) else "",
                    "src_hint": src,
                }
            )
        elif ntype == "html_inline":
            # Raw HTML never executes; strip harmless <br> or degrade to literal text
            if _TABLE_BR_RE.fullmatch(node.content.strip()):
                result.append({"type": "hardbreak"})
            elif node.content:
                result.append({"type": "text", "text": node.content})
        elif node.children:
            result.extend(_compile_inlines(node.children, depth + 1))
        elif node.content:
            result.extend(_split_br_text(node.content))

    return result


def _extract_align(cell: SyntaxTreeNode) -> str:
    style = str(cell.attrGet("style") or "").lower()
    if "right" in style:
        return "right"
    if "center" in style:
        return "center"
    return "left"


def _compile_table(node: SyntaxTreeNode, state: _CompilerState, depth: int) -> dict[str, Any]:
    headers: list[dict[str, Any]] = []
    rows: list[list[dict[str, Any]]] = []
    for section in node.children:
        if section.type == "thead":
            for tr in section.children:
                if tr.type != "tr":
                    continue
                for th in tr.children:
                    inlines = _compile_inlines(
                        th.children[0].children
                        if th.children and th.children[0].type == "inline"
                        else th.children,
                        depth + 1,
                    )
                    txt = _extract_plain_text(inlines)
                    if txt:
                        state.plain_chunks.append(txt)
                    headers.append({"inlines": inlines, "align": _extract_align(th)})
        elif section.type == "tbody":
            for tr in section.children:
                if tr.type != "tr":
                    continue
                row_cells: list[dict[str, Any]] = []
                for td in tr.children:
                    inlines = _compile_inlines(
                        td.children[0].children
                        if td.children and td.children[0].type == "inline"
                        else td.children,
                        depth + 1,
                    )
                    txt = _extract_plain_text(inlines)
                    if txt:
                        state.plain_chunks.append(txt)
                    row_cells.append({"inlines": inlines, "align": _extract_align(td)})
                if row_cells:
                    rows.append(row_cells)
    return {"type": "table", "headers": headers, "rows": rows}


def _compile_blocks(
    children: list[SyntaxTreeNode],
    state: _CompilerState,
    depth: int = 0,
    *,
    strip_first_h1: bool = False,
) -> list[dict[str, Any]]:
    if depth > MAX_AST_DEPTH:
        return []

    blocks: list[dict[str, Any]] = []
    skipped_h1 = False

    for node in children:
        ntype = node.type
        if ntype == "heading":
            level = (
                int(node.tag[1]) if node.tag and len(node.tag) == 2 and node.tag[1].isdigit() else 2
            )
            level = max(1, min(6, level))
            inline_children = (
                node.children[0].children
                if node.children and node.children[0].type == "inline"
                else node.children
            )
            inlines = _compile_inlines(inline_children, depth + 1)
            plain = _extract_plain_text(inlines)
            if plain:
                state.plain_chunks.append(plain)
            if level == 1 and not state.first_h1 and plain:
                state.first_h1 = plain
                if strip_first_h1 and not skipped_h1:
                    skipped_h1 = True
                    continue
            hid = _slugify_heading(plain, state.seen_slugs)
            if 2 <= level <= 3 and plain:
                state.toc.append(TocItem(id=hid, level=level, text=plain))
                state.headings.append(plain)
            blocks.append(
                {"type": "heading", "level": level, "id": hid, "text": plain, "inlines": inlines}
            )

        elif ntype == "paragraph":
            inline_children = (
                node.children[0].children
                if node.children and node.children[0].type == "inline"
                else node.children
            )
            inlines = _compile_inlines(inline_children, depth + 1)
            if not inlines:
                continue
            # Standalone image paragraph degrades cleanly into safe figure_ref (0 dynamic <img>)
            if len(inlines) == 1 and inlines[0].get("type") == "figure_inline":
                fig = inlines[0]
                blocks.append(
                    {
                        "type": "figure_ref",
                        "alt": fig.get("alt") or "附图",
                        "url": fig.get("url") or "",
                        "src_hint": fig.get("src_hint") or "",
                    }
                )
                continue
            plain = _extract_plain_text(inlines)
            if plain:
                state.plain_chunks.append(plain)
            blocks.append({"type": "paragraph", "inlines": inlines})

        elif ntype in {"fence", "code_block"}:
            lang = (node.info or "").strip().split()[0] if getattr(node, "info", "") else ""
            lang = re.sub(r"[^a-zA-Z0-9_+#.-]", "", lang)[:24]
            code_txt = (node.content or "").rstrip("\n")
            blocks.append({"type": "code", "lang": lang, "text": code_txt})

        elif ntype in {"bullet_list", "ordered_list"}:
            ordered = ntype == "ordered_list"
            start_attr = node.attrGet("start")
            start_num = int(start_attr) if start_attr and str(start_attr).isdigit() else 1
            items: list[list[dict[str, Any]]] = []
            for li in node.children:
                if li.type == "list_item":
                    items.append(_compile_blocks(li.children, state, depth + 1))
            blocks.append({"type": "list", "ordered": ordered, "start": start_num, "items": items})

        elif ntype == "blockquote":
            inner_blocks = _compile_blocks(node.children, state, depth + 1)
            callout = ""
            if inner_blocks and inner_blocks[0].get("type") == "paragraph":
                first_inlines = inner_blocks[0].get("inlines") or []
                if first_inlines and first_inlines[0].get("type") == "text":
                    m = _CALLOUT_RE.match(str(first_inlines[0].get("text") or "").strip())
                    if m:
                        callout = m.group(1).upper()
                        remainder = m.group(2).strip()
                        if remainder:
                            first_inlines[0]["text"] = remainder
                        else:
                            first_inlines.pop(0)
                            if not first_inlines:
                                inner_blocks.pop(0)
            blocks.append({"type": "blockquote", "callout": callout, "blocks": inner_blocks})

        elif ntype == "table":
            blocks.append(_compile_table(node, state, depth + 1))

        elif ntype == "hr":
            blocks.append({"type": "hr"})

        elif ntype == "html_block":
            # Never pass raw HTML into DOM; degrade any leftover non-comment block to literal code
            cleaned = node.content.strip()
            if cleaned and not cleaned.startswith("<!--"):
                blocks.append({"type": "code", "lang": "text", "text": cleaned})

    return blocks


def compile_markdown(raw_md: str, *, strip_first_h1: bool = True) -> CompiledMarkdown:
    """Compile Markdown body into strictly typed, XSS-safe JSON block AST."""
    cleaned = preprocess_markdown(raw_md)
    md = _create_md_parser()
    root = SyntaxTreeNode(md.parse(cleaned))
    state = _CompilerState()
    blocks = _compile_blocks(root.children, state, depth=0, strip_first_h1=strip_first_h1)

    full_plain = " ".join(state.plain_chunks)
    cjk_chars = len(re.findall(r"[\u4e00-\u9fff]", full_plain))
    latin_words = len(re.findall(r"[A-Za-z0-9_]+", full_plain))
    word_equiv = cjk_chars + latin_words
    reading_minutes = max(1, int(math.ceil(word_equiv / 350.0))) if word_equiv > 0 else 1

    return CompiledMarkdown(
        first_h1=state.first_h1,
        toc=state.toc,
        blocks=blocks,
        headings=state.headings,
        reading_minutes=reading_minutes,
        plain_word_count=word_equiv,
    )
