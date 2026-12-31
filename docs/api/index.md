# Manuscript token API

Set up the [standalone environment](../../README.md#standalone-project-commands)
and run this example from the repository root.

```python
from pathlib import Path

from template_madlib.config import load_madlib_config
from template_madlib.tokens import generate_token_plan

config = load_madlib_config(Path.cwd())
plan = generate_token_plan(config)
for choice in plan.choices:
    print(choice.variable_name, choice.value)
```

[`load_madlib_config(project_root)`](../../src/template_madlib/config.py)
reads [the manuscript configuration](../manuscript/config.yaml) into a
`MadlibConfig`. It raises `MadlibConfigError` if two slots expand to the same
variable or a slot would replace a built-in manuscript variable.

Pass the validated configuration to
[`generate_token_plan(config)`](../../src/template_madlib/tokens.py).
The returned `TokenPlan` lists deterministic choices in slot order.
