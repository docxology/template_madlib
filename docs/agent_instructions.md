# Agent Instructions — Template Madlib

## Operational Constraints

1. **Config owns the vocabulary.** All lexicon, section titles, method
   steps, and token values live in `docs/manuscript/config.yaml` under
   `madlib:`. Never hard-code token values in source code.
2. **Keep `src/` pure.** Token expansion, lexicon parsing, and composition
   logic belong in `src/` — scripts only orchestrate.
3. **No hand-edited output.** Generated manuscript under `output/manuscript/`
   is disposable. Regenerate from source and config.
4. **QA probes come from config.** Every quality probe in the manuscript
   must correspond to a `madlib.quality_probes` entry.

## Workflow

Register this checkout with the [pinned Template runner](manuscript/README.md#render-and-validate-this-checkout).

1. Edit lexicon or section structure in `docs/manuscript/config.yaml`.
2. Run Stage 02 from the pinned Template root with `--project working/template_madlib`.
3. Run the documented coverage gate from the registered project checkout.
