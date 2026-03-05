# Contributing

## Principles

- Keep all artifacts safe for public disclosure.
- Prefer security-explicit code and documentation.
- Include tests for behavior changes.

## Local Workflow

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
ruff check .
pytest -q
```
