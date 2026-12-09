# Day 16: Late-Order and Lead-Time Update Emails

A portable Agent Skill that drafts honest order updates for a small machine shop, fabricator, joiner or manufacturer from its own job board or order export. It works out which customers are owed an update today: a delay update where a new date has been agreed, a delay update that says plainly the new date is not confirmed yet, or a short progress note for orders due in the next few days. Each draft uses only that order's promised date, revised date, recorded reason and next update date. Orders that need a judgement (an unhappy customer asking for a credit, a quality problem, a duplicate row, a revised date that has already passed, no contact email) get no draft; they go on a list for a person. It never sends anything, never invents a date or a reason, never offers a discount or credit, and never copies internal notes into an email. It is the "tell them before they chase you" email, built from records the shop already keeps.

## Use cases
- A machine shop owner who knows three jobs have slipped but has not had time to tell anyone, and wants the emails written from the job board in minutes, ready to read and send.
- A fabrication firm whose office fields "where's my order?" calls every morning and wants a short progress note to go out before the customer has to ask.
- A shop where a supplier is late and the new date is not known yet, which needs an honest "not confirmed yet, next update on Friday" email rather than a guessed date.
- A firm that uses the Day 15 weekly report and wants each job on the late-jobs list turned into a customer update.
- A web designer or automation freelancer who set up enquiry triage, quote follow-up or the weekly report for a client and wants the next piece of the customer journey (Days 9, 10, 12 and 15).

## Who buys it
- Owner-run machining, fabrication, sheet metal, joinery, kitchen, signage and small manufacturing firms with 2 to 50 staff whose promised dates live in a job board, ERP or spreadsheet.
- Office and production managers who write delay emails by hand and put them off because they are awkward.
- Web designers and automation freelancers who want a low-risk add-on after an enquiry, quoting or reporting build.
- Sell it as a set-up service: agree with the owner what a "promised date" and an "agreed revised date" mean, add a customer-safe `reason` column and a `next_update` column to the job board if they do not have them, map the export once, fill in the settings sheet, then run it on a real morning beside the owner so they can see every draft matches the board. An optional daily or twice-weekly run keeps it going. Price it yourself; no time-saved, retention or revenue figures are claimed here.

## How to sell it
1. Ask the owner how customers find out a job is late today. Usually it is when they ring to chase.
2. Get one export from the job board and fill in `references/update-settings-template.md`. The questions that matter most: who agrees a new date, where the customer-safe reason is written, and who sends the emails.
3. Run the skill on today's orders. Show the plan table: every order, why it does or does not get an email.
4. Show what it will not do: the order with a credit request goes to the owner with no draft, the job with no agreed date says "not confirmed yet" instead of guessing, and the internal note about the supplier never reaches the customer. Then show the checker failing on a deliberately wrong copy.
5. Keep the decisions with the business. That is the selling point: the drafts say only what the shop's own records say, and a person reads and sends every one.

## What's in the folder
- `SKILL.md` - the skill: inputs, steps, sorting rules, draft rules, output format and the draft-only guardrails
- `references/update-settings-template.md` - the settings sheet and the columns the orders export needs
- `references/update-rules.md` - which orders get which update, what each draft must and must not say, the human decision list and the gaps list
- `scripts/check_order_updates.py` - sorts every order again from the export and checks the pack against it (types, dates, reasons, notes, compensation, honesty when the date is not confirmed, greeting, sign-off, DRAFT label, gaps)
- `tests/` - fictional settings (5-day and 14-day progress windows), a fictional orders export, a passing 14-day pack and a deliberately bad pack
- `examples/EXAMPLE-order-update-pack.md` - a full fictional pack with five drafts and five human decisions, which passes the checker
- `TESTING.md` - the tests run and their results

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from a CSV export with no connectors. The checker needs Python 3 and nothing else. If a job board, ERP or mail app is connected, keep it read-only; the reviewer sends each email from their own inbox. Pairs with [Day 15](../15-weekly-ops-report/) for the late-jobs list, [Day 9](../09-enquiry-triage-drafts/) for new enquiries, [Day 10](../10-quote-follow-up-drafter/) for quotes, [Day 11](../11-rfq-intake-checklist/) for missing drawings and approvals, and [Day 12](../12-lead-management-workflow/) for owners and next actions.

More skills in the Library at [buildai.here](https://buildai.here/library) and on [GitHub](https://github.com/rhyshume1997-alt/build-ai).

## Evidence of demand (posts read on 9 December 2026)
Demand and packaging evidence, not verified sales or results:
- Reddit r/Machinists (16 March 2026), "Late on jobs.": a shop owner asks how often lead time loses a customer. Replies: "if you get ahead and inform your customer they're usually understanding"; a buyer says "If I get a call 4 weeks before the parts are due that you may need more time I can shuffle things around... If the parts just don't show up then I'm out of luck" - https://www.reddit.com/r/Machinists/comments/1rvd2y2/late_on_jobs/
- Reddit r/Businessowners (17 September 2026), "When a delivery date looks shaky, how early do you tell the customer?": replies say warn as soon as the date is at risk, even without a new date, and name the day you will update them - https://www.reddit.com/r/Businessowners/comments/1wj9dl1/when_a_delivery_date_looks_shaky_how_early_do_you/
- Reddit r/manufacturing (2 July 2024): a buyer of fabrication and machining work on what puts them off a shop: "If I have to chase you down just to get a simple update, that's a major problem" and, on missed dates, "at least have the courtesy to let me know ahead of time" - https://www.reddit.com/r/manufacturing/comments/1dtus6o/when_you_hire_a_metal_fabrication_welding_or/
- Reddit r/Machinists (31 December 2024), "Lying to customers": "customers are usually ok with delays IF they know about it right up front" - https://www.reddit.com/r/Machinists/comments/1hqmvip/lying_to_customers/
- Practical Machinist forum, "Nagging Customers?": a prototype shop spends "hours on the phone every week, just providing 'status' updates on in-process jobs"; another keeps a shared spreadsheet for one customer so there is no constant chasing - https://www.practicalmachinist.com/forum/threads/nagging-customers.322646/
- X (1 November 2026): a machining skill pack for Claude lists "late-order update" among its 10 skills - https://x.com/Machining_RFQs/status/2116804543073656869
- X (6 December 2026): "let the machine send the late-order notice. Write the apology yourself." - https://x.com/rh_fardin/status/2129621897721831862
- X (8 December 2026): "AI recommends a $4,000 expedite on a late order. Data's correct. The customer moved the date by email last week." - https://x.com/learieherc/status/2130393274477105176
- X (27 November 2026): on AI replies to a late-order complaint: "Promised a refund? Blamed the courier? Made up a discount code?" - https://x.com/USAICompliance/status/2126422929114104297
- X (1 December 2026): "Your customer shouldn't be your late-order alert." - https://x.com/Xorosoft/status/2127764655288553630
- CNCFloor guide (22 August 2026), "How to Tell a Customer Their Order Is Delayed": state the part, the original date and the new date; give one honest reason; "If you don't have a firm date yet, say when you will have one" - https://getcncfloor.com/blog/how-to-tell-a-customer-their-order-is-delayed/

This skill takes the line those posts point to: tell the customer before they chase, use the shop's own dates and reason, say "not confirmed yet" rather than guess, and leave the apology, any credit and the send button to a person.

Not a quoting, invoicing, complaints or scheduling tool, and not an auto-sender.
