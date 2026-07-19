# Status — ml-project-template

> Maintained by Claude Code at the end of every session (see CLAUDE.md ritual).
> Read upstream in the Claude chat project to re-plan. Keep it under one screen:
> overwrite, don't append history — git remembers the past.

**Last session:** 2026-07-19 · **Phase:** Week 0 / scaffold
**`make check`:** green — lint, format check, mypy --strict, pytest (2 passed, 100% coverage)

## Done since last sync
- Scaffolded the repo per ADR-000: `uv`-managed `pyproject.toml` (Python 3.12, src layout,
  package `ml_template`), dev deps (ruff, mypy, pytest, pytest-cov) with strict config.
- Added `src/ml_template/example.py` (typed `mean()`), mirrored `tests/test_example.py`.
- Added `.pre-commit-config.yaml` (ruff lint+format, mypy), `Makefile`
  (setup/lint/typecheck/test/check/clean), `.github/workflows/ci.yml` (uv + `make check`
  on push/PR), `.gitignore`, `README.md` skeleton, `notebooks/.gitkeep`.
- Verified end to end: `make check` passes clean; `make clean` + `make setup` round-trip
  works; pre-commit and CI YAML validated for syntax.

## In flight
- None — scaffold is complete and self-consistent.

## Blocked / friction
- None.

## Metrics snapshot
- Test coverage: 100% (2 tests, trivial example module — expected to drop as real code lands).

## Next planned
- When cloning this template for a real project: fill in `docs/ARCHITECTURE.md` (purpose,
  components, data flow, quality gates) upstream in chat before writing core logic.
- Replace README badge placeholders (`<owner>/<repo>`) once pushed to a GitHub remote.
- Nothing else queued at the template level.

## Questions for chat
- None — ADR-000 already covered every toolchain choice made this session; implemented
  as-is, no deviations.
