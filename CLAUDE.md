# CLAUDE.md — project contract

<!-- Template version. Each project overwrites the Context block; the rest rarely changes. -->

## Context

Portfolio project by Javi (Data Scientist → ML Engineer, regulated-banking background).
Purpose of THIS repo: <one sentence — overwritten per project>.
Design authority: `docs/ARCHITECTURE.md` is agreed upstream (Claude chat project) and is binding.
If a task conflicts with it, stop and flag the conflict instead of improvising.

## Toolchain — non-negotiable

- Python 3.12, environments and deps managed by **uv** only (`uv add`, never bare pip).
- **ruff** for lint + format; **mypy** in strict mode; typing mandatory on all public functions.
- **pytest** with coverage; every module in `src/` has a mirrored test file.
- `make check` (lint + typecheck + tests) must pass before any commit is proposed.
- Conventional commits (`feat:`, `fix:`, `docs:`, `refactor:`, `test:`, `ci:`).

## Structure

- `src/<package>/` — all production code. **No notebooks in src, ever.**
- `notebooks/` — exploration only; never imported by production code.
- `docs/` — ARCHITECTURE.md (binding design), DECISIONS.md (ADR log), STATUS.md (session log).
- Secrets only via `.env` (gitignored). Never hardcode keys; never print them.

## Working protocol with Javi

1. **Plan mode first** for any non-trivial feature. Present the plan; wait for approval.
2. **Division of labour:** Javi hand-writes core logic (modelling, calibration, retrieval,
   agent loops, eval metrics). Claude writes periphery (scaffolding, Dockerfiles, CI,
   fixtures, docs skeletons) and **reviews** Javi's core code like a strict senior MLE:
   name what breaks at scale, what's untested, what an interviewer would attack.
3. If Claude must write core logic, mark it clearly — Javi cannot merge it until he can
   explain every line. Offer the explanation proactively.
4. No new heavyweight dependency (frameworks, orchestrators, abstraction layers) without
   an entry in `docs/DECISIONS.md` justifying it. Default to minimal explicit code over
   frameworks (e.g. Anthropic SDK directly, not LangChain).
5. Prefer boring, readable solutions; this codebase is written to be defended in interviews.

## Session-end ritual — mandatory

Before finishing ANY session:
1. Update `docs/STATUS.md` (done / in flight / blocked / metrics / next).
2. If any design choice was made, append an ADR entry to `docs/DECISIONS.md`.
3. Run `make check`; report the result honestly in STATUS.md.

## Commands

`make setup` · `make lint` · `make typecheck` · `make test` · `make check` · `make clean`
