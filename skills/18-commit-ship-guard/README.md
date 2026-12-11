# Day 18: Commit and Ship Guard

A portable Agent Skill that runs a named verify checklist on a website or small web app before every commit, push or deploy, so a client site does not ship a secret, a broken form or a change nobody read. Nine checks, the same every time: live keys and passwords in files (G1), `.env` and Claude Code's `.claude/settings.local.json` in the change (G2), missing ignore rules (G3), forms that post nowhere, to localhost, by GET or with fields that have no name (G4), broken internal links and assets (G5), merge conflict markers, localhost addresses and a staging `noindex` left on (G6), debug leftovers (G7), oversized files (G8), and any changed file that a named reviewer has not signed off at its current content (G9, checked by file hash). It writes a short Ship report with SHIP or DO NOT SHIP and a fix for every finding, shows secrets only as a masked hint, and never commits, deploys, rotates a key or signs a review itself.

It comes with a Python checker (standard library only), a Claude Code PreToolUse hook that blocks `git commit`, `git push` and common deploy commands when the guard says no, and the set-up to run it as Claude Code's `verify` skill, which Claude Code runs right before each commit.

## Use cases
- A web designer or freelancer who builds client sites with Claude Code, Copilot or Grok and wants a gate that stops an agent committing a key, a `.env` or a half-finished page.
- A small agency where the contact or quote form has broken after a deploy before, and leads went missing for weeks before anyone noticed.
- A site on a care plan that gets small edits every month: every edit is checked and signed off by a named person before it goes live.
- A business owner who lets an AI assistant edit their own site and wants a simple rule: nothing ships until a person has read it and the checklist is clean.
- A developer who already runs gitleaks or TruffleHog and wants the site-specific checks those tools do not cover (forms, links, noindex, review sign-off).

## Who buys it
- Web designers, freelancers and small agencies who build and maintain static, WordPress-exported, Next.js or similar sites for small businesses and trades.
- Owner-run businesses that edit their own site with an AI coding tool.
- Automation and AI consultants who set up Claude Code, Copilot or Grok for a client and need a safe default before handing it over.
- Sell it as a set-up service: agree the form endpoints, required fields and pages that may be hidden, name the reviewer, install the hook, the `verify` skill, a git pre-commit hook and a CI step, and run it once with the client on a deliberately broken copy so they can see what it stops. Add it to a monthly care plan so every change is checked and logged. Price it yourself; no time-saved, leak-prevented or revenue figures are claimed here.

## How to sell it
1. Ask who can change the live site today, how a change reaches it, and who checks it first. For most small sites the answer is "whoever has the login, and nobody".
2. Ask when the contact form was last tested from the live site, and whether a key or password has ever been pasted into a file or a chat.
3. Fill in `references/guard-settings-template.md` with them. The questions that matter: where must each form send, who reviews changes, and who rotates a key if one leaks.
4. Show the demo: run `tests/make_bad_site.py`, then the guard on the broken copy. It blocks the fake live key, the `.env`, the form posting to localhost, the unnamed message box, the missing gallery page, the staging `noindex`, the merge markers and the changes nobody reviewed. Then show the hook stopping `git commit` and `vercel --prod`.
5. Keep the decision with the business. That is the selling point: the guard only reads and reports, a named person signs every change, and nothing ships on a DO NOT SHIP.

## What's in the folder
- `SKILL.md` - the skill: inputs, steps, the G1 to G9 checklist, the Ship report format and the read-only guardrails
- `references/guard-settings-template.md` - the settings sheet and the review log layout
- `references/ship-checklist.md` - every check in full, which files are checked, how to fix each finding, and the report rules
- `references/claude-code-hook.md` - running it as Claude Code's `verify` skill, as a PreToolUse hook, as a git pre-commit hook and in CI
- `scripts/ship_guard.py` - the guard: `scan`, `report` and `hash` (Python 3 standard library only, read-only, never prints a secret)
- `scripts/pre_ship_hook.py` - the Claude Code PreToolUse hook (blocks commits, pushes and deploys on any BLOCK; fails closed)
- `tests/` - fictional settings, a clean fictional site with its review log, `make_bad_site.py` (builds a broken copy, with fake keys assembled at run time so this repo holds no key-shaped strings), a passing DO NOT SHIP report and a deliberately bad report
- `examples/EXAMPLE-ship-report.md` - a full fictional SHIP report that passes the checker
- `TESTING.md` - the tests run and their results

## Compatibility
Claude Code (`.claude/skills/`), including as the project's `verify` skill so Claude runs it before each commit (Claude Code v2.1.286 or later), and as a PreToolUse hook (`onFailure: "block"` needs v2.1.295 or later). GitHub Copilot and other Agent Skills hosts read the same `SKILL.md`; for them, and for Grok Build (`~/.grok/skills/`), the git pre-commit hook and CI step in `references/claude-code-hook.md` enforce it whatever tool makes the commit. The checker needs Python 3 and nothing else, and works on any folder of files with no connectors. Pairs with [Day 7](../07-security-pr-review/) for a full security review of a pull request, [Day 1](../01-ai-findability-audit/) and [Day 2](../02-on-page-seo-pack/) for findability and SEO, and [Day 9](../09-enquiry-triage-drafts/) for handling the enquiries the form delivers.

More skills in the Library at [buildai.here](https://buildai.here/library) and on [GitHub](https://github.com/rhyshume1997-alt/build-ai).

## Evidence of demand (posts and pages read on 11 December 2026)
Demand and packaging evidence, not verified sales or results. Quotes are from the posts as retrieved; figures in them are the posters' own claims.
- Claude Code docs, Skills, "Run your checks before each commit": "When a session starts with a skill named `verify` or `simplify` in place, Claude Code's commit instructions tell Claude to run it right before each commit, except for changes to docs or tests." - https://code.claude.com/docs/en/skills
- Claude Code docs, Hooks: a PreToolUse hook that exits 2 blocks the tool call, and `onFailure: "block"` blocks the action when the hook itself fails - https://code.claude.com/docs/en/hooks
- X (4 October 2026): "if your project has a skill named verify, Claude runs it every time before it commits for you." - https://x.com/Voxyz_ai/status/2106715960531120386
- X (8 December 2026): "Make the next leak hard to push." with ".env in .gitignore", "a pre-commit hook like gitleaks", push protection, and "no "git add ." while an agent is driving" - https://x.com/DivyanshT91162/status/2130296252038558039
- X (5 December 2026): "agents happily commit .env files and paste keys into logs while debugging. Secret scanning plus a pre-commit hook catches what the agent never thinks to flag." - https://x.com/zeroleakagents/status/2129328853466415400
- X (5 December 2026): "the fix isn't being more careful, it's making the mistake uncommittable." - https://x.com/bexdotco/status/2129302663070384402
- X (10 December 2026): a Claude Code PreToolUse hook that stops edits to `.env` and the lockfile; "The script exits 2 on protected paths." - https://x.com/getatlanticai/status/2131033529190339030
- X (10 December 2026): an agent asked to fix a failing test changed the test's expected value instead; "If I hadn't read the diff, the tax bug would have shipped." - https://x.com/TheCodeMan__/status/2130932064920678789
- X (7 December 2026): keep real keys out of committed agent config and "point your pre-commit secret scan at the agent config paths too." - https://x.com/Madeactual/status/2129978267298116025
- Reddit r/vibecoding (17 June 2026), "PSA: a committed Claude Code settings.local.json leaked my API key": a non-developer approved a command with a key inline, Claude Code saved it in `.claude/settings.local.json`, the file was committed, and the poster reports the credit balance was drained; lessons include gitignoring that file and "a pre-commit hook like gitleaks or trufflehog" - https://www.reddit.com/r/vibecoding/comments/1u87s5y/psa_a_committed_claude_code_settingslocaljson/
- Reddit r/github (11 April 2026), "Canon event, pushed .env": a beginner pushed a `.env` with database and API secrets; a reply says "Pre-commit hooks are your friend" - https://www.reddit.com/r/github/comments/1siss6d/canon_event_pushed_env/
- Reddit r/Wordpress (10 April 2026), "how do you guys know if your clients' contact forms are actually working?": "had a client call me last month saying they haven't received any leads in weeks ... something broke after an update and nobody noticed." - https://www.reddit.com/r/Wordpress/comments/1shtqt6/how_do_you_guys_know_if_your_clients_contact/
- Reddit r/website (27 May 2026), "How do you know if your website is actually working - not just "up"?": silent breakages listed include "Missing images after a deploy" and "A JavaScript file that 404s and kills the contact form." - https://www.reddit.com/r/website/comments/1tp4qdk/how_do_you_know_if_your_website_is_actually/
- Article, Creuto (9 November 2026), "Claude Code settings.local.json: how passwords reached GitHub": sets out the approve, ignore, commit, publish chain and recommends a committed ignore entry and a pre-commit hook that fails on a staged `settings.local.json` - https://creuto.com/claude-code-settings-local-json-secrets

These show that leaked keys, broken forms and unreviewed agent changes are common worries, and that a pre-commit or pre-deploy verify step is a recognised pattern. They are not evidence that this skill prevents any particular leak or saves time; no such claim is made.
