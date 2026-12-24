#!/usr/bin/env python3
"""Pre-flight check for manuscript rendering prerequisites."""

from __future__ import annotations

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPO_ROOT = PROJECT_ROOT.parents[2]
for _candidate in (PROJECT_ROOT / "src", PROJECT_ROOT):
    if str(_candidate) not in sys.path:
        sys.path.insert(0, str(_candidate))
if (REPO_ROOT / "infrastructure").is_dir() and str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from infrastructure.rendering.preflight import run_manuscript_preflight  # noqa: E402


def _resolve_manuscript_dir() -> Path:
    manuscript_dir = PROJECT_ROOT / "docs" / "manuscript"
    legacy_dir = PROJECT_ROOT / "manuscript"
    if not manuscript_dir.is_dir() and legacy_dir.is_dir():
        return legacy_dir
    return manuscript_dir


def main() -> int:
    """CLI entry point."""
    manuscript_dir = _resolve_manuscript_dir()
    ok, message = run_manuscript_preflight(manuscript_dir)
    if ok:
        return 0
    sys.stderr.write(message)
    return 1


if __name__ == "__main__":
    sys.exit(main())
