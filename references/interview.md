# Greenfield interview (mode B)

One prompt, six questions, no more. If the runtime has a question tool (`clarify`, `ask_user`), use it;
otherwise ask in plain text and wait. Do not proceed on assumptions.

## The six questions

1. **What are you building, in one sentence - and who uses it?** (a web app, a CLI, a service, a library,
   a mobile app, an internal tool)
2. **Which language/stack do you want, or should we decide it together?** If undecided, ask what the team
   already knows; a wrong stack choice costs more than a wrong framework choice.
3. **Which coding agent will write the code?** (Claude Code, Codex, Copilot, Cursor, Gemini CLI, opencode,
   Kiro, other) - this filters the candidate list harder than anything else.
4. **How many people, and does anyone own product/QA?** Solo -> light framework. PM + QA -> BMAD's role
   model pays for itself.
5. **How much ceremony do you want before the first line of code?** ("just enough" / "a real PRD and
   architecture doc" / "regulatory traceability")
6. **Any constraint that removes options?** Salesforce, air-gapped/offline, Windows-only, no Node, no
   Python, a monorepo, an existing design system, a deadline measured in days.

## Mapping answers to a candidate

| Signal | Lean towards | Why |
| :--- | :--- | :--- |
| Solo dev, small app, wants speed | OpenSpec, then Spec Kit | light loop, little ceremony |
| Team with PM/QA, product build | BMAD | the role artefacts are the value |
| GitHub-centric org, wants the baseline everyone knows | Spec Kit | widest adoption, numbered spec folders |
| Existing conventions must be taught to agents | Agent OS (then OpenSpec) | standards extraction first |
| No Node available | Spec Kit (Python) or Kiro | avoids the npm path |
| No Python available | OpenSpec or BMAD | avoids uv |
| Wants specs inside the editor, willing to switch IDE | Kiro | spec-first IDE, not a repo tool |
| Salesforce platform | Agentforce ADLC | the only one that fits |
| Air-gapped | Spec Kit (documented offline/air-gapped path) | local sources and self-hosted catalogs |

## What to do with the answers

1. Restate them in three lines so the user can correct you before any install.
2. Produce the shortlist table (Stage 1), naming one recommendation and one fallback.
3. Go to the approval gate. Nothing is installed before the user says yes.

If the answers contradict each other ("solo, no ceremony, but I want a PRD and architecture review"),
name the contradiction and ask which one wins - do not average them into a framework that fits neither.
