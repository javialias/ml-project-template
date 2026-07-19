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

<!-- Next entries: ADR-001, ADR-002… Copy the block above. Keep each under ~20 lines. -->
