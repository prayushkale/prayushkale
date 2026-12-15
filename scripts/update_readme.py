#!/usr/bin/env python3
"""Update the auto-synced Recently Active Public Repos section in README.md.

Uses only the Python standard library so the GitHub Action needs zero pip installs.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("GITHUB_USERNAME", "prayushkale")
MAX_REPOS = 5
MAX_DESC_LEN = 135

START_MARKER = "<!-- RECENT_REPOS:START -->"
END_MARKER = "<!-- RECENT_REPOS:END -->"

# Repos explicitly excluded from the auto-synced public activity list
# (profile repo, unshareable take-home, internal scratch, one-day vibe-coded builds).
EXCLUDED_REPOS = {
    "prayushkale",
    "general-machines-assignment",
    "easy-recommendations",
    "free-alternatives",
    "poisoned-readme-replay",
    "magic-pencil-app",
    "tatkal-trainer",
    "premium-melt",
    "wink-discography",
    "anri-discography",
    "takako_okamura",
    "portfolio",
    "winstarDeveloper",
    "homebrew-tap",
    "bagh",
}


def fetch_public_repos(username: str, token: str | None) -> list[dict]:
    url = f"https://api.github.com/users/{username}/repos?type=owner&sort=pushed&per_page=50"
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "prayushkale-profile-readme-updater",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def truncate(text: str, limit: int) -> str:
    clean = " ".join(text.strip().split())
    if len(clean) <= limit:
        return clean
    cut = clean[: limit - 1].rsplit(" ", 1)[0].rstrip(".,;:—–-")
    return f"{cut}…"


def format_pushed_date(iso_str: str | None) -> str:
    if not iso_str:
        return ""
    parsed = dt.datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
    return parsed.strftime("%b %Y")


def render_repos_markdown(repos: list[dict]) -> str:
    selected: list[dict] = []
    for repo in repos:
        name = repo.get("name", "")
        if (
            repo.get("private")
            or repo.get("fork")
            or repo.get("archived")
            or name in EXCLUDED_REPOS
        ):
            continue
        desc = (repo.get("description") or "").strip()
        if not desc:
            continue
        selected.append(repo)
        if len(selected) >= MAX_REPOS:
            break

    if not selected:
        return "_No recent public repositories found._"

    lines: list[str] = []
    for repo in selected:
        name = repo["name"]
        url = repo["html_url"]
        lang = repo.get("language") or "Docs"
        pushed = format_pushed_date(repo.get("pushed_at"))
        meta = f"{lang} · {pushed}" if pushed else lang
        desc = truncate(repo["description"], MAX_DESC_LEN)
        homepage = (repo.get("homepage") or "").strip()
        live_part = (
            f" · [live]({homepage})"
            if homepage.startswith("https://")
            and "github.com/prayushkale" not in homepage
            and homepage.rstrip("/") != "https://prayush.dev"
            and "prayush.dev/#lab" not in homepage
            else ""
        )
        lines.append(f"- [**{name}**]({url}) *({meta})* — {desc}{live_part}")

    return "\n".join(lines)


def replace_section(readme: str, rendered: str) -> str:
    pattern = re.compile(
        rf"({re.escape(START_MARKER)})(.*?)({re.escape(END_MARKER)})",
        flags=re.DOTALL,
    )
    if not pattern.search(readme):
        raise ValueError(f"Markers {START_MARKER} .. {END_MARKER} not found in README.md")
    return pattern.sub(rf"\1\n{rendered}\n\3", readme, count=1)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--readme",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "README.md",
        help="Path to README.md",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Print rendered section without modifying README.md",
    )
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    repos = fetch_public_repos(USERNAME, token)
    rendered = render_repos_markdown(repos)

    if args.dry_run:
        print(rendered)
        return 0

    original = args.readme.read_text(encoding="utf-8")
    updated = replace_section(original, rendered)
    if updated == original:
        print("README.md already up to date.")
        return 0

    args.readme.write_text(updated, encoding="utf-8")
    print("Updated README.md with latest public repositories.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
