# sanctum-public

Public technical showcase of Sanctum's security-first architecture and engineering patterns.

This repository intentionally contains only non-sensitive artifacts:

- architecture and trust-boundary documentation,
- ethical safety model and release gates,
- a mock policy guard used for demonstration and testing,
- CI quality checks for reproducibility.

It does **not** include production credentials, private datasets, infrastructure internals, or sensitive business logic.

## Why this repo exists

The private `Santum` repository contains production-oriented implementation details.
This public repository is the open portfolio layer focused on cybersecurity and DevSecOps practices.

## Included Components

- `docs/ARCHITECTURE.md` — system boundaries and secure flow
- `docs/THREAT_MODEL.md` — threat scenarios and mitigations
- `src/sanctum_public/policy_guard.py` — policy guard mock engine
- `tests/` — guard behavior tests
- `.github/workflows/ci.yml` — lint + test pipeline

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest -q
```

## Security and Scope

- Security policy: [`SECURITY.md`](SECURITY.md)
- Public scope rules: [`docs/PUBLIC_SCOPE.md`](docs/PUBLIC_SCOPE.md)

## License

MIT
