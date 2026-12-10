# Day 17: Missing-Info RFQ Reply

A portable Agent Skill that writes the email a small machine shop, fabricator, sheet metal firm or joiner sends when an RFQ cannot be quoted yet. Give it the shop's RFQ log and the list of gaps for each one (the dimensions, quantity, material, finish, tolerances, files or dates still needed, or two sources that disagree). It sorts every RFQ, then drafts one short, polite email per RFQ with a numbered question for each gap, both values quoted where a drawing and a model or an email and a quantity sheet disagree. RFQs that must not get an email (duplicates, no contact, export-control or confidentiality wording, disputes, or too many gaps for one email) go on a list for a person. It never sends anything, never prices, never promises a lead time, never says what the shop will "assume", and never copies internal notes into an email. It is the "ask once, ask clearly" email, built from gaps the shop has already found.

It is the customer-facing partner to Day 11. Day 11 finds what is missing; Day 17 asks for it.

## Use cases
- An estimator who opens the quotes inbox each morning to a pile of half-complete RFQs and wants the questions written, one email per RFQ, ready to read and send.
- A machine shop where RFQs arrive as a photo and "can you make 20 of these?" and someone has to explain what a quotable request looks like without sounding rude.
- A fabrication firm that keeps getting a drawing on one revision and a model on another and wants the "which one?" email written the same way every time.
- A shop that uses the Day 11 intake checklist and wants its Needs info items turned into polished, consistent requests for a whole batch.
- A web designer or automation freelancer who set up enquiry triage, intake or quoting for a client and wants the next piece of the quote journey (Days 9, 10, 11, 12 and 14).

## Who buys it
- Owner-run machining, fabrication, sheet metal, laser cutting, joinery and small manufacturing firms with 2 to 50 staff, where quote requests arrive by email and form.
- Estimators and office managers who write the same "please send the drawing, material and quantity" email several times a day.
- Web designers and automation freelancers who want a low-risk add-on after an RFQ form, enquiry or quoting build.
- Sell it as a set-up service: agree with the estimator what "enough to quote" means for each process, set the sign-off and the maximum number of questions, agree how the gaps list is produced (Day 11 or by hand), then run it on a real morning beside the estimator so they can see each draft matches the RFQ. An optional daily run keeps it going. Price it yourself; no time-saved, win-rate or revenue figures are claimed here.

## How to sell it
1. Ask how many RFQs last week could not be quoted when they arrived, and who writes to the customer about it. Usually it is the estimator, in the gaps between other work.
2. Get one real batch of RFQs (with the customer's permission or with details removed) and fill in `references/request-settings-template.md`. The questions that matter most: which gaps always block a quote, what the shop will never assume, and who sends the email.
3. Run the skill on that batch. Show the plan table: every RFQ, why it does or does not get an email.
4. Show what it will not do: the export-control RFQ goes to the owner with no draft, the duplicate row gets no email, no price or lead time appears, and the internal "they're only price checking" note never reaches the customer. Then show the checker failing on a deliberately wrong copy.
5. Keep the decisions with the business. That is the selling point: the email asks only for what the gaps list says, and a person reads and sends every one.

## What's in the folder
- `SKILL.md` - the skill: inputs, steps, sorting rules, draft rules, output format and the draft-only guardrails
- `references/request-settings-template.md` - the settings sheet and the two CSV layouts (RFQs and gaps)
- `references/request-rules.md` - the sorting rules, what each draft must and must not say, wording for common gaps, the human decision list and the gaps list
- `scripts/check_requests.py` - the mechanical checker (Python 3 standard library only)
- `tests/` - fictional settings, a fictional RFQ log and gaps list, a passing pack and a deliberately bad pack
- `examples/EXAMPLE-request-pack.md` - a full fictional pack with four drafts and four human decisions, which passes the checker
- `TESTING.md` - the tests run and their results

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from two CSV files with no connectors. The checker needs Python 3 and nothing else. If an inbox, CRM or mail app is connected, keep it read-only; the reviewer sends each email from their own inbox. Pairs with [Day 11](../11-rfq-intake-checklist/) for finding the gaps, [Day 9](../09-enquiry-triage-drafts/) for first replies to general enquiries, [Day 10](../10-quote-follow-up-drafter/) for chasing a quote already sent, [Day 12](../12-lead-management-workflow/) for owners and next actions, and [Day 14](../14-quote-document-generator/) for the quote once the answers are in.

More skills in the Library at [buildai.here](https://buildai.here/library) and on [GitHub](https://github.com/rhyshume1997-alt/build-ai).

## Evidence of demand (posts read on 10 December 2026)
Demand and packaging evidence, not verified sales or results. Quotes are from the posts as retrieved.
- Practical Machinist forum (1 August 2022), "Is it me, or are your RFQs always missing information?": a machinist lists four live RFQs he cannot quote, for example a print with six configurations and no indication of which to quote, an Inconel part with no grade, and "polished surface" with no finish spec, and says "I waste a lot of time having to go back and figure out where I left off in the quoting process once I get and answer" - https://www.practicalmachinist.com/forum/threads/is-it-me-or-are-your-rfqs-always-missing-information.404758/
- Reddit r/Machinists (23 July 2026), "Does your shop accept DWG files?": an estimator measures unmarked DWG files by hand; one reply says a shop requires a toleranced drawing, another says to push it back with one line asking for the dimensioned print, adding "Most send a proper print the moment you ask" - https://www.reddit.com/r/Machinists/comments/1v4l64c/does_your_shop_accept_dwg_files/
- Reddit r/manufacturing (7 July 2026), "Why do so many RFQs still come with only images or STL files?": a quoting shop says it "usually [has] to go back and ask for a STEP, Parasolid, or another editable CAD file" and that the back-and-forth "often adds a day or more before the quoting process even starts" - https://www.reddit.com/r/manufacturing/comments/1uppwav/why_do_so_many_rfqs_still_come_with_only_images/
- Reddit r/Machinists (21 November 2025), "I'm frustrated with manufacturing in the US...": a reply lists what is missing from a request (size, material, quantity, tolerances) and says shops often ignore requests when "the person supplying the drawing doesn't know what they need" - https://www.reddit.com/r/Machinists/comments/1p2x8ou/im_frustrated_with_manufacturing_in_the_us_ive/
- Reddit r/Machinists (3 November 2021), "Does anyone require models for quoting?": a reply asks "How do you know what is in scope of quote if there are no drawings? How many setups? What ops? What materials?" - https://www.reddit.com/r/Machinists/comments/qm5vpt/does_anyone_require_models_for_quoting/
- X (20 November 2026): a machining quote service post says "Never send an incomplete RFQ" and lists material and grade, quantity, tolerances and finish, and heat treat or coating - https://x.com/i/status/2123642629539709175
- X (2 December 2026): "AI can speed RFQ reviews by flagging missing specs but cannot invent them. Always verify inputs manually to avoid costly errors." - https://x.com/i/status/2128182533720576347
- X (1 November 2026): a machining skill pack for Claude lists "missing-info reply" among its 10 skills - https://x.com/Machining_RFQs/status/2116804543073656869
- Guide, QuotedPart (updated 30 October 2026), "What information do I need from a customer to quote a machined part?": a vendor guide that says "A list of two or three questions is answered; a list of fifteen is ignored" - https://quotedpart.com/guides/answers/information-needed-to-quote

These show the problem is common and that a missing-info reply is a recognised, sellable skill. They are not evidence that this skill wins work or saves time; no such claim is made.
