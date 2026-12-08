# Day 15: Weekly Ops Report

A portable Agent Skill that builds a short weekly operations report from a small firm's own enquiry, quote, job and (optionally) invoice exports. It works out the same fixed set of measures every week, for this week and last week: enquiries received and unanswered, quotes sent, won and lost, value quoted and won, win rate, open and stale quotes, jobs completed, on-time rate, late jobs, cash collected and overdue invoices. It lists the quotes to chase, the late jobs, the unanswered enquiries and the overdue invoices by record ID, names the source file behind every figure, and writes `unknown` wherever the data cannot answer, with the reason in a gaps list. It never sends the report, never estimates or forecasts, and never fills a gap from other rows. It is the Monday numbers sheet, built from records the firm already keeps, with nothing hidden behind a total.

## Use cases
- An owner who spends part of every Monday copying numbers out of the quotes spreadsheet, the job board and the inbox into a sheet, and wants the same report in minutes with the sources shown.
- A small machine shop or fabrication firm that wants to see which quotes have gone stale and which jobs are past their promised date, by job number, every week.
- A trades firm whose overdue total looks fine because one big payment arrived, and who needs the overdue invoices listed one by one instead.
- A firm whose records have gaps (a quote with no value, no accounts export yet) and wants the report to say so plainly rather than show a number that looks right.
- A web designer or automation freelancer who already set up enquiry triage, quote follow-up or lead management for a client and wants a weekly check that ties them together (Days 9, 10 and 12).

## Who buys it
- Owner-run trades, fabrication, machining, joinery, installation and service firms with 2 to 30 staff whose records live in spreadsheets, a job board, a CRM or an accounts package.
- Office managers who put the weekly numbers together by hand for the owner.
- Web designers and automation freelancers who want a repeatable, low-risk add-on after an enquiry or quoting build.
- Sell it as a set-up service: agree the measures with the owner, find where each export comes from, map the columns once, fill in the settings sheet, then run two or three past weeks side by side with the owner's own sheet so they can see the figures match. An optional weekly or monthly run keeps it going. Price it yourself; no time-saved or revenue figures are claimed here.

## How to sell it
1. Ask the owner what they look at on a Monday, and where each number comes from today (which spreadsheet, which inbox, which app).
2. Get one export from each source and fill in `references/report-settings-template.md` with them. The questions that matter most: when do you count a quote as sent and as won, what is a promised date, and how many days before a quote needs chasing?
3. Run the skill on last week and put the report beside their own sheet. Show the source column: every figure points to their own file.
4. Show what happens with a gap (a quote with no value, no invoices export): the report says `unknown` and names the record, instead of a number that looks fine. Then show the checker failing on a deliberately wrong copy.
5. Keep the decisions with the business. That is the selling point: the report states what the records say, the owner decides what to do about it, and nobody else sees it until the owner has checked it.

## What's in the folder
- `SKILL.md` - the skill: inputs, steps, measures, lists, output format and the draft-only rules
- `references/report-settings-template.md` - the settings sheet and the columns each export needs
- `references/report-rules.md` - the week, every measure's definition, how unknowns are handled, the lists, what the report may say, sources and gaps
- `scripts/check_weekly_report.py` - recomputes every measure from the exports and checks the report against them (figures, lists, days, sources, unknowns, gaps, DRAFT label, no forecasts or invented figures)
- `tests/` - fictional settings (with and without an invoices export), fictional CSV exports, a passing full-data report and a deliberately bad report
- `examples/EXAMPLE-weekly-ops-report.md` - a full fictional report with sources and gaps, which passes the checker
- `TESTING.md` - the tests run and their results

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from CSV exports with no connectors. The checker needs Python 3 and nothing else. If a spreadsheet, CRM, job board or accounts tool is connected, keep it read-only; the reviewer shares the report. Pairs with [Day 9](../09-enquiry-triage-drafts/) for unanswered enquiries, [Day 10](../10-quote-follow-up-drafter/) for quotes to chase, [Day 12](../12-lead-management-workflow/) for owners and next actions, and [Day 14](../14-quote-document-generator/) for the quotes themselves.

More skills in the Library at [buildai.here](https://buildai.here/library) and on [GitHub](https://github.com/rhyshume1997-alt/build-ai).

## Evidence of demand (posts read on 8 December 2026)
Demand and packaging evidence, not verified sales or results:
- Reddit r/smallbusinessowner (29 October 2026): a commercial cleaning firm owner spends about 2 hours at the start of each week building a numbers sheet from Xero, Stripe and a scheduling app, and an overdue invoice sat unnoticed for 6 weeks because another payment made the overdue total look normal. Replies suggest listing every unpaid invoice instead of a total - https://www.reddit.com/r/smallbusinessowner/comments/1xij7dq/whats_on_your_small_business_kpi_dashboard/
- Reddit r/smallbusiness (about October 2026): "who ends up putting together the weekly numbers?" Replies: usually one person by default, the same five numbers every Monday, and the note should lead to a decision - https://www.reddit.com/r/smallbusiness/comments/1x6jy2a/who_ends_up_putting_together_the_weekly_numbers/
- X (6 November 2026): "The best AI project for a small business is rarely the one you'd put in a press release. Invoice matching. Lead dedupe. The weekly report email." - https://x.com/0xscraper/status/2118780455579246612
- X (1 November 2026): "Spend 30 minutes testing one weekly report in Codex or Claude Code. Use a sample export. Compare with a checked report." - https://x.com/erictanhk/status/2116866940300091468
- X (18 November 2026): "automate one weekly report. Ours answer with sources; you stay in control." (the author's own service) - https://x.com/Jaun_AIOS/status/2123038526942191661
- X (28 November 2026): a startup idea for "a weekly report that tells a plumber what the ads actually earned" - https://x.com/beausterling_/status/2126696946320691640

This skill takes the line those posts point to: a short, fixed weekly report built from the firm's own exports, every figure traceable to a file, gaps marked `unknown` instead of smoothed over, and sharing left to a person.

Not a dashboard or BI build, management accounts, a forecasting tool or a staff performance report.
