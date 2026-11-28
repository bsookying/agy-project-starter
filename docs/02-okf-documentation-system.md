---
title: OKF v0.2 Documentation System for Web & AI Projects
status: active
updated: 2026-11-27
okf_version: "0.2"
tags: [okf, documentation, architecture, context-engineering]
---

# 02 — OKF Documentation System (Open Knowledge Format v0.2)

## Why OKF? (Plain English)
When you build websites or AI apps with an AI coding agent, the #1 reason agents make silly mistakes or burn tokens is **context drift** — the agent forgets *why* you built something a certain way and re-reads 30 files every session.

**OKF (Open Knowledge Format v0.2)** fixes that with 3 lightweight markdown files inside `docs/`:

```text
your-project/
├── AGENTS.md                  # Rules the agent reads automatically on startup
└── docs/
    ├── index.md               # Table of contents (Progressive Disclosure)
    ├── log.md                 # Short reverse-chronological session changelog
    └── concepts/              # 1 focused file per key topic (architecture, auth, ui, ai-prompts)
        └── project-architecture.md
```

## The 3 Pillars of OKF
1. **Progressive Disclosure (`docs/index.md`)**:
   - Instead of dumping everything into one giant `README.md`, `index.md` is a tiny map. The agent reads `index.md` first (~300 tokens), then opens **only** the 1 concept doc it actually needs for the current task.
2. **YAML Frontmatter on Every Doc**:
   ```yaml
   ---
   title: Short Clear Title
   status: active          # draft | active | deprecated
   updated: 2026-11-27
   okf_version: "0.2"
   tags: [frontend, routing, api]
   ---
   ```
3. **Living Decision Log (`docs/log.md`)**:
   - At the end of every coding session (or before `/compact`), write 3–5 bullet points: *what changed, why you chose that approach, and what's next*.
   - Next time you open `agy`, it reads `docs/log.md` and picks up in 5 seconds with zero wasted tokens!

## How to Apply This to Your Website or AI Project
- Start with just **1 concept file**: `docs/concepts/project-architecture.md` (copy from `templates/okf-concept-template.md`).
- Add a new concept doc **only when a topic gets complex** (e.g., `docs/concepts/design-system.md`, `docs/concepts/api-routes.md`, `docs/concepts/ai-prompts-and-evals.md`).
- Keep every concept doc short (`< 150 lines`) and factual — if the code changes, update the concept doc at the checkpoint!
