# spec-driven-setup

[![SkillEvaluator](https://img.shields.io/badge/SkillEvaluator-A_100%2F100-brightgreen)](https://github.com/msebastianb/SkillEvaluator)

A skill that picks and installs the **spec-driven development (SDD)** framework that fits a given
project — then hands the workflow to that framework. It does not re-implement any framework; it makes
one decision, installs it, verifies it, and gets out of the way.

## What it does

- **Facts first, then a small model decides.** `scripts/scan-project.py` (Python standard library only,
  no network) reports the stack, size, docs, tests, CI, existing SDD artifacts and agent instruction
  files, and classifies the repo as an **existing codebase** (mode A) or **greenfield** (mode B). A
  **small model** then reads that digest — never your source files — and picks the framework.
- **Shortlists from a researched catalogue.** `references/frameworks.md` carries the four frameworks
  mainstream coding agents support today — GitHub Spec Kit, OpenSpec, BMAD-METHOD, Agent OS — with
  licence, install command, what each writes into the repo, best fit and caveats.
- **Recommends, then waits.** It names one recommendation and one fallback, states exactly what the
  installer will write and the verbatim command, and installs nothing before you say yes.
- **Installs and verifies.** A command that exits 0 is not proof: it checks the artifact exists, the
  agent-facing files are present, the framework's own check runs, and a throwaway spec actually gets
  written.
- **Records the decision.** Writes an ADR from `templates/adr.md` and adds one README line, then hands
  over the framework's first real command.

**New projects with no source yet** (mode B) skip the scan and go through a six-question interview first
(`references/interview.md`).

## Layout

```
SKILL.md                     the skill definition (frontmatter + workflow)
references/frameworks.md     the researched SDD catalogue
references/interview.md      the greenfield question set and how answers map to a choice
scripts/scan-project.py      deterministic project scan, JSON out, stdlib only
templates/adr.md             the decision record template
```

## Install

This is a skill in `SKILL.md` format. To use it with Hermes Agent, drop the folder into your skills
directory:

```bash
git clone https://github.com/msebastianb/spec-driven-setup.git
cp -R spec-driven-setup ~/.hermes/skills/software-development/
```

Any agent runtime that reads `SKILL.md` skills can use it the same way.

## Requirements

- `python3` (standard library only) for the scan script.
- The framework you end up choosing brings its own prerequisites (Spec Kit needs Python 3.11+ and
  `uv`; OpenSpec and BMAD need Node).

## Quality

Scored **A (100/100)** by the keyless quality check of
[SkillEvaluator](https://github.com/msebastianb/SkillEvaluator):

```bash
skillevaluator quality-check .
```

## License

MIT — see [LICENSE](LICENSE).
