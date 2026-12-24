from __future__ import annotations

import re
from pathlib import Path

import yaml

PROJECT_ROOT = Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")


def _markdown_files() -> list[Path]:
    ignored_parts = {".git", ".venv", "output", "htmlcov", ".pytest_cache"}
    return sorted(
        path
        for path in PROJECT_ROOT.rglob("*.md")
        if ignored_parts.isdisjoint(path.relative_to(PROJECT_ROOT).parts)
    )


def test_relative_markdown_links_resolve() -> None:
    broken: list[str] = []
    for path in _markdown_files():
        text = path.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            target = match.group(1).split("#", 1)[0].strip()
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (path.parent / target).exists():
                broken.append(f"{path.relative_to(PROJECT_ROOT)}: {target}")

    assert broken == []


def test_claim_ledger_artifact_paths_exist() -> None:
    ledger = yaml.safe_load((PROJECT_ROOT / "data" / "claim_ledger.yaml").read_text(encoding="utf-8"))
    missing = [
        claim["artifact_path"]
        for claim in ledger["claims"]
        if not (PROJECT_ROOT / claim["artifact_path"]).exists()
    ]

    assert missing == []