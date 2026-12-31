# Changelog

All notable changes to `template_madlib` are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Add a minimal public Sidecar manifest and an empty integrity lock.

### Fixed

- Link the Madlib skill to the public exemplar roster from standalone checkouts.
- Reject slot expansions that duplicate another token or overwrite a built-in
  manuscript variable before composing the manuscript.
- Align CodeMeta and Zenodo metadata with the package version and check both
  files in the version regression test.

## [0.2.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/`, `docs/manuscript/`,
  `docs/api/`, `docs/guides/`, verification notes, citation metadata, tests/CI
  baseline, and version alignment.
