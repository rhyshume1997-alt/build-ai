> **EXAMPLE OUTPUT.** Skill run on 30 Nov 2026 (Europe/London) against `tests/google-search-terms-14d.csv`, a **fictional** 14-day Google Ads search-term export. Not a real account, spend, or result.

# Ads review — Meadowlane Fabrication (fictional) — 14 days
Source: `tests/google-search-terms-14d.csv`. No Meta export in this test. Currency as in the file (not labelled; treat figures as file units only).

## Snapshot
5 search terms, cost 458.40, 6 conversions. Tracking was not independently verified (no tag or conversion-action export).

## Waste pass (Google)
Zero-conversion terms cost 254.40 of 458.40 in this file:
- "free cad jobs" — 188.40, 42 clicks, 0 conversions. Looks like job-seeking, not a quote request.
- "fabrication jobs hartleigh" — 66.00, 15 clicks, 0 conversions. Same pattern.

Other terms in the same ad group ("Staircases") did convert in this file, so the draft does **not** pause the campaign or the ad group.

## Draft change log (awaiting approval — not applied)
| Status | Platform | Level | ID / term | Action | Why (from the file) |
| --- | --- | --- | --- | --- | --- |
| Awaiting approval | Google | Negative keyword (campaign "Search - fabrication") | `jobs` or exact/phrase negatives for "free cad jobs", "fabrication jobs hartleigh" | Add as negatives | 254.40 spent, 0 conversions; other terms in the ad group still converted |
| Do not touch | Google | Campaign / ad group "Staircases" | Search - fabrication / Staircases | Leave live | "aluminium staircase quote hartleigh" converted 3 times (94.50) |

No ROAS or "you will save X" claim. No pauses applied.

## What was not checked
Meta, Search Console, conversion-tag health, impression share, live account UI.
