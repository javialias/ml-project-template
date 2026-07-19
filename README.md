# ml-template

[![CI](https://github.com/<owner>/<repo>/actions/workflows/ci.yml/badge.svg)](https://github.com/<owner>/<repo>/actions/workflows/ci.yml)
![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)
![License](https://img.shields.io/badge/license-unlicensed-lightgrey.svg)

Reusable, domain-agnostic template for Python ML projects: `uv` for env/deps, `ruff` +
`mypy --strict` for quality gates, `pytest` for tests, all wired into CI via `make check`.

Design authority for any concrete project built from this template lives in
[`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md); decisions are logged in
[`docs/DECISIONS.md`](docs/DECISIONS.md).

## How to run

```bash
make setup      # uv sync — creates .venv and installs dependencies
make check      # lint + typecheck + test (what CI runs)
```

Individual targets:

```bash
make lint       # ruff check + ruff format --check
make typecheck  # mypy --strict
make test       # pytest with coverage
make clean      # remove caches and build artifacts
```

To run a single test: `uv run pytest tests/test_example.py -k test_name`.
