---
name: 03-meta-google-ads-manager
description: Review Meta or Google Ads performance from real exports or API data, flag wasted spend, and draft pause, budget, negative-keyword, or ad-copy changes that wait for human approval. Use when the user asks for an ads audit, paid-social or search review, to pause losers, write RSAs, or manage Google Ads or Meta Ads. Do not use for organic social content, SEO audits, or landing-page rebuilds.
---

# Meta and Google Ads Manager

Run a structured review of Google Ads and/or Meta Ads from data the user actually provides. Draft recommended actions. Never publish, pause, change budgets, or spend money unless the user has explicitly approved that exact change.

## Rules

- Work only from exports, screenshots, dashboards, or API pulls you can see. If a number is missing, mark it unknown.
- Do not invent ROAS, CPA, conversion counts, or audience sizes.
- Do not treat platform-reported conversions as good leads unless CRM or sales outcomes are also provided. A "conversion" can be a junk form fill.
- Do not enable, pause, or edit live campaigns, ads, keywords, or budgets until the user approves the specific action. Default output is a change log the human can apply.
- Do not recommend raising spend to "fix" a page or offer you have not inspected.
- Do not submit forms on the landing page. Do not log into an ads account with the user's password.
- If tracking looks broken, say so and stop short of performance conclusions that depend on it.

## Inputs to collect first

1. Platform(s): Google Ads, Meta Ads, or both.
2. Date range and currency.
3. The business goal (leads, purchases, calls) and what a *good* lead looks like.
4. Exports or access: campaign/ad-group/ad performance, search terms (Google), placement or audience breakdown if available, and landing page URLs.
5. Optional but valuable: CRM or lead-quality notes, and whether conversion tracking was recently changed.
6. Any constraints: brand terms, regions, offers that must not be paused, maximum daily spend.

If the user has no export, tell them exactly which official export or MCP/API path to produce. Do not invent a review from memory of the brand.

## Workflow

### 1. Sense-check tracking and message match

- List conversion actions in the data and what they actually fire on, if known.
- Open the landing page URLs that spent money (do not submit forms). Compare the ad headline or creative text with the hero of the page. Flag mismatches.
- If tracking or the landing page is clearly broken, put that at the top of the report. Optimising bids on bad tracking wastes money.

### 2. Performance snapshot

From the provided rows, summarise for the date range:

- Spend, clicks, reported conversions, and cost per reported conversion (only if those columns exist)
- Top campaigns/ad groups by spend
- Obvious outliers: high spend and no conversions; sudden spikes; ads or keywords with strong spend and weak results *in this export*

Cite the file or tab you used for each figure. Use [references/weekly-review-template.md](references/weekly-review-template.md).

### 3. Waste pass (Google)

If a search term report is provided:

- Propose negative keyword candidates with the reason (irrelevant intent, job-seekers, DIY, wrong geography, research-only, etc.).
- Do not add broad negatives that could block valuable terms without saying so.
- Flag exact or phrase terms that are already converting, so they are not blocked by mistake.

### 4. Waste and creative pass (Meta)

If Meta breakdowns are provided:

- Flag ad sets or ads with high spend and no result, or clearly fatigued creatives if frequency and date data exist.
- Draft replacement hooks or primary text from the firm's real offer and proof only. No invented testimonials.
- Do not recommend narrowing or broadening audiences without data.

### 5. Draft change log

For every recommended action, fill [references/change-approval-log.md](references/change-approval-log.md):

- Object (campaign, ad, keyword, budget)
- Action (pause, add negative, new RSA draft, budget cap)
- Reason, with the row or metric cited
- Risk
- Status: **proposed — awaiting approval**

Write RSA or Meta copy drafts in full, ready to paste, but do not publish them.

### 6. What not to touch

List campaigns, brand terms, or offers you left alone and why (insufficient data, user constraint, or the result is already acceptable in the export).

## Output

1. **Scope** — platforms, date range, files used, missing data.
2. **Tracking and landing-page notes**
3. **Snapshot** — only figures from the export
4. **Waste and opportunity findings**
5. **Change log** — all proposed, none applied
6. **Copy drafts** (if requested)
7. **Questions** for the user (lead quality, seasonality, broken pixels)

## Example

User provides a Google Ads search term export for 14 days. One term, "free CAD jobs", spent noticeably with zero conversions. You propose a negative for job-seeking terms, cite the row, and leave status as awaiting approval. You do not pause the whole campaign, because other terms in the same ad group converted in the same file.

## Edge cases

- **Tiny spend / new campaigns:** say the sample is too small for firm conclusions; recommend watching, not wholesale pauses.
- **Only screenshots:** transcribe carefully, mark OCR uncertainty, and avoid precise arithmetic you cannot see.
- **User says "just pause the losers":** still produce the change log and wait for approval of the specific IDs.
- **User wants organic posts or an SEO audit:** use the content or SEO skills instead.

## Tool notes

- **Claude Code:** copy this folder to `.claude/skills/<folder-name>/` and keep the file named exactly `SKILL.md`. Invoke with `/` plus the frontmatter `name`, or just describe the task.
- **GitHub Copilot / Agent Skills hosts:** place the folder under `.github/skills/<folder-name>/` (or the path your host loads).
- **Grok Build:** drop the folder into `~/.grok/skills/`.

See `TESTING.md` for a worked run on a fictional sample, and `examples/` for labelled example output. Those files are not client results.
