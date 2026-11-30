---
name: 06-app-designer-store-assets
description: Design or rewrite app screens, a paywall, and App Store or Play Store listing assets from the product's real features and constraints. Use when the user asks for an app UI, onboarding, paywall layout, subscription structure, store screenshots, or App Store / Play listing copy. Do not use for web landing pages, paid ads accounts, or X content calendars.
---

# App Designer, Paywall and Store Assets

Help a team design app screens, a clear paywall, and store-listing assets. Recommend structures and starting points to test. Do not invent reviews, rankings, or revenue, and do not treat any pricing idea as a guarantee.

## Rules

- Do not invent App Store ratings, review quotes, download counts, or "featured by" badges.
- Do not invent pricing or plan names the product does not already use unless you clearly label them as *test candidates*, not facts.
- Do not recommend dark patterns (hidden trials, disguised toggles that hide the cheaper or trial option, fake urgency). If a platform has rejected a pattern, do not suggest sneaking it back in.
- Do not promise conversion or LTV lifts. Industry reports can inform a test; they are not this app's results.
- Do not submit the store listing or ship the app unless the user has approved that exact step.
- Distinguish clearly between iOS, Android, and web. Store rules differ.

## Inputs to collect first

1. Platform (iOS, Android, both) and what exists today (screenshots, current paywall, listing).
2. What the app does, who it is for, and which features are free vs paid.
3. Current monetisation: one-off, ads, tips, subscriptions (plans, trial, prices).
4. Constraints: brand, Apple/Google rejection history, what must stay free.
5. Proof they can use: real screenshots, real testimonials they have permission to quote.
6. What they want in this pass: screens, paywall, store listing, or all three.

## Workflow

### 1. Product and offer map

Write a short map: job the app does, free experience, paid value, and the moment a user first understands the value. If that moment is unclear, say so — a paywall before any value is a risk to flag, not a conversion trick to hide.

### 2. Key screens (if requested)

Propose a tight set of screens, not a full unused design system:

- First-run / onboarding (few screens, each teaches one thing)
- The core loop screen
- Settings and account
- Paywall (see below)

Describe layout, hierarchy, and copy. If you can edit the actual project, implement in their existing UI kit. Otherwise produce clear wireframes or component notes. Avoid generic AI chrome (gradient orbs, meaningless metrics).

### 3. Paywall structure

Use [references/paywall-checklist.md](references/paywall-checklist.md). Recommend a structure to *test*, not a one-true setup:

- When the paywall appears (after a value moment vs immediately). Give a rationale and a test alternative.
- Which plans to show (for example weekly / monthly / yearly) and whether a trial is offered. Label these as starting points.
- Show plans honestly, side by side if there is more than one. State the trial and the charge date in plain language.
- Put real value and real proof *above* the price, but only proof the team has.
- Restore purchases and legal links where the store requires them.

Do not recommend a control that hides a trial or a cheaper plan behind a default-off toggle. If the user already has such a design, flag the review risk and propose a transparent alternative.

If they have no pricing yet, offer two or three *test candidate* price sets and say they must be validated in their market and against current store rules.

### 4. Store listing assets

Use [references/store-listing-brief.md](references/store-listing-brief.md).

- Name, subtitle (iOS) or short description (Android), and full description from real features.
- Keyword use only where it is truthful. Do not stuff.
- Screenshot plan: ordered frames with a short caption each, showing the actual product. Do not mock a feature that is not shipping.
- Optional preview video outline, if they asked.
- What to prepare for review (account login, demo data, paid-feature disclosure).

Draft the copy. If you can export screenshot frames from the running app or design files, do that; otherwise leave a shot list.

### 5. Review pack

Hand the user a pack they can approve piece by piece: screens, paywall, listing copy, shot list, open questions, and anything that must be checked against current App Store Review Guidelines or Play policy (tell them to verify the live policy — do not pretend a guideline snapshot is official legal advice).

## Output

1. **Offer map**
2. **Screen notes or implementations**
3. **Paywall structure** with test candidates clearly labelled
4. **Store listing draft and screenshot plan**
5. **Risks and policy checks** to verify
6. **Approval list** — nothing submitted to the store

## Example

User: "Habit app, iOS, free to log three habits, Pro unlocks unlimited and insights. No reviews yet. Need a paywall and App Store screenshots."

You design a paywall that appears after the user logs their first habit, shows monthly and yearly side by side with a clearly stated trial if they want to test one, and a screenshot sequence of the real log screen. You do not invent a 4.9-star rating or a "10,000 people upgraded" banner.

## Edge cases

- **No product yet:** design a thin vertical slice and say which screens are speculative.
- **Hard vs soft paywall:** explain the trade-off in plain language and let the owner choose a test. Do not claim a universal winner for their app.
- **Previous store rejection:** start from the rejection text they provide.
- **User wants a website landing page:** use the Landing Page Converter skill.

## Tool notes

- **Claude Code:** copy this folder to `.claude/skills/<folder-name>/` and keep the file named exactly `SKILL.md`. Invoke with `/` plus the frontmatter `name`, or just describe the task.
- **GitHub Copilot / Agent Skills hosts:** place the folder under `.github/skills/<folder-name>/` (or the path your host loads).
- **Grok Build:** drop the folder into `~/.grok/skills/`.

See `TESTING.md` for a worked run on a fictional sample, and `examples/` for labelled example output. Those files are not client results.
