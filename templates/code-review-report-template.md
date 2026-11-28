---
title: Read-Only Code Review — <Project Name>
status: active
updated: YYYY-MM-DD
okf_version: "0.2"
tags: [code-review, readonly, recommendations]
---

# Read-Only Code Review: `<Project Name>`

> **Safety Note:** This review was performed **100% read-only**. Zero files in `<Project Name>` were modified.

---

## Stage 1 — Concept Summary & Clarifications

### Plain-English Concept Summary
- **What it does:** `<1–3 sentence summary>`
- **Tech stack:** `<Languages, frameworks, libraries, APIs>`
- **Main user / data flow:** `<How a user interacts with it end-to-end>`
- **What's already working well:** `<2–3 genuine strengths>`

### Clarifying Questions & Answers
1. **Q:** `<Clarifying question about intent, UX, or architecture>`
   - **A:** `<Developer's answer>`
2. **Q:** `<Clarifying question>`
   - **A:** `<Developer's answer>`

---

## Stage 2 — Code Issues Found

### Critical / Security & Secrets Hygiene
- **`path/to/file:L10`** — `<Issue description & why it matters>` → **Fix:** `<Concrete fix>`

### Bugs & Edge Cases
- **`path/to/file:L42`** — `<Issue description & why it matters>` → **Fix:** `<Concrete fix>`

### Structure & Maintainability
- **`path/to/file:L88`** — `<Issue description & why it matters>` → **Fix:** `<Concrete fix>`

### Web UX, Accessibility & Performance
- **`path/to/file:L120`** — `<Issue description & why it matters>` → **Fix:** `<Concrete fix>`

---

## Prioritized Improvement Roadmap

### Tier 1 — Quick Wins (`< 30 min`)
- [ ] `<High-impact, low-effort fix #1>`
- [ ] `<High-impact, low-effort fix #2>`

### Tier 2 — Structural & Project Organization Upgrades
- [ ] `<Modularization, folder cleanup, or adopting Antigravity Projects + OKF docs/>`
- [ ] `<Testing / linting / .env hygiene>`

### Tier 3 — AI & Next-Level Ideas
- [ ] `<Optional AI feature or architecture upgrade tailored to the project>`

---

## Next Step (If You Want to Apply Changes Safely)
1. Create a fresh branch in your project repo: `git checkout -b refactor/review-improvements`
2. Tackle **one Tier 1 item at a time**, updating `docs/log.md` and running `/compact` between tasks.
