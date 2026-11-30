# Testing: Meta and Google Ads Manager

Run on 30 Nov 2026 (Europe/London) on a **fictional** Google Ads search-term export. No live account was opened and no changes were made.

## What was run
```
# summarised tests/google-search-terms-14d.csv with Python
rows=5 spend=458.40 conversions=6
zero-conversion terms: "free cad jobs" 188.40 / 42 clicks; "fabrication jobs hartleigh" 66.00 / 15 clicks
converting terms remain in the same "Staircases" ad group
```
Then the skill's waste pass and change-log steps were applied by hand.

Output: `examples/EXAMPLE-ads-review.md`.

## Result
**Pass.** The two job-seeking terms were flagged as proposed negatives. The campaign/ad group was not recommended for pause because sibling terms converted. Status stayed "awaiting approval". No invented ROAS.

## Re-run
`python3` to total the CSV, then follow `SKILL.md`. Do not import this file into a real Ads account as if it were yours.
