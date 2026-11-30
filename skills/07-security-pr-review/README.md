# Day 7: Security and PR Review

A portable Agent Skill that reviews a pull request or pending diff in two passes — **security** (injection, secrets, auth/IDOR, XSS, crypto, CI risks) and **merge-readiness** (bugs, tests, breaking changes) — and returns one report with file:line, severity, confidence and a suggested fix. Read-only until a human says otherwise.

## Use cases
- Second-opinion review of AI-written code in a fresh session before merging.
- Pre-merge check for client website changes (contact forms, uploads, payments, logins).
- Small teams without a dedicated security reviewer who want a consistent checklist on every PR.
- Agencies/freelancers offering a "pre-launch code review" add-on.

## Who pays for it
- Solo builders and small agencies shipping client sites and apps with AI assistance.
- Startups with a few developers and no security staff.
- Sell as: a fixed-fee pre-launch review per PR/release, or a monthly "every PR reviewed" retainer. Price it yourself; no market price is claimed here.

## What's in the folder
- `SKILL.md` — the skill
- `scripts/scan_diff.py` — optional Python standard-library pre-pass (leads only)
- `tests/` — fictional vulnerable and clean diffs
- `TESTING.md` — what was run and the results
- `examples/` — example reports (clearly labelled)

## Evidence of demand (posts read on 30 Nov 2026)
Usage evidence, not sales figures:
- Anthropic's announcement of automated security reviews in Claude Code (`/security-review` + GitHub Action) on r/ClaudeAI — https://www.reddit.com/r/ClaudeAI/comments/1mjc40q/claude_code_now_has_automated_security_reviews/
- r/ClaudeCode `/security-review` thread: useful first pass on diffs, pair with Semgrep/gitleaks, false positives, only pending changes — https://www.reddit.com/r/ClaudeCode/comments/1tboswu/securityreview/
- r/ClaudeCode: run `/security-review` and `/code-review` in a fresh session before merge — https://www.reddit.com/r/ClaudeCode/comments/1x3wqq2/how_do_you_get_claude_code_to_write_clean_safe/
- X: "/code-review and /security-review … crazy good" — https://x.com/ann_nnng/status/2115301458786803944
- X: reviews before every PR with a REVIEW.md — https://x.com/promptslap/status/2112142107301278091
- X: https://x.com/honeybadger1742/status/2063902481302872310 , https://x.com/karimov_elshad/status/2120796240938246360 , https://x.com/LevelNexAI/status/2101431156256153683

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot / Agent Skills hosts, Grok Build (`~/.grok/skills/`). Complements, not replaces, Claude Code's built-in `/security-review`.

Not a penetration test or compliance audit.
