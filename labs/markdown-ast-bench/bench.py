# /// script
# requires-python = ">=3.12"
# dependencies = [
#   "markdown-it-py>=3.0",
# ]
# ///
"""Self-contained PEP 723 benchmark for markdown-it-py safe AST compilation."""

from __future__ import annotations

import json
import time
import urllib.parse

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode

SAMPLE_DOC = """# Benchmark Technical Survey

<!-- internal author note that should never appear as executable HTML -->

## 1. Comparison Table

| Engine | Speed | License | Notes |
| :--- | ---: | :--- | :--- |
| `markdown-it-py` | Fast | MIT | CommonMark + GFM tables |
| Custom regex | Fragile | N/A | Breaks on nested lists |

## 2. Security Probes

- Raw script: <script>alert("xss")</script>
- Dangerous link: [click me](javascript:alert(1))
- Safe link: [GitHub](https://github.com/executablebooks/markdown-it-py)
- Image ref: ![diagram](./assets/arch.svg)

```python
def hello() -> str:
    return "safe literal code block"
```
"""


def is_safe_http(url: str) -> bool:
    parsed = urllib.parse.urlsplit(url.strip())
    return parsed.scheme.lower() in {"http", "https"} and bool(parsed.netloc)


def main() -> None:
    md = MarkdownIt("commonmark", {"html": False}).enable(["table", "strikethrough"])
    # Warm-up
    _ = SyntaxTreeNode(md.parse(SAMPLE_DOC))

    iterations = 100
    t0 = time.perf_counter()
    last_root: SyntaxTreeNode | None = None
    for _ in range(iterations):
        last_root = SyntaxTreeNode(md.parse(SAMPLE_DOC))
    elapsed_ms = (time.perf_counter() - t0) * 1000.0

    # Verify links & raw html neutralization
    links_found: list[tuple[str, bool]] = []
    html_nodes: list[str] = []

    def walk(node: SyntaxTreeNode) -> None:
        if node.type == "link":
            href = str(node.attrGet("href") or "")
            links_found.append((href, is_safe_http(href)))
        if node.type in {"html_block", "html_inline"}:
            html_nodes.append(node.content)
        for child in node.children:
            walk(child)

    assert last_root is not None
    walk(last_root)

    summary = {
        "preset": "commonmark + table + strikethrough (html=False)",
        "iterations": iterations,
        "total_ms": round(elapsed_ms, 2),
        "per_doc_ms": round(elapsed_ms / iterations, 3),
        "links_checked": [{"href": u, "allowed": ok} for u, ok in links_found],
        "raw_html_nodes_captured_as_text": len(html_nodes),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
