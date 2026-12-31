# Versioning and releases

Development uses CalVer (`YYYY.MM.DD[.N]`). The current target is
`2026.12.30`, unreleased. Keep `pyproject.toml`, the local `uv.lock` entry,
`__version__`, the newest numbered changelog heading, and both `paper.version`
and `publication.intended_version` in `docs/manuscript/config.yaml` in sync.
Regenerate the README publishing block with the Template status report.

Cite `0.1.1`, the last publication. Its [version DOI](https://doi.org/10.5281/zenodo.20932025)
identifies the deposited version. The [concept DOI](https://doi.org/10.5281/zenodo.20786638)
covers all versions. `CITATION.cff`, `codemeta.json` and `.zenodo.json` retain
the exported publication metadata recorded in both repository inventories.

The [0.2.0 milestone](../releases/v0.2.0.md) was never published.
`STANDALONE.md` and tracked `output/` files describe an earlier export.
Keep its inventories intact. Generate fresh outputs in a clean build directory
when verifying a new development target.

Before release, regenerate derived docs, run the tests and add release notes
under `docs/releases/`. Advance publication metadata and create a tag only
with maintainer authorization. Never move or delete tags or minted DOIs.
