"""TechPulse Hub: decoupled Research & Labs validation, AST compilation, and static indexing.

Architectural Invariant (INV-13 / HUB-03):
This package MUST NOT import anything from `tech_radar`. It shares only declarative YAML
configuration (`config/domains.yaml` and `config/pillars.yaml`).
"""

from __future__ import annotations

__all__ = ["__version__"]
__version__ = "0.1.0"
