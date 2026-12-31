from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
import tomllib
from pathlib import Path

import yaml

from template_madlib import __version__

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def test_catalog_versions_match_the_package() -> None:
    version = tomllib.loads((PROJECT_ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]
    assert __version__ == version
    assert yaml.safe_load((PROJECT_ROOT / "CITATION.cff").read_text(encoding="utf-8"))["version"] == version
    for filename in ("codemeta.json", ".zenodo.json"):
        assert json.loads((PROJECT_ROOT / filename).read_text(encoding="utf-8"))["version"] == version, filename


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