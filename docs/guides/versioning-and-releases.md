# Versioning and releases

`template_madlib` uses Semantic Versioning (or CalVer `YYYY.MM.DD[.N]`). The version
must agree in `pyproject.toml`, the package `__version__` when present,
`CITATION.cff`, `codemeta.json`, `.zenodo.json`, and the newest released
`CHANGELOG.md` heading. Keep historical publication identifiers tied to the
release they describe.

Current version: `0.2.0`.

Before release: regenerate derived docs, run tests, add release notes under
`docs/releases/`, and tag only with maintainer authorization. Never move or
delete tags or minted DOIs.
