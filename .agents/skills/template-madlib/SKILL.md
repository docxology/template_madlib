---
name: template-madlib
description: Deterministic token-injection manuscript generator — config-owned lexicon, conditional IMRAD, QA probes, authoring contract, and token provenance.
version: 0.1.1
author: docxology
license: MIT
tags: [exemplar, madlib, token-injection, imrad]
---

# template-madlib

Project-scoped skill for this exemplar. In the `docxology/template` monorepo it
lives at `projects/templates/template_madlib/`; this repository is the standalone
publication mirror, so the project root is the repository root.

## When to Use

- Working inside the `template_madlib` exemplar — running scripts, editing source,
  or regenerating outputs.
- Forking this exemplar as the starting scaffold for a new research project.
- Validating that the exemplar's contracts (thin-orchestrator, layer boundaries,
  no-mocks testing) still hold after changes.

## Quick Reference

Follow the [pinned runner setup](../../../docs/manuscript/README.md#render-and-validate-this-checkout).
Run the locked coverage gate from the registered project checkout. Run Stages
02–05 from the pinned Template root for `working/template_madlib`.

## Pitfalls

- **Keep scripts thin.** Business logic belongs in `src/` modules (`run.py`, `composition_*`, `figure_specs`, `analysis_*`), not in `scripts/`.
- **Import surface.** Prefer `composition.py` re-exports in tests; edit split modules for body/table/figure changes.
- **No mocks.** All tests must use real data, real files, and real computation.
- **Outputs are disposable.** Never hand-edit `output/` — regenerate from
  source and config.
- **Check the working directory.** Tests start in the registered project so
  hydration can find the pinned package. Shared stages start in the pinned
  Template root and select that project.

## Cross-refs

- Project contract: [`AGENTS.md`](../../../AGENTS.md)
- README: [`README.md`](../../../README.md)
- TODO: [`TODO.md`](../../../TODO.md)
- Standalone notes: [`STANDALONE.md`](../../../STANDALONE.md)
