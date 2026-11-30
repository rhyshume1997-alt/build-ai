> **EXAMPLE OUTPUT.** Skill run on 30 Nov 2026 (Europe/London) against the fictional fixture in `tests/` (Meadowlane Fabrication Ltd, Hartleigh). Not a real firm, audit, or client result.

# AI Findability Audit — Meadowlane Fabrication Ltd (fictional)
Scope: fixture homepage + contact page. robots.txt and sitemap.xml treated as missing (see `tests/NOTES.md`). Pages were not fetched live.

## Snapshot
The visible homepage does not say what the firm does or where it works. A `<script>` on the homepage contains the string "Aluminium and stainless fabrication in Hartleigh: staircases, balustrades and one-off frames." The footer names "Meadowlane Fabrication" in Hartlea; the contact page names "Meadowlane Fabrication Ltd" in Hartleigh with a different phone number.

## Access findings
| Check | Result | Evidence |
| --- | --- | --- |
| robots.txt | Missing (fixture 404) | `tests/NOTES.md`; no `robots.txt` in the fixture |
| sitemap.xml | Missing (fixture 404) | same |
| Indexable HTML offer | Fail | Offer text exists only inside `<script>` on `meadowlane-home.html`, not in visible HTML |
| robots / noindex meta | None present | homepage `<head>` |
| JSON-LD / schema | None | no `ld+json` or itemtype |

A crawler that does not execute JavaScript would not see the offer or town.

## Page sample
| Page | Title | H1 | Visible offer / place | Notes |
| --- | --- | --- | --- | --- |
| Homepage | Home | (none; visible heading is H2 "Quality you can trust") | No | Three CTAs: Shop, Blog, Contact |
| Contact | Home (duplicate) | none | Address present, but spelling and phone disagree with the footer | Form has no other copy |

## Identity and structured data
- No Organization / LocalBusiness schema.
- NAP mismatch: footer "1 High Street, Hartlea, HT1 1AA · 01600 000000" vs contact "1 High St, Hartleigh, HT1 1AA · 01600 000111". The fixture does not say which is correct — do not pick one.

## Customer questions
Grounded in the script-only offer + Hartleigh (fixture):
1. Who can fabricate aluminium staircases in Hartleigh? — **Not in visible HTML.**
2. Do they also make balustrades or one-off frames? — **Not in visible HTML.**
3. Are they based in Hartleigh or Hartlea? — **Weak / conflicting** (footer vs contact).
4. How do I enquire or send a drawing? — **Weak** (a bare email form, no instructions).
5. What phone number should I use? — **Conflicting.**
6. Do they work with stainless as well as aluminium? — **Not in visible HTML.**

No assistant prompt test was run.

## Fix list
| Priority | Effort | Change | Evidence |
| ---: | --- | --- | --- |
| 1 | Low | Put the offer, town and a single enquire CTA in ordinary HTML on the homepage (not only in JavaScript) | Offer is script-only |
| 2 | Low | Add a unique title and H1 that name the work and town, once the user confirms wording | Both titles are "Home"; no H1 |
| 3 | Low | Add robots.txt and a sitemap listing the real public URLs | Both missing in the fixture |
| 4 | Low | Confirm the legal name, town spelling and phone, then use the same NAP in footer, contact and (if used) schema | Footer ≠ contact |
| 5 | Medium | Write a short service page for staircases / balustrades / frames that answers how to enquire | Customer questions 1, 2, 6 unanswered on-page |

## Out of scope
Live crawl, Search Console, any AI product's actual answer, ranking claims. This is a fixture run, not a published audit.
