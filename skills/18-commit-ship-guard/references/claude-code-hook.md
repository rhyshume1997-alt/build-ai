# Wiring the guard so it runs every time

The skill can be run by asking ("check this before I deploy"). These four set-ups make it run without anyone remembering. Use the first two in Claude Code, the third for every other tool and for people, and the fourth as the backstop. Copy `scripts/ship_guard.py` and `scripts/pre_ship_hook.py` into the site repository, for example to `.claude/hooks/ship-guard/`, and save the settings as `.claude/ship-guard-settings.md`.

## 1. As Claude Code's `verify` skill (runs before each commit)

Claude Code's skills documentation says that when a session starts with a project, personal or enterprise skill named `verify` that Claude can invoke, Claude's commit instructions tell it to run that skill right before each commit, except for changes to docs or tests (Claude Code v2.1.286 or later; see https://code.claude.com/docs/en/skills, "Run your checks before each commit").

Either install this skill as `.claude/skills/verify/` and change its frontmatter `name` to `verify`, or keep it as `18-commit-ship-guard` and add a small `.claude/skills/verify/SKILL.md`:

```markdown
---
name: verify
description: Run before every commit, push or deploy of this site. Runs the Commit and Ship Guard checklist (G1 to G9) on the staged files and stops the commit on any BLOCK.
---
Follow the 18-commit-ship-guard skill. Run:
python3 .claude/hooks/ship-guard/ship_guard.py scan . --settings .claude/ship-guard-settings.md --staged
If the verdict is DO NOT SHIP, do not commit. Write the Ship report, list every BLOCK with its fix, and stop for the reviewer. Never edit the review log, the settings or the guard to make it pass.
```

Do not set `disable-model-invocation: true` on it, or Claude will not get the instruction.

## 2. As a PreToolUse hook (blocks the command itself)

A skill is an instruction. A hook is enforced: Claude Code runs it before the Bash call and, if it exits 2, the call is blocked and the reason (stderr) goes back to Claude. Add to `.claude/settings.json` (committed, so it applies to everyone on the project):

```json
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          {
            "type": "command",
            "command": "python3",
            "args": ["${CLAUDE_PROJECT_DIR}/.claude/hooks/ship-guard/pre_ship_hook.py"],
            "onFailure": "block"
          }
        ]
      }
    ]
  }
}
```

`pre_ship_hook.py` lets every command through except `git commit`, `git push`, `vercel --prod` or `vercel deploy`, `netlify deploy`, `firebase deploy`, `wrangler deploy`, `npm/pnpm/yarn run deploy`, and `rsync` or `scp` to a remote host. For those it runs the scan (`--staged` for a plain commit; every file for a push, a deploy, `git commit -a`, or a command that also runs `git add`, because the hook runs before that `git add` does) and exits 2 with the BLOCK lines if anything blocks. If the settings file is missing it blocks too. `onFailure: "block"` (Claude Code v2.1.295 or later) also blocks the command if the hook itself cannot start; without it, a broken hook lets everything through. Use `SHIP_GUARD_SETTINGS` and `SHIP_GUARD_SITE` environment variables if the settings or site folder live elsewhere (for example a site in `public/`). See https://code.claude.com/docs/en/hooks for exit code 2 and `onFailure`.

On Windows, use `python` or `py` in place of `python3` if that is how Python is installed.

## 3. As a plain git pre-commit hook (any tool, any person)

GitHub Copilot, Grok Build and people at the keyboard all commit through git. Save as `.git/hooks/pre-commit` and make it executable (`chmod +x`):

```sh
#!/bin/sh
python3 .claude/hooks/ship-guard/ship_guard.py scan . --settings .claude/ship-guard-settings.md --staged
```

A non-zero exit stops the commit. `git commit --no-verify` skips git hooks, which is why the fourth set-up exists.

## 4. In CI before the deploy (the backstop)

Run the same scan, on every file, in the pipeline that deploys, and make the deploy depend on it. For GitHub Actions:

```yaml
- name: Ship guard
  run: python3 .claude/hooks/ship-guard/ship_guard.py scan . --settings .claude/ship-guard-settings.md
```

Also turn on the git host's own secret scanning and push protection where available. The guard's patterns are a short, readable list; a dedicated scanner such as gitleaks or TruffleHog covers far more key formats, and both can run beside it.

## Limits

- Hooks can be skipped or removed by anyone with access to the repository. The guard is a guardrail, not a policy. The reviewer owns the decision.
- The guard reads files. It does not submit forms, load pages in a browser or read git history.
- An agent must never edit the guard, the settings or the review log to get past a block. If the guard is wrong, it says so in Part D and the reviewer changes the settings.
