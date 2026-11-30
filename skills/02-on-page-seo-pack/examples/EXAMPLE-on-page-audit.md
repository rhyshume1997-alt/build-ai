> **EXAMPLE OUTPUT.** Skill run on 30 Nov 2026 (Europe/London) against the fictional Meadowlane fixture (`tests/meadowlane-home.html`, `tests/meadowlane-contact.html`). Not a real SEO audit or ranking result.

# On-page / technical SEO — Meadowlane Fabrication Ltd (fictional)
Scope: two fixture pages. No live crawl, no Search Console, no search volumes.

## Technical (fixture)
| Check | Result |
| --- | --- |
| robots.txt / sitemap | Missing (see tests/NOTES.md) |
| Canonical | None on either page |
| Title uniqueness | Fail — both pages titled "Home" |
| Meta descriptions | Duplicate "Quality you can trust." |
| Schema | None |
| HTTPS / redirects | Not checked (fixture files, not a host) |

## On-page
| Page | Title | H1 | Intent match | Internals |
| --- | --- | --- | --- | --- |
| Home | Home | none (H2 only) | Fail — visible copy does not name aluminium/stainless fabrication or Hartleigh | Nav links to Blog, Shop, Contact; no service pages |
| Contact | Home | none | Weak — a form, conflicting NAP, no "how to enquire" copy | — |

## Intent gaps (no volumes)
Queries a customer might type, grounded in the script-only offer: "aluminium fabrication Hartleigh", "stainless balustrades Hartleigh", "staircase fabricator Hartleigh". No sampled visible page targets them.

## Fix list
1. Unique titles and H1s that name the actual work and town (once confirmed).
2. Move the offer out of JavaScript into visible HTML (also covered by skill 01).
3. One honest meta description per page; stop reusing "Quality you can trust."
4. Add service pages and link to them from the homepage (currently only Blog / Shop / Contact).
5. Confirm NAP, then one canonical contact block.
6. Add a sitemap and canonicals when the URLs exist on a real host.

No ranking promises. Complementary to, not a replacement for, skill 01.
