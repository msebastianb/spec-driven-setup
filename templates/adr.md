---
status: proposed
---

# NNNN - Spec-driven development framework: <name>

- **Date:** YYYY-MM-DD
- **Mode:** A (existing project) / B (greenfield)
- **Decided by:** <who>

## Context

What the scan found (mode A) or what the interview established (mode B) - three to five lines. Include
the stack, the coding agent(s) in use, the team shape, and any hard constraint that removed options.

## Candidates

| Framework | Fit | Why not |
| :--- | :--- | :--- |
| | | |

## Decision

`<framework>` - and the one reason that decided it.

## What it installs

- Directories / files it writes into this repo:
- Command that was run:
- Prerequisites installed (if any):

## Verification

Real output of the checks: artifact present, agent files present, framework's own check, dry first step.

```
<paste output>
```

## Rollback

`git checkout -- . && git clean -fd` from a clean tree; the install diff is the only change.

## Consequences

- The framework now owns the workflow from `<first command>`.
- Anyone adding a feature starts a change in `<path>` instead of writing code first.
- Revisit this ADR if the team changes coding agent or if the ceremony proves heavier than the work.
