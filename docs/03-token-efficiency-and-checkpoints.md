---
title: Token Efficiency & Between-Task Checkpoints
status: active
updated: 2026-11-27
okf_version: "0.2"
tags: [tokens, compact, checkpoints, quota, google-ai-pro]
---

# 03 — Token Efficiency & Between-Task Checkpoints

## Why Checkpoints Save Massive Tokens (and Make `agy` Smarter)
Every time you send a message in a long chat, the AI re-reads **the entire conversation history**.
- Turn 5 of a clean chat: fast, cheap, razor-sharp focus.
- Turn 45 of a sprawling chat full of old stack traces and file dumps: **5x–10x more tokens per turn**, slower responses, and higher chance of the agent forgetting earlier rules.

That's why `AGENTS.md` in this repo enforces a **Between-Task Checkpoint** after every completed milestone:

```text
Finish Task ──► 1. Document in OKF (docs/log.md + concepts/)
            ──► 2. Check /context
            ──► 3. Run /compact
            ──► 4. Start Next Task Fresh & Fast!
```

---

## The 4 Rules of Token-Efficient Coding in `agy`

### 1. Document First, Then `/compact`
Never compact *before* saving important decisions! First tell `agy`:
> `Update docs/log.md with what we just finished, then I'll compact.`

Once it's written to disk in `docs/`, run `/compact`. Now your durable memory lives in clean markdown files (tiny tokens to reload) instead of raw chat logs!

### 2. Watch `/context` Like a Fuel Gauge
- Run `/context` between tasks.
- If you're switching from one topic to another (e.g., finished fixing CSS layout → now adding an API route), **always `/compact`** — even if your window isn't full yet.

### 3. Plan Before Coding (`/planning` & `/grill-me`)
- Asking an agent to "just build it" on a vague prompt often burns 15 turns fixing misunderstandings.
- Spending 2 turns with `/planning` or `/grill-me` up front usually cuts total token usage in half.

### 4. Use Your Google AI Pro Dual Quota Pools Wisely
- Your **Google AI Pro** subscription inside Antigravity gives you access to **both** the **Gemini** model pool and the **Claude** model pool (with separate 5-hour and weekly limits).
- Keep fast, routine tasks lightweight, and if one 5-hour pool starts getting busy during a big coding marathon, you can switch models in Antigravity without losing your `docs/` OKF context!
