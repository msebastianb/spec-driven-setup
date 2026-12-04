# SDD framework catalogue

Verified **2026-12-03** against each project's own repository/docs. Re-verify star counts and install
commands before quoting them; the shapes of these tools change faster than the names.

Populated shortlist — the four that mainstream coding agents actually support today.

## 1. GitHub Spec Kit

- **What it is:** GitHub's Python CLI (`specify`) that drives a spec -> plan -> tasks -> implement flow
  with a project constitution, templates and quality gates (`clarify`, `checklist`, `analyze`, `converge`).
- **Repo / licence:** `github/spec-kit` - MIT - ~153k stars - Python - active (pushed 2026-12-02).
- **Prerequisites:** Python 3.11+, `uv`, a supported coding agent.
- **Install:**
  ```bash
  uv tool install specify-cli
  specify init <project> --integration <agent>   # e.g. copilot, claude, codex, cursor, gemini, opencode, kiro-cli
  ```
  In an existing repo: `specify init --here --integration <agent>`.
- **Writes into the repo:** `.specify/memory/constitution.md`, templates and scripts, plus per feature a
  numbered folder (`specs/NNN-feature/`) with `spec.md`, `plan.md`, `tasks.md`, `research.md`,
  `data-model.md`, `contracts/`, and a Git branch.
- **Best fit:** teams on GitHub-native tooling; greenfield or feature work that benefits from numbered,
  reviewable spec folders; anyone who wants the most widely adopted baseline.
- **Caveats:** verbose Markdown; the ceremony can outweigh a three-point change (Martin Fowler's team
  called it "overkill for the size of the problem"); Python + uv required.

## 2. OpenSpec (Fission AI)

- **What it is:** a Node CLI that adds a lightweight, configurable change loop - explore -> propose ->
  review -> apply -> archive - with delta specs merged into a living `specs/` tree on archive.
- **Repo / licence:** `Fission-AI/OpenSpec` - MIT - ~76k stars - TypeScript - active (pushed 2026-12-03).
- **Prerequisites:** Node (or the standalone installer).
- **Install:**
  ```bash
  curl -fsSL https://openspec.dev/cli/install.sh | sh     # macOS/Linux
  irm https://openspec.dev/cli/install.ps1 | iex           # Windows
  # or: npm install -g @fission-ai/openspec@latest
  openspec init
  ```
  If installed standalone: `openspec install`; refresh agent skills later with `openspec update`.
- **Writes into the repo:** `openspec/` with `changes/<change>/` (`proposal.md`, delta specs,
  `design.md`, `tasks.md`), `specs/` as the source of truth, `changes/archive/` as history; agent skills
  and `/opsx:*` commands for ~38 supported tools.
- **Best fit:** **existing codebases** and small teams that want the loop without rigid phase gates;
  Thoughtworks' Radar described it as a "fluid, minimal workflow" suited to existing systems.
- **Caveats:** less opinionated than BMAD - you still decide what a good spec is; Node required on the npm
  path.

## 3. BMAD-METHOD

- **What it is:** a heavyweight agile-role framework - analyst, PM, PO, UX, architect, dev, QA - each
  producing its own artefact (brief, PRD, architecture, epics, stories) before code, with reviews and a
  retrospective per epic.
- **Repo / licence:** `bmad-code-org/BMAD-METHOD` - MIT + trademark notice - ~56k stars - active
  (pushed 2026-12-03).
- **Prerequisites:** Node/npx.
- **Install:**
  ```bash
  npx bmad-method                      # interactive: pick modules and coding tools
  npx bmad-method install -m method -t claude-code -y
  ```
- **Writes into the repo:** `_bmad/` with the module/skill tree, agent definitions, workflows and a
  ticket tree (Initiative -> Epic -> Story) plus local build plans.
- **Best fit:** greenfield product work with a real team and PM/QA roles; anything where the brief, PRD
  and architecture documents are the deliverable of the first weeks.
- **Caveats:** heavy for a solo developer or a small change; the role model is the point, so skipping it
  defeats the framework.

## 4. Agent OS (Builder Methods)

- **What it is:** a shell-based system that extracts your codebase's standards into documents, injects
  the relevant ones per task, and shapes specs before building. "Agents that build the way you would."
- **Repo / licence:** `buildermethods/agent-os` - MIT - ~5.7k stars - Shell - last push 2026-10-07.
- **Install:** per the official docs at `buildermethods.com/agent-os` (no stable one-liner in the repo
  README at verification time - do not invent one).
- **Writes into the repo:** `.agent-os/` with standards, product docs and per-feature spec folders.
- **Best fit:** existing codebases with strong internal conventions that must be taught to agents; teams
  that want standards extraction before spec writing.
- **Caveats:** smaller community than the three above; install path lives in the docs, not the README.

## Adjacent options (name them, do not shortlist by default)

- **Kiro (AWS)** - desktop agentic IDE built around specs (requirements/design/tasks) with property-based
  tests; free tier with 50 credits, Pro $20/mo, Pro+ $40/mo. Choose it only when the team is willing to
  move its editing workflow into that IDE; it is not a repo-local tool you bolt onto an existing setup.
- **loki-mode**, **spec-superflow**, **Spectra**, **Agentforce ADLC** - trending 2026 entrants with
  narrower shapes (issue->PR agent, enforced review record, desktop app, Salesforce-only). Mention only if
  the user's constraints point straight at one.

## How the shortlist was built

Primary sources read on 2026-12-03: the `github/spec-kit`, `Fission-AI/OpenSpec`, `bmad-code-org/BMAD-METHOD`
and `buildermethods/agent-os` repositories and their READMEs; OpenSpec's quickstart and setup docs; BMad's
"How BMad works" docs; Kiro's site and pricing data. A comparative survey (stackness.dev, "Spec-driven
development tools for coding agents", 12 Oct 2026) was used for the field-wide picture and for the
Thoughtworks/Fowler characterisations, not as the source of install commands.

What an SDD tool adds over a plain `AGENTS.md`: a folder per change holding a proposal, a spec and a task
list; commands that move the agent through phases; a check before and after code; and a living spec the
finished change merges into. `AGENTS.md` has no phases, no per-change record and no verification that the
code matches what was agreed - say this when someone asks why they need a framework at all.
