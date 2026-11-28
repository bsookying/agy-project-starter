---
title: Antigravity Projects & CLI Quickstart Guide
status: active
updated: 2026-11-27
okf_version: "0.2"
tags: [antigravity, projects, agy, cli, workspace]
---

# 01 — Antigravity Projects & `agy` CLI Guide

Official docs: **[https://antigravity.google/docs/projects/](https://antigravity.google/docs/projects/)**

## Why Use Antigravity Projects?
In Google Antigravity, **Projects** are clean workspace containers that isolate:
1. **Folder & Access Scope** — Exactly which directories an agent can see and touch.
2. **Project-Scoped Rules (`AGENTS.md`)** — Your coding conventions, safety guardrails, and documentation standards loaded automatically on startup.
3. **Conversation & Task History** — Keeping each project's sessions, refactors, and bug fixes neatly separated instead of mixed into one messy chat.

---

## Essential `agy` Commands for Daily Dev Work

### Starting & Resuming
```bash
agy                              # Start an interactive session in the current folder
agy -c                           # Continue your most recent session
agy --add-dir ../my-website      # Attach another folder to inspect alongside this workspace
```

### Must-Know In-Session Slash Commands
| Command | What It Does | When to Use It |
| --- | --- | --- |
| `/antigravity-guide` | Opens the built-in interactive `agy` cheat sheet right in your terminal. | First day & whenever you forget a command. |
| `/add-dir <path>` | Attaches another local directory to your active session. | Inspecting your existing project **read-only** from inside `agy-project-starter`. |
| `/planning` | Forces the agent to write a step-by-step plan before editing code. | Before any multi-file feature or refactor. |
| `/grill-me` | Agent interviews you to surface edge cases before building. | When a feature idea is still fuzzy. |
| `/context` | Shows how full your current token context window is. | Between tasks, right before `/compact`. |
| `/compact` | Summarizes & trims conversation history to free up tokens. | **After every completed task** (see Guide 03). |
| `/permissions` | Configures `allow` / `ask` / `deny` safety rules. | Locking down destructive commands or external folders. |
| `/learn` | Saves a correction or best practice into persistent rules. | When you teach the agent a habit you want it to remember forever. |

---

## Recommended Multi-Project Folder Layout
Keep one clean parent folder for all your repos so each becomes its own tidy Antigravity Project:

```text
~/projects/
├── agy-project-starter/        # Your safe review & template workbench (THIS repo)
├── my-portfolio-site/          # Website project #1 (its own Git repo + AGENTS.md + docs/)
└── my-first-ai-app/            # AI project #2 (its own Git repo + AGENTS.md + docs/)
```

> **Pro Tip:** Never mix code review notes or experimental docs into a production website repo until you're ready. Use `agy-project-starter` + `/add-dir ../my-portfolio-site` to inspect safely, then copy `templates/project-agents-template.md` into your real repo when you want to adopt the structure!
