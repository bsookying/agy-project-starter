---
title: Setting Up Your Own GitHub Repo & Personal Access Token (PAT)
status: active
updated: 2026-11-27
okf_version: "0.2"
tags: [github, git, pat, security, setup]
---

# 04 — Setting Up Your Own Private GitHub Repo & PAT

When you clone `bsookying/agy-project-starter`, `git` starts pointing at the original starter repo (`origin`). To save your own code reviews (`reviews/`), OKF docs, and project templates safely to **your own GitHub account**, follow these 3 quick steps (`~5 min`).

---

## Step 1 — Create Your Own Private GitHub Repo (`~1 min`)
1. Go to **[https://github.com/new](https://github.com/new)** while signed into your GitHub account.
2. **Repository name:** `agy-project-starter` *(or `my-agy-workbench`)*
3. **Visibility:** Select **Private** *(recommended so your personal code reviews & project notes stay private)*.
4. Leave **"Add a README"**, **".gitignore"**, and **"license"** **unchecked** (you already have them locally).
5. Click **Create repository** and copy your new repo URL:
   `https://github.com/<YOUR-USERNAME>/agy-project-starter.git`

---

## Step 2 — Create a Fine-Grained GitHub Personal Access Token (PAT) (`~2 min`)

> **Security Rule:** Treat your PAT like a password. **NEVER** paste it into chat, commit it to Git, or save it inside a tracked file.

1. Open **[https://github.com/settings/personal-access-tokens/new](https://github.com/settings/personal-access-tokens/new)** (GitHub → Settings → Developer settings → Personal access tokens → **Fine-grained tokens** → **Generate new token**).
2. **Token name:** `agy-local-dev`
3. **Expiration:** `90 days` (safe default you can rotate later).
4. **Repository access:** Choose **Only select repositories** → pick your new `agy-project-starter` repo *(plus any other repos you want to push to)*.
5. **Permissions → Repository permissions:**
   - **Contents:** `Read and write` *(required for `git push` / `git pull`)*
   - **Metadata:** `Read-only` *(auto-selected)*
   - *(Optional)* **Pull requests:** `Read and write` *(if you want to open PRs later)*
6. Click **Generate token** and copy the token (`github_pat_...`) — GitHub only shows it once!

> **Alternative (Zero-PAT Option):** If you have GitHub CLI (`gh`) installed, you can simply run `gh auth login` and sign in via your browser instead of managing a PAT manually.

---

## Step 3 — Point Your Local Repo to Your GitHub & Push (`~2 min`)

Run these commands inside your `agy-project-starter` folder:

```bash
# 1. Repoint origin to YOUR new private repo
git remote set-url origin https://github.com/<YOUR-USERNAME>/agy-project-starter.git

# 2. Verify your Git identity (one-time)
git config user.name "Your Name"
git config user.email "you@example.com"

# 3. Push main to your private repo
git push -u origin main
```

When Git prompts for credentials:
- **Username:** `<YOUR-USERNAME>`
- **Password:** Paste your **Fine-Grained PAT** (`github_pat_...`) — *not* your GitHub account password.
- On Windows (Git Credential Manager) and macOS (Keychain), Git caches it securely so you won't have to paste it again!

---

## Quick Verification
Run:
```bash
git remote -v
git status
```
You should see `origin` pointing to `https://github.com/<YOUR-USERNAME>/...` and a clean working tree on `main`.
