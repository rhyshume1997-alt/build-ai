#!/usr/bin/env python3
"""Claude Code PreToolUse hook: run the ship guard before git commit, git push or a deploy.

Wire it in .claude/settings.json (see references/claude-code-hook.md). Claude Code sends
the tool call as JSON on stdin. If the Bash command is a commit, push or deploy, this runs
ship_guard.py scan on the project and exits 2 (block, reason on stderr) when there is any
BLOCK finding. Everything else passes straight through with exit 0.

Settings: $SHIP_GUARD_SETTINGS, else .claude/ship-guard-settings.md in the project.
Site folder: $SHIP_GUARD_SITE, else the project folder ($CLAUDE_PROJECT_DIR or the cwd).
Fails closed: if the settings are missing or the guard cannot run, the command is blocked.
Python 3 standard library only.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

SHIP_CMD = re.compile(
    r"(^|[;&|(]\s*|\s)(git\s+(-C\s+\S+\s+)?(commit|push)\b"
    r"|vercel(\s+deploy)?(\s+--prod\b|\s+deploy\b)|netlify\s+deploy\b|firebase\s+deploy\b"
    r"|wrangler\s+(pages\s+)?deploy\b|(npm|pnpm|yarn)\s+(run\s+)?deploy\b|rsync\b[^\n]*\s\S+@\S+:|scp\b[^\n]*\s\S+@\S+:)")


def main():
    try:
        data = json.load(sys.stdin)
    except Exception:  # noqa
        print("ship guard: could not read the hook input; blocking to be safe", file=sys.stderr)
        return 2
    cmd = ((data.get("tool_input") or {}).get("command") or "")
    if not SHIP_CMD.search(cmd):
        return 0
    project = Path(os.environ.get("CLAUDE_PROJECT_DIR") or data.get("cwd") or os.getcwd())
    settings = Path(os.environ.get("SHIP_GUARD_SETTINGS") or project / ".claude" / "ship-guard-settings.md")
    site = Path(os.environ.get("SHIP_GUARD_SITE") or project)
    if not settings.is_file():
        print("ship guard: no settings file at %s. Create it from references/guard-settings-template.md "
              "before committing or deploying." % settings, file=sys.stderr)
        return 2
    guard = Path(__file__).resolve().parent / "ship_guard.py"
    args = [sys.executable, str(guard), "scan", str(site), "--settings", str(settings)]
    # A plain commit checks what is staged. If the same command also stages files
    # (git add ... && git commit, or commit -a / -am), the hook runs before that
    # happens, so check every file instead.
    if (re.search(r"\bgit\s+(-C\s+\S+\s+)?commit\b", cmd)
            and not re.search(r"\bgit\s+(-C\s+\S+\s+)?add\b", cmd)
            and not re.search(r"\s(--all\b|-[A-Za-z]*a[A-Za-z]*\b)", cmd)):
        args.append("--staged")
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode == 0:
        return 0
    lines = [l for l in r.stdout.splitlines() if l.startswith(("BLOCK", "CHECKED", "VERDICT", "INPUT ERROR"))]
    print("ship guard blocked: %s\n%s\nFix every BLOCK, get the change reviewed, then try again. "
          "Do not skip or edit the guard to get past it." % (cmd.strip()[:120], "\n".join(lines[:40])),
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
