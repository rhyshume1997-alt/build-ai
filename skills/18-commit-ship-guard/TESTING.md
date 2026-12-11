# Testing - Day 18: Commit and Ship Guard

All data is fictional (Brackenfold Joinery, Morven Ashby and every value are made up; domains end in `.example`). The checks were run on 11 December 2026 with Python 3.13.5 and nothing else installed, plus git for the commit tests. Results below are the real output.

## Test data

- `tests/fictional-guard-settings.md` - site, reviewer Morven Ashby, allowed reviewers, form endpoint `https://forms.brackenfold.example/f/`, required fields `name, email, message`, `thank-you.html` allowed to be noindex, 2 MB limit
- `tests/site-pass/` - a clean four-page site (home, about, contact form, thank-you), CSS, JS, logo, `.gitignore`, `.env.example`, and `.ship/reviews.csv` with a review row and SHA-256 for every file. `tests/.gitattributes` keeps these files byte-for-byte so the hashes match on Windows too.
- `tests/make_bad_site.py` - copies `site-pass` to `tests/site-bad/` and adds the mistakes. The fake keys are joined from pieces at run time, so the repository holds no key-shaped strings. `site-bad/` is generated and is not committed; run the script first.

What `make_bad_site.py` breaks, and the check that must catch it:

| Mistake | Check |
| --- | --- |
| A fake Stripe live key in `js/site.js`; a `${SMTP_PASS}` placeholder next to it that must not be flagged | G1 |
| A `.env` with an SMTP password | G1, G2 |
| `.claude/settings.local.json` with a fake Anthropic key inside a Bash allow rule | G1, G2 |
| The `.claude/settings.local.json` line removed from `.gitignore` | G3 |
| Contact form action `http://localhost:3000/api/contact`, method GET, email as `type=text`, message box with no `name` | G4, G6 |
| `img/team.jpg` and `/gallery/` linked but not in the site | G5 |
| A robots `noindex, nofollow` left on About | G6 |
| Unresolved merge markers around the home page heading | G6 |
| `console.log` in an inline script | G7 |
| A 3 MB brochure | G8 |
| Seven files changed or added after review; `thank-you.html` signed by "Site Bot", who is not an allowed reviewer | G9 |

## Commands and results

Run from `tests/` after `python3 make_bad_site.py`.

```text
python3 ../scripts/ship_guard.py scan site-pass --settings fictional-guard-settings.md
WARN G7 DEBUG js/site.js:2 TODO or FIXME note, or placeholder Latin text, left in
CHECKED: 9 files | BLOCK: 0 | WARN: 1
VERDICT: SHIP                                         (exit 0)

python3 ../scripts/ship_guard.py scan site-bad --settings fictional-guard-settings.md
CHECKED: 12 files | BLOCK: 25 | WARN: 3
VERDICT: DO NOT SHIP                                  (exit 1)

python3 ../scripts/ship_guard.py report ../examples/EXAMPLE-ship-report.md site-pass --settings fictional-guard-settings.md --today 2026-12-11
RESULT: PASS (0 findings)                             (exit 0)

python3 ../scripts/ship_guard.py report passing-report.md site-bad --settings fictional-guard-settings.md --today 2026-12-11
RESULT: PASS (0 findings)                             (exit 0)

python3 ../scripts/ship_guard.py report bad-report.md site-bad --settings fictional-guard-settings.md --today 2026-12-11
RESULT: FAIL (46 findings)                            (exit 1)

python3 ../scripts/ship_guard.py report passing-report.md site-bad --settings fictional-guard-settings.md --today 2026-12-12
FAIL: HEADER: Today is '11 December 2026', expected '12 December 2026'
RESULT: FAIL (1 findings)                             (exit 1)

python3 ../scripts/ship_guard.py scan site-missing --settings fictional-guard-settings.md
INPUT ERROR: site folder site-missing not found       (exit 2)
```

The full `site-bad` scan lists all 28 findings, one per line, for example:

```text
BLOCK G1 SECRET js/site.js:2 Stripe live key: sk_l... (32 chars, value not shown); remove it, rotate it at the provider, load it from an environment variable
BLOCK G1 SECRET .claude/settings.local.json:4 Anthropic API key: sk-a... (42 chars, value not shown); ...
BLOCK G1 SECRET .env:2 Password or secret assigned in code: Hx7q... (14 chars, value not shown); ...
BLOCK G4 FORM contact/index.html:23 textarea field id=message has no name, so its answer is never sent
BLOCK G6 LEFTOVER index.html:16 merge conflict markers left in the file (3 marker lines)
BLOCK G9 REVIEW thank-you.html reviewed by 'Site Bot', who is not on the Reviewers allowed list
```

Secret values were never printed: only the first four characters and the length. The `${SMTP_PASS}` placeholder was not flagged. The Anthropic key matched two patterns but was reported once.

## The hook and git

The PreToolUse hook was fed Claude Code-style JSON on stdin:

| Command in the hook input | Site | Result |
| --- | --- | --- |
| `ls -la` | site-pass and site-bad | exit 0 (not a ship command, passed through) |
| `vercel --prod` | site-pass | exit 0 |
| `vercel --prod` | site-bad | exit 2, BLOCK lines on stderr |
| `git push origin main` | no settings file | exit 2, "no settings file at ..." |
| not JSON | - | exit 2, "could not read the hook input; blocking to be safe" |

In a throwaway git repository made from `site-pass`, with the guard as `.git/hooks/pre-commit` (`--staged`):

1. Committing the reviewed `index.html` and `about.html`: `CHECKED: 2 files | BLOCK: 0`, commit made (exit 0).
2. Changing the contact form to `method="get"` and committing it: blocked with `G4 FORM contact/index.html:15 form method is not POST` and `G9 REVIEW contact/index.html file changed after it was reviewed` (exit 1, no commit).
3. Committing the guard's own scripts with no review rows: blocked with two G9 findings. An edited or newly added guard needs a review like any other change.
4. The hook, given `git add contact/index.html && git commit -m "form tweak"` and `git commit -am x`, scanned every file (the hook runs before that `git add`) and blocked (exit 2). A plain `git commit -m x` with nothing staged passed.

`git log` afterwards showed only the first commit.

## What the bad report proves

`tests/bad-report.md` is deliberately wrong. The checker caught each of these: wrong Status, reviewer and date, no `Change:` line, wrong file count, `Verdict: SHIP` with 25 blocks, wrong counts, a missing G3 row and wrong rows in Part A, blocks and warnings missing from Parts B and C (including three G4 findings on one line covered by one bullet), no `Fix:`, no "rotate" for a leaked key, 12 characters of the fake Stripe key repeated in the report, "safe to ship" with blocks, "deployed to production and is now live", and no closing "Nothing committed, pushed or deployed." line.

## What was not tested

- A real client site, real keys or a real deploy. Nothing was committed to a real repository, pushed or deployed; the git tests used a throwaway local repository.
- Inside a live Claude Code session. The hook was tested by feeding it the JSON a PreToolUse hook receives; the `verify` skill behaviour is as documented by Claude Code, not observed here.
- Whether forms actually deliver email, how pages look on a phone, external links, and git history. The guard reads files only.
- Every key format. G1 covers a short list of common patterns; a dedicated scanner such as gitleaks or TruffleHog covers far more and can run beside it.
