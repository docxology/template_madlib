from __future__ import annotations

import hashlib
import importlib.util
import json
import re
import subprocess
import sys
import tomllib
from datetime import date
from pathlib import Path

import yaml

from template_madlib import __version__

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def _text(name: str) -> str:
    return (PROJECT_ROOT / name).read_text(encoding="utf-8")


def test_development_versions_match_the_manuscript_target() -> None:
    config = yaml.safe_load(_text("docs/manuscript/config.yaml"))
    version = config["publication"]["intended_version"]
    assert re.fullmatch(r"\d{4}\.\d{2}\.\d{2}(?:\.\d+)?", version)
    date.fromisoformat(version[:10].replace(".", "-"))
    assert config["paper"]["version"] == __version__ == version
    assert tomllib.loads(_text("pyproject.toml"))["project"]["version"] == version
    packages = tomllib.loads(_text("uv.lock"))["package"]
    (local,) = (p for p in packages if p["name"] == "template-madlib")
    assert local["version"] == version
    headings = re.findall(r"^## \[\d[^\n]*", _text("CHANGELOG.md"), re.MULTILINE)
    assert headings[0] == f"## [{version}] (planned)"
    assert f"Intended release: v{version} — unreleased." in _text("README.md")


def test_catalogs_match_the_last_exported_publication() -> None:
    publication = yaml.safe_load(_text("docs/manuscript/config.yaml"))["publication"]
    assert publication["release_status"] == "unreleased"
    published = publication["last_published_version"]
    citation = yaml.safe_load(_text("CITATION.cff"))
    codemeta = json.loads(_text("codemeta.json"))
    zenodo = json.loads(_text(".zenodo.json"))
    assert citation["version"] == codemeta["version"] == zenodo["version"] == published == "0.1.1"
    assert publication["version_doi"] == "10.5281/zenodo.20932025"
    concept = publication["doi"]
    assert citation["doi"] == codemeta["identifier"] == concept == "10.5281/zenodo.20786638"
    (parent,) = (item for item in zenodo["related_identifiers"] if item["relation"] == "isVersionOf")
    assert parent["scheme"] == "doi" and parent["identifier"] == concept
    exported = json.loads(_text(".template-export.json"))["files"]
    inventory = json.loads(_text(".template-publication-tree.json"))["files"]
    for name in ("CITATION.cff", "codemeta.json", ".zenodo.json"):
        digest = hashlib.sha256((PROJECT_ROOT / name).read_bytes()).hexdigest()
        assert digest == exported[name] == inventory[name]["sha256"], name


def test_only_canonical_engine_modules_in_src() -> None:
    engine_modules = sorted(
        path.relative_to(PROJECT_ROOT).as_posix()
        for path in (PROJECT_ROOT / "src").glob("*.py")
    )

    assert engine_modules == []


def test_preflight_script_resolves_standalone_manuscript_dir() -> None:
    script = PROJECT_ROOT / "scripts" / "00_preflight.py"
    spec = importlib.util.spec_from_file_location("template_madlib_preflight", script)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    assert module._resolve_manuscript_dir() == PROJECT_ROOT / "docs" / "manuscript"

    result = subprocess.run(
        [sys.executable, str(script)],
        cwd=PROJECT_ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stderr or result.stdout