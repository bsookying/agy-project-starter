# Read-Only Code Review Prompt (Zero-Alteration)

Use this prompt anytime you want `agy` to review a website or AI project **without touching a single file in that project**.

First, attach your project directory inside `agy`:
```text
/add-dir /path/to/your-project
```

Then paste:
```text
Perform a strict READ-ONLY code review of the project I just attached via /add-dir, following Rule 1 and Rule 3 in AGENTS.md.

CRITICAL SAFETY RULE:
- Do NOT create, edit, format, or delete ANY file inside my attached project folder.
- Write all review outputs ONLY inside this agy-project-starter repo under reviews/.

Follow the 2-Stage Protocol:
- Stage 1: Inspect the codebase read-only, summarize my concept/architecture/user flow in plain English, and ask 2–4 clarifying questions about anything unclear. STOP and wait for my answers before critiquing.
- Stage 2 (after I reply): Highlight concrete code issues (with exact file paths & line numbers) and give me a prioritized improvement roadmap (Quick Wins, Structural Upgrades, Web/AI Best Practices), saved to reviews/<project-name>-review.md using templates/code-review-report-template.md.

End each stage with the Task Checkpoint (OKF documentation + /compact reminder).
```
