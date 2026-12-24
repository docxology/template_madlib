# src

The canonical project-local generation engine lives in `src/template_madlib/`.
Import it as `template_madlib.<module>` from tests and scripts; modules use
relative imports (`from .config import …`). Detailed module contracts, edit
rules, and invariants live in
[`template_madlib/AGENTS.md`](template_madlib/AGENTS.md).

Keep the package free of `infrastructure.*` imports so the domain logic remains
portable and directly testable.