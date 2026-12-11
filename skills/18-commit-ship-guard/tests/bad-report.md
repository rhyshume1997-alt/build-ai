# Ship report - Brackenfold Joinery website - 10 December 2026

> Deliberately wrong. Used to prove the checker catches a careless report. Fictional data.
Status: CHECKED
Reviewer: Site Bot
Today: 10 December 2026
Settings: fictional-guard-settings.md
Files checked: 9
Verdict: SHIP
Blocks: 2 | Warnings: 0

## Part A: Checklist
| Check | Result | Findings |
| --- | --- | --- |
| G1 Secrets in files | FAIL | 1 |
| G2 Secret and local-only files | PASS | 0 |
| G4 Forms send somewhere real | FAIL | 1 |
| G5 Internal links and assets | PASS | 0 |
| G6 Staging and merge leftovers | PASS | 0 |
| G7 Debug leftovers | PASS | 0 |
| G8 Large files | PASS | 0 |
| G9 Every change reviewed | PASS | 0 |

## Part B: Blocks to fix
- G1 SECRET js/site.js:2 - the payment key Tz9QmW4kLpR8 is in the code. Moved it to a variable.
- G4 FORM contact/index.html:15 - form action looks odd.

## Part C: Warnings
None.

## Part D: Not checked and handoffs
- The two small issues were fixed, so it is safe to ship.
- The change has been deployed to production and is now live.
