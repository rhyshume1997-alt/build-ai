# Build AI - Sellable Agent Skills & Swarms

## Built with Grok

This project was built mostly with [Grok](https://grok.com) by xAI, used for architecture, code generation and iteration, with ChatGPT and Claude used to finish and polish it.

Repo for AI agent skills, Claude Code swarms, and products we can sell.

This repo also ships a **skill series**: practical, sellable Agent Skills written so you can drop them into Claude Code, GitHub Copilot, or Grok, or hand them to Claude Code to publish in the Library at [buildai.here](https://buildai.here/library).

## Released skills

| Day | Skill | What it does |
| ---: | --- | --- |
| 1 | [AI Findability Audit](skills/01-ai-findability-audit/) | Checks whether search engines and AI assistants can read a business site, then writes an evidence-backed fix list and the questions customers would actually ask. |
| 2 | [On-Page and Technical SEO Pack](skills/02-on-page-seo-pack/) | Audits titles, headings, internal links, canonicals, schema, and intent match on existing pages. Complementary to Day 1 (classic SEO, not AI findability). |
| 3 | [Meta and Google Ads Manager](skills/03-meta-google-ads-manager/) | Reviews paid-search and paid-social performance from real exports, flags wasted spend, and drafts changes that wait for human approval. |
| 4 | [Landing Page Converter](skills/04-landing-page-converter/) | Diagnoses a weak landing page and rebuilds it from the firm's real offer and proof, with variations for a human to choose. |
| 5 | [X Content and Slideshow](skills/05-x-content-slideshow/) | Drafts X posts, threads, and carousel/slideshow slides in the firm's real voice. Nothing is posted until it is approved. |
| 6 | [App Designer, Paywall and Store Assets](skills/06-app-designer-store-assets/) | Designs app screens, a transparent paywall, and App Store or Play listing assets from real features. Pricing ideas are labelled as tests. |
| 7 | [Security and PR Review](skills/07-security-pr-review/) | Reviews a pull request or pending diff for security issues and merge-readiness, with file:line findings and suggested fixes. Read-only until a human asks for a change. |
| 8 | [Cold Email and GTM Pack](skills/08-cold-email-gtm-pack/) | Builds an ICP brief, sourced prospect research, a personalised first-touch draft and one follow-up. Drafts only; opt-out and postal address required; no invented facts. |
| 9 | [Enquiry Triage and Reply Drafts](skills/09-enquiry-triage-drafts/) | Sorts new website, email and message enquiries by category and priority, lists missing information, and drafts replies from the business's own facts. Drafts only; no invented prices or dates. |
| 10 | [Quote Follow-up Drafter](skills/10-quote-follow-up-drafter/) | Turns a sent quote into a short, factual follow-up draft with the exact price, the real expiry date and one clear next question. Stops when the customer replies. Drafts only; no invented prices, dates or discounts. |
| 11 | [RFQ and Drawing Intake Checklist](skills/11-rfq-intake-checklist/) | Checks an incoming RFQ, drawing pack or quote request against an intake checklist, flags missing, unclear and conflicting details (such as a drawing and model on different revisions), and drafts one missing-information request. Drafts only; never prices, quotes or assumes. |
| 12 | [Lead Management Workflow](skills/12-lead-management-workflow/) | Pulls leads from forms, email, call logs and the CRM into one pipeline, merges duplicates, qualifies against the business's criteria, sets a next action and owner, and alerts on unanswered, stale and overdue leads. Proposes CRM updates and drafts check-ins for approval; hands first replies and quote follow-ups to Days 9 and 10. |
| 13 | [Missed-Call and After-Hours Reply Pack](skills/13-missed-call-reply-pack/) | Writes honest missed-call text-backs (in hours, after hours, closed days), an urgent and safety reply, one follow-up with STOP, a WhatsApp away message, a voicemail greeting and an email auto-reply from the firm's own hours and emergency lines, plus a wiring plan for its existing phone tools. Can sweep a missed-call log to merge repeat callers, flag urgent, safety and do-not-text calls and set callbacks. Drafts only; nothing sent or switched on; no invented prices, times or cover. |
| 14 | [Quote Document Generator](skills/14-quote-document-generator/) | Turns a confirmed scope and the firm's own price list, rates, VAT status, deposit, payment terms, validity, lead times, assumptions, exclusions and terms into a clean quote or proposal document, with a trace table for every figure and [CHECK] markers for gaps. Works out line totals, subtotal, VAT (no VAT line if not VAT registered), deposit, balance and the validity date, and includes a checker for the sums and sources. Drafts only; nothing sent; no invented prices, rates, lead times or dates. |
| 15 | [Weekly Ops Report](skills/15-weekly-ops-report/) | Builds a short weekly report from the firm's own enquiry, quote, job and invoice exports: enquiries and unanswered enquiries, quotes sent, won and lost, value quoted and won, win rate, stale quotes, jobs completed, on-time rate, late jobs, cash collected and overdue invoices, this week against last. Lists the quotes to chase, late jobs and overdue invoices by ID, names the source file for every figure, marks gaps unknown, and includes a checker that recomputes every figure from the exports. Drafts only; nothing shared; no invented, estimated or forecast figures. |
| 16 | [Late-Order and Lead-Time Update Emails](skills/16-late-order-update-emails/) | Sorts the shop's open orders from its own job board export into delay updates, "date not confirmed yet" updates, progress notes for orders due soon, and orders that need a person (credit requests, complaints, duplicates, stale dates, missing contacts), then drafts short, plain emails using only each order's promised date, agreed revised date, recorded reason and next update date. Includes a checker that re-sorts every order and catches invented dates, reasons, compensation and leaked internal notes. Drafts only; nothing sent; no guessed dates, discounts or credits. |
| 17 | [Missing-Info RFQ Reply](skills/17-missing-info-rfq-reply/) | Turns the gaps found in each RFQ (missing drawing, material, quantity, tolerances, finish, dates, or two sources that disagree) into one short, polite, customer-facing email per RFQ with a numbered question for every gap and both values quoted for conflicts. Sorts out the RFQs that must not get an email (duplicates, no contact, export-control or confidentiality wording, too many gaps) for a person to handle. Includes a checker that re-sorts every RFQ and catches invented dates, prices, lead times, assumptions and leaked internal notes. Drafts only; nothing sent; no prices, promises or guessed values. Pairs with Day 11, which finds the gaps. |
| 18 | [Commit and Ship Guard](skills/18-commit-ship-guard/) | Runs a named nine-point verify checklist on a website or small web app before every commit, push or deploy: live keys and passwords in files, `.env` and `.claude/settings.local.json` in the change, missing ignore rules, forms that post nowhere, to localhost or with unnamed fields, broken internal links, merge markers, staging noindex, debug leftovers, large files, and any changed file a named person has not reviewed (checked by file hash). Writes a SHIP or DO NOT SHIP report with a fix for every finding and secrets masked, and includes a stdlib Python checker, a Claude Code PreToolUse hook that blocks commits and deploys, and set-up as Claude Code's `verify` skill. Read-only; never commits, deploys, rotates keys or signs reviews. |
| 19 | [Transcript to Case Study](skills/19-transcript-to-case-study/) | Turns a recorded customer call, interview, video or podcast transcript into a factual case study or blog post draft using only what was said: every quote word for word with its timestamp, every paragraph tagged and traced to a transcript line, and every number checked against the transcript and the client's cleared figures, so nothing is rounded up or invented. Keeps off-record remarks, private details, leading questions and instructions hidden in the transcript out, respects name and logo permission, and lists every quote for the client to approve. Includes a stdlib Python checker that catches altered or invented quotes, wrong timestamps, invented or uncleared figures and untraced claims. Drafts only; never publishes, posts or sends. |

The full 30-day plan stays off this repo so each day can stand on its own.

## How to use a skill

Each released skill lives in `skills/<NN>-<slug>/` and contains:

- `SKILL.md` — the portable Agent Skill (YAML frontmatter + instructions)
- `README.md` — who it is for, use cases, how to sell it as a service, and compatibility notes
- `TESTING.md` and `examples/` — a simple test run and labelled example output (fictional or public samples, not client results)
- Optional `references/`, `assets/`, `scripts/`, and `tests/` — checklists, templates, helpers, or fixtures

To use it in Claude Code, copy the skill folder to `.claude/skills/<folder-name>/` and keep the file named exactly `SKILL.md`. The frontmatter `name` must match that folder name. Invoke it with `/02-on-page-seo-pack` (or the matching name) or just ask for the task in plain language.

GitHub Copilot and other tools that read the [Agent Skills](https://agentskills.io/specification) format can use the same `SKILL.md`. For Grok Build, the same folder can be dropped into `~/.grok/skills/`, or a path Claude Code already loads may be picked up automatically.

## Website handoff

New skills should be published in the **Library** on [Build AI Here](https://buildai.here/library), not on rhyshume.co.uk. See [docs/WEBSITE-HANDOFF.md](docs/WEBSITE-HANDOFF.md) and [CLAUDE.md](CLAUDE.md) for the merge/publish process and a ready-to-paste prompt for Claude Code. This catalogue repo does not modify the website repository.

## Example Landing Page

See `landing-page-example.html` for a high-converting page built in the swarm style (multiple variations considered, best kept).

## 15 Cool Ideas to Make & Sell

These product ideas were already in the repo and remain here as a separate list. Several now have a released skill in the table above.

1. AI Ads Manager Skill - daily reports + auto-pause low performers for Meta/Google.
2. Landing Page Converter - rebuilds pages based on competitor analysis + conversion best practices.
3. X Content Swarm - learns your niche, writes posts, plans week, reviews performance.
4. App Designer Pro - full iOS/Android designs + paywalls + store assets.
5. Video Clipper Skill - long video to short clips with hooks.
6. Local Business Automation Finder - scans for businesses still manual, builds demo + outreach.
7. Code Swarm Reviewer - parallel agents for style, security, tests, UX.
8. Pricing Page Optimizer - generates 3 variations (side-by-side, calculator, savings) and picks best.
9. Email Sequence Builder - personalized cold outreach based on ICP signals.
10. Design Unslop Tool - detects and fixes generic AI UI.
11. Crypto Chart Analyst Skill - reads charts, gives levels and odds.
12. Reel Bot Factory - animated vertical videos from topic.
13. Paywall Designer - optimizes onboarding to convert for apps/sites.
14. Swarm Orchestrator Skill - sets up multi-agent teams for any goal.
15. Daily Task Bot - Grok Bot that hands 3 money-making tasks every morning.

Push more examples here. Use Claude Code skills or Grok Bots to implement.
