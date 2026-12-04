---
name: spec-driven-setup
description: Use when picking or installing a spec-driven dev framework.
---

# Spec-Driven Setup

Pick and install the spec-driven development (SDD) framework that fits **this** project, then hand the
work to that framework. Two entry modes, one decision, one verified install.

**When this fires:** "spec driven", "spec-driven development", "SDD framework", "which spec framework",
"Spec Kit", "OpenSpec", "BMAD", "Agent OS", "write specs before code", "set up specs for this repo".

**Cheap by design.** The scan is a deterministic script (`scripts/scan-project.py`). Only the
classification step may use a model, and it must be the **cheapest tier available** — see
"Model budget" below. Never read source files into a prompt; send the script's JSON digest.

## Stage 0 — Facts first

Decide which mode applies, do not ask:

```bash
python3 scripts/scan-project.py --root . --json        # prints "mode": "A" or "B"
```

The script reports: languages and LOC by extension, `docs_loc`, manifests, package managers, test
frameworks, CI config, monorepo layout, existing SDD artifacts (`.specify/`, `openspec/`, `_bmad/`,
`.agent-os/`, `specs/`), agent instruction files (`AGENTS.md`, `CLAUDE.md`, `.cursorrules`,
`.github/copilot-instructions.md`), and the git state.

- **Mode A — the project exists**, when any of: a manifest, ≥200 lines of code, ≥3 commits, ≥150 lines
  of docs, or an agent instruction file. A documentation-only repo with history counts as existing.
- **Mode B — greenfield**, when none of those hold (empty or near-empty).

Mode A goes straight to Stage 1. Mode B runs the interview in `references/interview.md` first.

If the scan finds an SDD artifact already installed, stop: report which framework is present, its
version if visible, and offer to continue with it. Never install a second framework on top of the first.

## Stage 1 — Shortlist from the researched catalogue

Read `references/frameworks.md` (catalogue with licence, install command, what each one writes into
the repo, best fit, caveats; verified 2026-12-03). Do **not** invent frameworks or commands.

Score the candidates against these axes, in this order — the first two usually decide it:

1. **Does it exist yet?** Greenfield wants a framework that starts from intent (BMAD, Spec Kit); an
existing codebase wants one that does not demand a rewrite of the process (OpenSpec, Agent OS).
2. **Which coding agent does the team actually use?** Check the integration list against the runtime in
   front of you. A framework with no integration for that agent is not a candidate, however popular.
3. **Process weight vs team size.** Solo or two people: light (OpenSpec, Spec Kit). A team with PM/QA
   roles: heavier role model (BMAD). Regulated or Salesforce: check the specialised options.
4. **Runtime prerequisites.** Spec Kit needs Python 3.11+ and `uv`; OpenSpec needs Node; BMAD needs
   Node/npx; Kiro is a desktop IDE with a subscription; Agent OS is shell-based.
5. **License and lock-in.** MIT everywhere in the shortlist except BMAD (MIT + trademark notice).
   Prefer the one whose artifacts are plain Markdown you can keep if you drop the tool.

Produce a table: candidate, why it fits, why it might not, install command, what it writes. Keep it
under ten lines. Then name **one** recommendation and **one** fallback.

## Stage 2 — Approval gate (nothing is installed before this)

Present, in one message:

- the mode and the evidence (what the scan found, or the interview answers);
- the recommendation, the fallback, and the one-line reason each;
- **exactly what the installer will write**: directories, files, and whether it touches existing files;
- the command that will run, verbatim;
- the rollback: `git status` is clean before, so `git checkout -- . && git clean -fd` undoes it — say this.

Wait for a yes. If the user has no preference and no strong signal, install the recommendation; say
which one you picked and why in one line. Do not install two frameworks "to compare".

## Stage 3 — Install and verify

Run the command from `references/frameworks.md` for the chosen framework, in the project root. Then
verify — a command that exits 0 is not proof the framework is usable:

1. The artifact exists: `.specify/` (Spec Kit), `openspec/` (OpenSpec), `_bmad/` (BMAD), `.agent-os/`
   (Agent OS).
2. The agent-facing files exist for **this** agent (commands, skills, rules) — list them.
3. Run the framework's own check if it has one (`openspec validate --help`, `specify --help`,
   `bmad --help`). Report the real output.
4. Do a dry first step: ask the framework to draft an empty or one-line spec, and confirm it writes a
   file. Delete that throwaway artifact afterwards unless the user wants to keep it.

If a prerequisite is missing (no `uv`, no Node), install the prerequisite or fall back to the
alternative — never silently swap the recommendation, and never `sudo` anything without asking.

## Stage 4 — Record the decision and hand off

1. Write the decision record from `templates/adr.md` to `docs/adr/NNNN-spec-driven-framework.md` (create
   `docs/adr/` if needed). It carries: date, mode, evidence, candidates, choice, rejected reasons,
   install command, verification output, rollback.
2. Add one line to `README.md`: which framework, where its artifacts live, the command that starts a
   change. If there is no README, say so instead of creating noise.
3. Tell the user the first real command to run (e.g. `/speckit-specify`, `openspec`, `/bmad`), and stop.
   The framework owns the workflow from here; this skill does not re-implement it.

## Model budget

- Default: **no model at all** for the scan. `scripts/scan-project.py` is deterministic and free.
- If a model must classify or summarize: pin the **cheapest tier the runtime offers** (a `*-mini`,
  `*-flash`, `*-haiku` class model) and pass it only the JSON digest (it is a few KB). On runtimes where
  the child inherits the parent model and cannot be pinned, do the classification with the rules in
  Stage 1 and use the model only to phrase the recommendation.
- Hard limit: the digest, never file contents; no more than one model call for the scan and one for the
  recommendation.

## Guardrails

- One framework per project. If one is already installed, work with it or remove it explicitly.
- `git status` must be clean before installing; if it is not, ask about stashing — the install diff must
  be reviewable.
- Never commit the install yourself unless asked; the ADR and the README line are the only files you add.
- No invented commands: if `references/frameworks.md` does not list an install command for a framework,
  say it needs the official docs and stop.
- Offline or behind a firewall: say so, do not fake a successful install; offer the manual path from the
  catalogue.
- The recommendation is about fit, not popularity. Stars are in the catalogue as a maturity signal, not
  as an argument.

## Files

- `references/frameworks.md` — the researched catalogue (facts, install commands, fit, caveats, sources).
- `references/interview.md` — the greenfield question set and how answers map to a choice.
- `scripts/scan-project.py` — deterministic project scan, JSON out, standard library only.
- `templates/adr.md` — the decision record.
