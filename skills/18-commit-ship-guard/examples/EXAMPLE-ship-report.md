# Ship report - Brackenfold Joinery website - 11 December 2026

> Fictional example. Brackenfold Joinery, its people and every value are made up. The site is tests/site-pass/ and the settings are tests/fictional-guard-settings.md.
Status: CHECK ONLY - nothing committed, pushed or deployed.
Reviewer: Morven Ashby
Today: 11 December 2026
Settings: fictional-guard-settings.md
Change: first launch of the four-page site with the contact form on the agreed form handler
Files checked: 9 (all files; no changed list given)
Verdict: SHIP
Blocks: 0 | Warnings: 1

## Part A: Checklist
| Check | Result | Findings |
| --- | --- | --- |
| G1 Secrets in files | PASS | 0 |
| G2 Secret and local-only files | PASS | 0 |
| G3 Ignore rules | PASS | 0 |
| G4 Forms send somewhere real | PASS | 0 |
| G5 Internal links and assets | PASS | 0 |
| G6 Staging and merge leftovers | PASS | 0 |
| G7 Debug leftovers | WARN | 1 |
| G8 Large files | PASS | 0 |
| G9 Every change reviewed | PASS | 0 |

## Part B: Blocks to fix
None. The guard found nothing that blocks this change.

## Part C: Warnings
- G7 DEBUG js/site.js:2 - a TODO comment about adding the gallery link once the photos are approved. It does not show on the page. Keep it if Morven is happy; it reminds the developer.

## Part D: Not checked and handoffs
- Not checked: whether the form handler delivers to the inbox. After the deploy, send one marked test enquiry from the live contact page and confirm it reaches hello@brackenfold.example.
- Not checked: how the pages look on a phone, spelling, and any claims on the pages. Morven read them in the browser before signing the review log.
- thank-you.html is noindex on purpose (listed under Noindex allowed).
- .env.example is a template with empty values; the real .env stays on the developer's machine.
- Handoffs: Morven decides when to deploy. The guard runs again on the next change.

Nothing committed, pushed or deployed. Morven Ashby decides when this change ships.
