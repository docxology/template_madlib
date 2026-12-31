# Maintaining the manuscript API guide

Update the [example](index.md) by hand when the configuration loader or token
planner changes. Run it from the repository root with the installed SDK.
Check validation behavior with
`python -m pytest tests/test_config.py tests/test_tokens.py tests/test_manuscript_variables.py`.
See [verification](../verification.md) for the full test suite.
