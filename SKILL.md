---
name: spec-driven-setup
description: Use when picking or installing a spec-driven dev framework.
metadata:
  author: msebastianb
  tags: [spec-driven, sdd, framework-selection, setup, greenfield]
---

# Spec-Driven Setup

Pick and install the spec-driven development (SDD) framework that fits **this** project, then hand the
work to that framework. Two entry modes, one decision, one verified install.

## Purpose

Give an agent one reliable procedure for choosing and installing an SDD framework: gather facts,
shortlist from a researched catalogue, gate on approval, install, verify, record the decision. It
decides and installs one framework; it does not re-implement that framework or write specs for you.

**When this fires:** "spec driven", "spec-driven development", "SDD framework", "which spec framework",
"Spec Kit", "OpenSpec", "BMAD", "Agent OS", "write specs before code", "set up specs for this repo".

**Two entry paths, one decision.** A deterministic script (`scripts/scan-project.py`) gathers the
facts about the repo; a **small model** reads its JSON digest and picks the framework. A **new project
with no source yet** skips the scan and goes through the interview (`references/interview.md`) first.
Never read source files into a prompt — send the digest (a few KB). Pin the smallest model the runtime
offers for the decision; see "Model budget".

## Prerequisites

- A project directory: an existing codebase, or an empty/near-empty one for greenfield.
- `python3` (standard library only) to run the scan. No API key is needed for the scan.
- The framework you end up choosing brings its own prerequisites: Spec Kit needs Python 3.11+ and
  `uv`; OpenSpec and BMAD need Node/npx; Kiro is a desktop IDE with a subscription; Agent OS is
  shell-based.
- A small model in the runtime for the decision is recommended but optional (see "Model budget").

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
- **Mode B — greenfield (no source yet)**, when none of those hold (empty or near-empty).

Mode A goes straight to Stage 1. Mode B runs the interview in `references/interview.md` first.

If the scan finds an SDD artifact already installed, stop: report which framework is present, its
version if visible, and offer to continue with it. Never install a second framework on top of the first.

## Stage 1 — Shortlist from the researched catalogue

Read `references/frameworks.md` (catalogue with licence, install command, what each one writes into
the repo, best fit, caveats; verified 2026-12-03). Do **not** invent frameworks or commands.

**Let a small model decide.** Hand it the scan digest (or the interview answers) and the catalogue, and
ask for the shortlist table, one recommendation and one fallback, each with a one-line reason. The axes
below are the rubric it must apply — and the fallback if no small model is available. Drop any
candidate or command the model invents that the catalogue does not list.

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

- **The decision uses a small model, by default.** The scan is deterministic and free
  (`scripts/scan-project.py`); the model only classifies — it reads the JSON digest (a few KB) and the
  catalogue, never source files. In mode B the interview answers replace the digest.
- Pin the **cheapest tier the runtime offers** (a `*-mini`, `*-flash`, `*-haiku` class model). In
  Hermes, pin it for the subagent via `delegation.provider` / `delegation.model`; a child otherwise
  inherits the parent model.
- Hard limit: the digest, never file contents; no more than one model call for the decision and one to
  phrase the recommendation.
- **Fallback when no small model is available:** apply the Stage 1 rules yourself and use the model
  only to phrase the recommendation — never skip the decision.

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

## Limitations

- The catalogue is a point-in-time snapshot (verified 2026-12-03). Re-verify star counts and install
  commands against each project's own repository before quoting them.
- The scan is static and language-agnostic: it counts files and lines, it does not read source contents
  or judge code quality.
- It picks and installs **one** framework and records the decision; it does not write specs, plans or
  tasks for you — the installed framework does that.
- The small-model decision is only as good as the digest plus the catalogue; the Stage 1 rules are the
  fallback, not a second opinion.
- It cannot install a framework whose runtime prerequisite is absent (no Python, no Node) without first
  installing that prerequisite.

## Troubleshooting

| Symptom | Cause | Fix |
| :--- | :--- | :--- |
| `python3: command not found` | No Python on `PATH` | Install Python 3, or gather the facts by hand from the Stage 0 list |
| Scan reports mode B on a repo that has code | Files exceed `--max-files`, or live in a skipped dir (`node_modules`, `vendor`, …) | Raise `--max-files`; check the `SKIP_DIRS` set in the script |
| An SDD artifact is already present | A framework is already installed | Continue with it; never stack a second framework |
| Install command fails (no `uv`, no Node) | Missing runtime prerequisite | Install the prerequisite, or fall back to the alternative in the catalogue |
| No small model available | Runtime cannot pin one | Apply the Stage 1 rules yourself; use a model only to phrase the recommendation |
| `git status` is dirty before install | Uncommitted work in the tree | Ask about stashing; the install diff must stay reviewable |

## Available Scripts

| Script | Purpose | How to run |
| :--- | :--- | :--- |
| `scripts/scan-project.py` | Deterministic project scan: mode A/B, languages and LOC, docs, manifests, tests, CI, SDD artifacts, git state. Standard library only, no network. | `python3 scripts/scan-project.py --root . --json`. In a runtime that exposes a script runner, call `run_script('scan-project.py')` instead. |

## Files

| File | What it is |
| :--- | :--- |
| `references/frameworks.md` | The researched catalogue: facts, install commands, fit, caveats, sources. |
| `references/interview.md` | The greenfield question set and how answers map to a choice. |
| `templates/adr.md` | The decision record template. |
