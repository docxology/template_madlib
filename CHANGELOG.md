# Changelog

All notable changes to `template_madlib` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Calendar Versioning](https://calver.org/) for new development.

## [Unreleased]

## [2026.12.30] (planned)

### Added

- Add a minimal public Sidecar manifest and an empty integrity lock.

### Fixed

- Link the Madlib skill to the public exemplar roster from standalone checkouts.
- Reject slot expansions that duplicate another token or overwrite a built-in
  manuscript variable before composing the manuscript.
- Use CalVer for development. Restore the exported citation, CodeMeta and
  Zenodo records for the last publication (`0.1.1`). Test each version
  against the metadata it describes.

## [0.2.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
