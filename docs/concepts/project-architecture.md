---
title: Project Architecture (Starter Concept Template)
status: draft
updated: 2026-11-27
okf_version: "0.2"
tags: [architecture, template, web, ai]
---

# Project Architecture

> Replace the placeholders below once you've completed your Stage 1 Concept Summary or when starting a new web/AI project.

## 1. Purpose & Target User
- **What this project does:** `[1–2 plain-English sentences]`
- **Who it's for:** `[Target user / audience]`
- **Core problem solved:** `[What pain point or goal this addresses]`

## 2. Tech Stack
- **Frontend:** `[e.g., HTML/CSS/JS, React, Next.js, Vite, Tailwind]`
- **Backend / APIs:** `[e.g., Node/Express, FastAPI, Supabase, Serverless]`
- **AI / Models (if any):** `[e.g., Gemini API via google-genai, structured JSON outputs]`
- **Hosting / Deployment:** `[e.g., Vercel, Netlify, GitHub Pages, Cloud Run]`

## 3. Folder Structure
```text
src/
├── components/     # Reusable UI pieces
├── pages/          # Routes / views
├── lib/            # API clients, helpers, AI prompt wrappers
└── styles/         # CSS / design tokens
```

## 4. Key Architectural Decisions
- **[Decision 1]:** Why we chose it and what trade-offs we accepted.
- **[Decision 2]:** Secrets are stored strictly in `.env` (never committed to Git).
