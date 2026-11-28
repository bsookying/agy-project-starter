# AGENTS.md — Project Rules Template (Drop-In for Your Own Projects)

> Copy this file to the root of any **new** (or newly branched) website or AI project to give `agy` built-in OKF documentation and token-efficient `/compact` checkpoints.

## Project Context
- **Read Docs First:** Before proposing changes or writing code, read `docs/index.md` and `docs/log.md`. Never guess architecture or file paths.
- **Keep It Clean:** Prefer small, focused diffs. Never commit `.env`, API keys, or OAuth tokens.

## Planning & Code Quality
- For multi-file features or refactors, propose a short step-by-step plan first (or use `/planning`).
- Cite exact file paths and verify builds/tests/linters after edits.
- For web projects: check responsive layout, keyboard/accessibility basics, and clean error states.
- For AI features: keep prompts modular, store keys in `.env`, and validate structured outputs.

## Mandatory Between-Task Checkpoint (Document + `/compact`)
At the end of every completed task or milestone, ALWAYS output:

```markdown
---
### Task Checkpoint — Document & Compact
- **OKF Docs Updated?** [Logged in `docs/log.md` / Say "update docs" to record this milestone]
- **Token Hygiene:** Run `/context` to check window size, then run `/compact` before starting the next task.
- **Next Suggested Task:** <1-line next step>
---
```
