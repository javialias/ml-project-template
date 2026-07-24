# Status — ml-project-template

> Maintained by Claude Code at the end of every session (see CLAUDE.md ritual).
> Read upstream in the Claude chat project to re-plan. Keep it under one screen:
> overwrite, don't append history — git remembers the past.

**Last session:** 2026-07-19 · **Phase:** Week 0 / scaffold — COMPLETE
**`make check`:** green — lint, format check, mypy --strict, pytest (2 passed)

## Done since last sync
- Week 0 closed. Template repo scaffolded per ADR-000: `uv`-managed `pyproject.toml`
  (Python 3.12, src layout, package `ml_template`), dev deps (ruff, mypy, pytest,
  pytest-cov, pre-commit) with strict config, `src/ml_template/example.py` (typed
  `mean()`) + mirrored test, `.pre-commit-config.yaml`, `Makefile`, CI workflow,
  `.gitignore`, `README.md` skeleton, `notebooks/.gitkeep`.
- Repo public on GitHub; CI green on push.
- MCP research servers wired into Claude Code (VS Code): Exa (code/docs search),
  alphaXiv (arXiv full text). Verified by pulling the QLoRA paper (arXiv:2305.14314).

## In flight
- None — scaffold complete and self-consistent.

## Blocked / friction
- None blocking. Two setup frictions hit and resolved during Week 0, recorded here for
  honesty (belong in DECISIONS.md as a note):
  1. `pre-commit` was absent from dev-deps in the generated scaffold — caught when
     `uv run pre-commit install` failed; fixed with `uv add --dev pre-commit`. Example
     of auditing agent-generated scaffolding rather than trusting it.
  2. OrbStack daemon not running on first `docker run` — resolved by launching the app
     (VM starts on app launch, not on install).

## Metrics snapshot
- Coverage: high on a trivial example module — NOT meaningful. Will set a real floor
  (~80%) when Project 1 lands actual logic; test quality > coverage %.

## Next planned
- START PROJECT 1 (credit-scoring model-as-a-service). Architecture-first: design
  `docs/ARCHITECTURE.md` in chat before writing model code.
  - Open design question under discussion: `/predict` contract — customer-ID lookup
    (feature-store path) vs full feature vector supplied by caller. Decides whether the
    service owns feature retrieval and must handle train/serve skew + freshness.
- Housekeeping when next in template repo: replace README badge placeholders
  (`<owner>/<repo>`); add the pre-commit-gap note to DECISIONS.md.

## Questions for chat
- Resolved the `/predict` contract question -> will fix ARCHITECTURE.md for Project 1.