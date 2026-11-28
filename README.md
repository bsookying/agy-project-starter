# Antigravity Project Starter (`agy-project-starter`)

A clean, **non-destructive** starter kit for **Google Antigravity CLI (`agy`)** + **Google AI Pro**.  
Built for developers who love coding, building websites, and exploring AI development—and want to **document and review their current AI project safely**, build a rock-solid project structure with **OKF (Open Knowledge Format)**, and stay token-efficient with built-in **`/compact` checkpoints** without touching a single line of their existing code.

---

## Watch First: Interactive Video Walkthrough (Watch, Pause & Follow Along)

[![Watch: agy on Google AI Pro — Interactive Follow-Along Setup](https://img.youtube.com/vi/I31WPpWabV8/hqdefault.jpg)](https://youtu.be/I31WPpWabV8)

**[▶ Watch on YouTube: `agy` on Google AI Pro — Interactive Setup & Read-Only Code Review (5:59)](https://youtu.be/I31WPpWabV8)**

---

## Task 1 — Clone Locally, Launch `agy` & Paste the Starter Prompt (Video `1:16`)

### 1. Copy this repo locally (in a separate folder from your existing project)
Open your terminal (Mac Terminal or Windows PowerShell) and run:

```bash
git clone https://github.com/bsookying/agy-project-starter.git
cd agy-project-starter
agy
```

### 2. Paste this starter prompt into `agy`
Once `agy` opens inside `agy-project-starter`, paste this single message:

```text
Read AGENTS.md and prompts/start-here.md, and guide me through onboarding step by step. Do not modify any files in my existing project.
```

> **Didn't clone first?** If you already have `agy` open in another folder, paste:  
> `Clone https://github.com/bsookying/agy-project-starter into a new folder called agy-project-starter (separate from my existing project), read its AGENTS.md and prompts/start-here.md, and guide me through onboarding step by step. Do not modify any files in my existing project.`

---

## Follow-Along 5-Task Game Plan (Synced With the Video)

| Task | Video Chapter | What You Do (Watch → Pause → Action) |
| --- | --- | --- |
| **Task 1 — Workspace Setup** | [`1:16`](https://youtu.be/I31WPpWabV8?t=76) | Clone `agy-project-starter` locally (`git clone` → `cd agy-project-starter`), run `agy`, and paste the **Starter Prompt** above. **Pause at `1:44`** while `agy` bootstraps this separate workspace. |
| **Task 2 — Read-Only Inspection (Stage 1)** | [`1:53`](https://youtu.be/I31WPpWabV8?t=113) | Inside `agy`, run `/add-dir <path-to-your-project>`. **Pause at `2:16`** while `agy` inspects your project **100% read-only**, generates a plain-English concept summary, and asks clarifying questions. |
| **Task 3 — Code Review Gen (Stage 2)** | [`2:49`](https://youtu.be/I31WPpWabV8?t=169) | Answer `agy`'s clarifying questions to confirm understanding. **Pause at `3:16`** while Stage 2 generates your ready-to-adopt **OKF documentation pack** (`reviews/<project>/docs/`), exact file/line code review, and 3-tier recommendations (`reviews/<project>/code-review.md`). |
| **Task 4 — Token Checkpoint** | [`4:00`](https://youtu.be/I31WPpWabV8?t=240) | Practice the between-task optimization rhythm: log decisions in OKF `docs/log.md` → run `/context` → run `/compact`. **Pause at `4:32`** to try it live (and remember Google AI Pro's dual **Gemini + Claude** model pool!). |
| **Task 5 — Next Steps & GitHub Guides** | [`5:06`](https://youtu.be/I31WPpWabV8?t=306) | Come right back here to explore the full Antigravity Projects guide, OKF docs guide, token-efficiency guide, and drop-in templates for your next project. |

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
- [`docs/04-github-repo-and-pat-setup.md`](docs/04-github-repo-and-pat-setup.md) — Step-by-step guide to creating your own **private GitHub repo**, generating a **Fine-Grained PAT** safely, and pushing your workbench.
- [`templates/`](templates/) — Drop-in templates for `AGENTS.md`, OKF concepts, and code review reports.
- [`scripts/check_setup.py`](scripts/check_setup.py) — Zero-dependency Python health check to verify your OKF docs and `.gitignore` hygiene.

---

## Quick Verification

Run the built-in starter health check anytime:

```bash
python scripts/check_setup.py
```
