# Antigravity Project Starter (`agy-project-starter`)

A clean, **non-destructive** starter kit for **Google Antigravity CLI (`agy`)** + **Google AI Pro**.  
Built for developers who love coding, building websites, and exploring AI development—and want a rock-solid project structure, **OKF (Open Knowledge Format)** documentation, **token-efficient `/compact` checkpoints**, and a **safe read-only code review** of an existing project without touching a single line of its code.

---

## Paste This Into `agy` to Start Rolling (30 Seconds)

Open your terminal, run `agy`, and paste this single message:

```text
Clone https://github.com/bsookying/agy-project-starter into a new folder called agy-project-starter (separate from my existing project), read its AGENTS.md and prompts/start-here.md, and guide me through onboarding step by step. Do not modify any files in my existing project.
```

> **Already cloned this repo?** Just `cd agy-project-starter`, run `agy`, and type:
> `Read AGENTS.md and start onboarding.`

---

## What Happens Next (Your Guided Flow)

| Step | What `agy` Does With You | Time |
| --- | --- | --- |
| **1. Workspace & Safety Check** | Sets up this starter repo as a clean [Antigravity Project](https://antigravity.google/docs/projects/) completely separate from your existing codebase. | `~2 min` |
| **2. Read-Only Code Review (Stage 1 — Understand First)** | Inspects your existing project **read-only** (zero edits!), summarizes your concept in plain English, and asks clarifying questions if anything isn't clear. | `~5 min` |
| **3. Read-Only Code Review (Stage 2 — Issues & Roadmap)** | Highlights concrete code issues (with file/line links) and delivers a prioritized improvement plan saved to `reviews/<your-project>-review.md`. | `~5 min` |
| **4. Structured Project System + OKF** | Shows you how to organize future and existing projects using [Antigravity Projects](https://antigravity.google/docs/projects/) + OKF v0.2 (`docs/index.md`, `docs/concepts/`, `docs/log.md`). | `~5 min` |
| **5. Token-Efficiency Rhythm** | Activates automatic **between-task checkpoints** that remind you to document progress and run `/compact` so your Google AI Pro quota stretches way further. | Ongoing |

---

## Strict Safety Promise

- **Your existing project is NEVER altered.** All review reports, OKF docs, and templates generated during onboarding live inside **this separate `agy-project-starter` repo** (`reviews/` and `docs/`).
- No files in your project are edited, formatted, deleted, or committed unless you later decide to open your own branch and explicitly ask for changes.

---

## What's Inside This Repo

- [`AGENTS.md`](AGENTS.md) — Coaching rules, read-only review guardrails, OKF standards, and automatic between-task **Document + `/compact`** checkpoints.
- [`prompts/start-here.md`](prompts/start-here.md) — Step-by-step onboarding flow.
- [`prompts/code-review-readonly.md`](prompts/code-review-readonly.md) — Reusable read-only code review prompt for any web or AI project.
- [`docs/index.md`](docs/index.md) — OKF v0.2 progressive-disclosure documentation index.
- [`docs/01-antigravity-projects-guide.md`](docs/01-antigravity-projects-guide.md) — Practical guide to [Antigravity Projects](https://antigravity.google/docs/projects/), `--add-dir`, permissions, and essential `agy` slash commands.
- [`docs/02-okf-documentation-system.md`](docs/02-okf-documentation-system.md) — How to keep lightweight, AI-friendly project docs that stop context drift.
- [`docs/03-token-efficiency-and-checkpoints.md`](docs/03-token-efficiency-and-checkpoints.md) — Mastering `/context`, `/compact`, `/planning`, and Google AI Pro's dual Gemini + Claude quota pools.
- [`templates/`](templates/) — Drop-in templates for `AGENTS.md`, OKF concepts, and code review reports.
- [`scripts/check_setup.py`](scripts/check_setup.py) — Zero-dependency Python health check to verify your OKF docs and `.gitignore` hygiene.

---

## Quick Verification

Run the built-in starter health check anytime:

```bash
python scripts/check_setup.py
```
