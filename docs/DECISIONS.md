# Decision log (ADR-lite)

> One entry per real design choice, written when the choice is made — not reconstructed later.
> Format: what was decided, what was rejected, and the evidence. This file is the answer bank
> for every "why did you build it that way?" interview question.

---

## ADR-000 — Template conventions (uv, src layout, no-framework default)
**Date:** 2026-07-XX · **Status:** accepted

**Decision:** uv for env+deps; src layout with mirrored tests; ruff+mypy strict in pre-commit
and CI; minimal explicit code preferred over frameworks (Anthropic SDK direct, no LangChain
by default).

**Options considered:** poetry (slower, two-tool story with pyenv); flat layout (import
shadowing risks, weaker packaging hygiene); LangChain-style abstraction (opaque internals,
harder to defend line-by-line in interviews, unnecessary at this scale).

**Rationale & evidence:** uv is the current de-facto standard in MLE teams and removes an
entire class of environment bugs; src layout forces installed-package imports, matching how
code ships; the no-framework default keeps every line explainable — which is the point of
this portfolio.

**Revisit if:** a project genuinely needs multi-provider abstraction or complex chains that
exceed ~500 lines of hand-rolled orchestration.

---

## ADR-001 — Audit of agent-generated scaffold: two defects corrected
**Date:** 2026-07-24 · **Status:** accepted

**Decision:** Treat generated scaffolding as a draft requiring audit, not as trusted output.
Two defects found and fixed in the Week-0 template: (1) `pre-commit` was declared in
`.pre-commit-config.yaml` but absent from dev dependencies — caught when
`uv run pre-commit install` failed; fixed with `uv add --dev pre-commit`. (2) `.DS_Store`
was committed before the ignore rule took effect and remained tracked — `.gitignore` does
not apply to already-tracked files; fixed with `git rm --cached` in both repos, plus a
global `core.excludesfile` as a second line of defence. (3) `.claude/settings.local.json` was protected only by a personal global ignore, which
does not travel with the repo; added to project `.gitignore` in both. Rule applied:
global ignore for what is specific to the developer, project ignore for what any
contributor to this repo will generate.

**Rationale & evidence:** Both are low-severity in themselves, but they share a mechanism
with high-severity failures — the same "config present, dependency missing" gap silently
disables a quality gate, and the same tracked-file rule is how a `.env` reaches a public
repo permanently. Building the audit habit on harmless files is deliberate.

**Consequence:** `git status` is read before every commit rather than defaulting to
`git add -A`. From Project 4 onward (real API keys in play), add a secret-scanning
pre-commit hook and verify `git ls-files | grep -i env` returns nothing.

---

<!-- Next entries: ADR-001, ADR-002… Copy the block above. Keep each under ~20 lines. -->
