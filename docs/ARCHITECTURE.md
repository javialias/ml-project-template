# Architecture — <project name>

> Agreed in the Claude chat project on <date>. Binding for Claude Code sessions.
> Changes to this file happen upstream (in chat), not mid-session.

## Purpose
<Two or three sentences: the problem, the user of the system, the one-line thesis.>

## System overview
```mermaid
flowchart LR
    %% Filled per project when we design it in chat
    A[Input] --> B[Component] --> C[Output]
```

## Components
<One short paragraph per component: responsibility, key library choices, what it must NOT do.>

## Data flow and contracts
<The shapes that cross boundaries: request/response schemas, file formats, model registry
conventions. Pydantic models are the source of truth; name them here.>

## Quality gates
<What "working" means for this project: eval metrics and thresholds, latency targets,
coverage floor. These gates go into CI.>

## Non-goals
<Explicitly out of scope, so sessions don't drift into building them.>

## Open questions
<Anything unresolved — to be settled in chat, then moved up into the sections above.>
