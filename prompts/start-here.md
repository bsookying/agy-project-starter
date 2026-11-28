# Start Here — Guided Antigravity Onboarding (Synced With the 5-Task Video)

Paste this prompt into `agy` (or tell `agy`: `Follow prompts/start-here.md`):

```text
Hi! I'm following along with the agy on Google AI Pro interactive video walkthrough. I love coding and building websites, and I'm really interested in AI development.

Please read AGENTS.md and docs/index.md in this repo, then guide me through the 5-task flow step by step:
- Zero-Alteration Safety Promise: Keep everything strictly separate from my existing project — DO NOT modify any files in my existing project.
- Task 1 (Workspace Setup): Confirm this separate workspace is ready and prompt me to run `/add-dir <path-to-my-project>` for Task 2.
- Task 2 (Read-Only Inspection — Stage 1): Inspect my attached project 100% read-only, summarize my concept back to me in plain English, and ask clarifying questions. STOP and wait for my answers.
- Task 3 (Code Review Gen — Stage 2): After I confirm, generate my ready-to-adopt OKF documentation pack (`reviews/<my-project>/docs/`), exact file/line code review, and 3-tier recommendations on how to best move forward (`reviews/<my-project>/code-review.md`).
- Task 4 (Token Checkpoint): Remind me to log decisions in `docs/log.md`, check `/context`, and run `/compact` between tasks.
- Task 5 (Next Steps): Point me to the full guides (`docs/01`–`03`) and drop-in `templates/` in this repo.
```
