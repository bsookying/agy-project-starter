#!/usr/bin/env python3
"""Zero-dependency health check for agy-project-starter.

Verifies:
1. Core starter files exist (README.md, AGENTS.md, prompts, templates, docs).
2. All OKF markdown docs in docs/ contain valid YAML frontmatter (title, status, updated, okf_version).
3. .gitignore protects .env and secret key files.
4. No accidental .env or secret files are sitting in the repo.
"""

from __future__ import annotations

import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    ".gitignore",
    "prompts/start-here.md",
    "prompts/code-review-readonly.md",
    "docs/index.md",
    "docs/log.md",
    "docs/01-antigravity-projects-guide.md",
    "docs/02-okf-documentation-system.md",
    "docs/03-token-efficiency-and-checkpoints.md",
    "docs/04-github-repo-and-pat-setup.md",
    "docs/concepts/project-architecture.md",
    "templates/okf-concept-template.md",
    "templates/project-agents-template.md",
    "templates/code-review-report-template.md",
    "reviews/README.md",
]

REQUIRED_FRONTMATTER_KEYS = ("title:", "status:", "updated:", "okf_version:")
REQUIRED_GITIGNORE_PATTERNS = (".env", "*secret*.json", "*token*.json")


def check_frontmatter(md_path: pathlib.Path) -> list[str]:
    text = md_path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return [f"{md_path.relative_to(ROOT)}: missing YAML frontmatter"]
    parts = text.split("---", 2)
    if len(parts) < 3:
        return [f"{md_path.relative_to(ROOT)}: unclosed YAML frontmatter"]
    header = parts[1]
    missing = [k for k in REQUIRED_FRONTMATTER_KEYS if k not in header]
    if missing:
        return [f"{md_path.relative_to(ROOT)}: missing frontmatter keys {missing}"]
    return []


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    for md in sorted((ROOT / "docs").rglob("*.md")):
        errors.extend(check_frontmatter(md))

    gitignore = (ROOT / ".gitignore").read_text(encoding="utf-8") if (ROOT / ".gitignore").is_file() else ""
    for pat in REQUIRED_GITIGNORE_PATTERNS:
        if pat not in gitignore:
            errors.append(f".gitignore missing safety pattern: {pat}")

    for secret_name in (".env", ".env.local"):
        if (ROOT / secret_name).exists():
            errors.append(f"Secret file found in starter repo (remove it): {secret_name}")

    if errors:
        print("FAIL — agy-project-starter health check found issues:")
        for err in errors:
            print(f"  - {err}")
        return 1

    okf_count = len(list((ROOT / "docs").rglob("*.md")))
    print(f"PASS — agy-project-starter is healthy ({len(REQUIRED_FILES)} core files, {okf_count} OKF v0.2 docs verified).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
