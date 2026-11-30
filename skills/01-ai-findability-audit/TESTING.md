# Testing: AI Findability Audit

Run on 30 Nov 2026 (Europe/London) against the **fictional** fixture in `tests/`. No live site was fetched.

## What was run
A mechanical pass over `tests/meadowlane-home.html` and `tests/meadowlane-contact.html` (Python stdlib), then the skill workflow (steps 2–5, 7) by hand. Optional assistant prompt test was skipped.

Mechanical results (actual):
```
home title: Home
contact title: Home
home h1 count: 0
contact h1 count: 0
home meta: ['Quality you can trust.']
contact meta: ['Quality you can trust.']
json-ld present: False
offer in visible? (aluminium outside script): False
offer in script: True
home footer: Meadowlane Fabrication, 1 High Street, Hartlea, HT1 1AA · 01600 000000
contact NAP: Meadowlane Fabrication Ltd, 1 High St, Hartleigh, HT1 1AA · 01600 000111
robots.txt exists: False
sitemap.xml exists: False
canonical present: False
```

Full write-up: `examples/EXAMPLE-audit.md` (labelled as an example).

## Result
**Pass.** The audit reported: missing robots/sitemap, offer hidden in JavaScript, no schema, duplicate "Home" titles, no H1, and a NAP conflict — and it refused to choose a "correct" address or invent rankings / AI-citation claims.

## Re-run
Inspect the two HTML files and `tests/NOTES.md`, then follow `SKILL.md`. Compare with the example; do not treat it as a live audit of a real firm.
