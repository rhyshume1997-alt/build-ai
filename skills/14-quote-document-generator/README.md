# Day 14: Quote Document Generator

A portable Agent Skill that turns a confirmed scope of work into a clean, customer-facing quote or proposal document using only the prices, rates, VAT status, deposit, payment terms, validity, lead times, assumptions, exclusions and terms the firm already uses. Every line price comes from the firm's own price list or an owner-confirmed one-off price, every quantity from the confirmed scope, and the line totals, subtotal, VAT (or no VAT line at all when the firm is not VAT registered), deposit, balance and validity date are worked out and checked. A trace table shows where every figure came from, and every gap is marked `[CHECK: ...]` instead of guessed. It never sends anything and never decides what a job should cost. It is the write-up, not the estimate.

## Use cases
- A fabricator, joiner, electrician or builder who knows the price after the site visit but loses evenings turning notes into a quote that looks professional.
- A small machine shop or fabrication firm whose estimator has confirmed the lines on an RFQ and wants the quotation written up in the house layout, with the right lead times, payment terms and validity date every time.
- A sole trader who is not VAT registered and needs quotes that never show a VAT line by mistake, or a VAT-registered firm that needs the VAT and VAT number right on every quote.
- An owner who wants a second check on a quote before it goes out: run the checker against the facts sheet and confirmed scope to catch a wrong unit price, a quantity that drifted, a sum that does not add up or a "free delivery" nobody agreed.
- A web designer or automation freelancer adding quote write-ups to a client's enquiry or RFQ workflow, between RFQ intake (Day 11) and quote follow-up (Day 10).

## Who buys it
- Owner-run trades, fabrication, machining, joinery, installation and building firms where the person who prices the job is also the person who types the quote.
- Office managers and estimators who send several quotes a week from Word, Excel or a PDF template.
- Web designers and automation freelancers who already build enquiry forms and RFQ intake for trades clients and want a repeatable, low-risk next step.
- Sell it as a set-up service: build the quote facts sheet with the owner (price list with codes, rates, VAT status, deposit, payment terms, validity, lead times, standard assumptions, exclusions and terms), produce two or three real quotes side by side with the owner's own, agree the layout, then hand over the skill and the checker. An optional monthly price-list review keeps it current. Price it yourself; no time-saved, win-rate or revenue figures are claimed here.

## How to sell it
1. Ask the owner for their current quote template, their price list or rate card, and two recent quotes they were happy with.
2. Fill in `references/quote-facts-template.md` with them. The questions that matter most: are you VAT registered, what deposit and payment terms do you really use, how long is a quote valid, and what do you always exclude?
3. Take one real job they have already priced, write the confirmed scope with them, run the skill and put the draft beside their own quote. Show the trace table: every figure points back to their own price list or their own confirmed scope.
4. Show the checker failing on a deliberately wrong copy (a changed price, a VAT line on a firm that is not VAT registered, a missing exclusion) so they can see what it catches.
5. Keep the decisions with the business. That is the selling point: the owner sets the prices and confirms the scope, the skill writes it up, and no quote reaches a customer until a person has checked it and sent it.

## What's in the folder
- `SKILL.md` - the skill: inputs, steps, line items, totals and VAT, dates and terms, gaps, trace table, output format and the draft-only rules
- `references/quote-facts-template.md` - the facts sheet every quote is allowed to use (price list, VAT, deposit, payment terms, validity, lead times, assumptions, exclusions, terms)
- `references/document-rules.md` - allowed sources, gap handling, arithmetic and VAT rules, wording rules and layout
- `scripts/check_quote_doc.py` - mechanical check of a draft quote against the facts sheet and confirmed scope (DRAFT label, nothing sent, every price, rate, lead time, payment term and date traced, line and total arithmetic, VAT handled per the facts sheet, validity date, assumptions and exclusions present, gaps marked [CHECK: ...], no placeholders or unapproved offers)
- `tests/` - fictional facts sheets (not VAT registered and VAT registered), a fictional confirmed scope, a passing VAT-registered quote and a deliberately bad quote
- `examples/EXAMPLE-quote-document.md` - a full fictional quote with trace table and reviewer checks, which passes the checker
- `TESTING.md` - the tests run and their results

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from a pasted facts sheet and confirmed scope with no connectors. The checker needs Python 3 and nothing else. If a mail, quoting or accounts tool is connected, keep it read-only; the reviewer sends. Pairs with [Day 11](../11-rfq-intake-checklist/) before quoting, [Day 10](../10-quote-follow-up-drafter/) after the quote is sent, and [Day 9](../09-enquiry-triage-drafts/) and [Day 12](../12-lead-management-workflow/) for enquiries and the wider pipeline. A missing-information reply skill is planned for a later day.

More skills in the Library at [buildai.here](https://buildai.here/library) and on [GitHub](https://github.com/rhyshume1997-alt/build-ai).

## Evidence of demand (posts read on 7 December 2026)
Demand and packaging evidence, not verified sales or results:
- X (18 October 2026): Grok Skills on the iOS app include built-ins "like document generation" alongside custom skills - https://x.com/grok/status/2111917332394123529
- X (1 November 2026): a machining skill pack lists an RFQ checklist, missing-info reply and quote follow-up; the same thread says its RFQ skill "leaves every price blank for your estimator" - https://x.com/Machining_RFQs/status/2116804543073656869
- X (1 October 2026): "You polished the quote document. Fonts, line items, terms, everything clean" but the pricing underneath still took two days to collect - https://x.com/stephanebalon/status/2105710081270800461
- X (21 November 2026): a product for plumbers and electricians that "writes your quotes" with "nothing goes out until you say so" (the author's own product) - https://x.com/GetPebbleBot/status/2123933504966922397
- X (24 October 2026): "If AI writes your quotes or reports, have a human verify the numbers" - https://x.com/vantasoft/status/2114097105614799058
- X (1 November 2026): a free AI quote generator pitched as "a client's whatsapp message in, pdf quote out" (the author's own tool) - https://x.com/andrevalleee/status/2117029102544650434
- Reddit r/Contractor (October 2026): "Best AI to use for my construction company." Replies say don't let it price the job ("it never gets to say a number I didn't give it") and use it to turn a site walk into a clean scope with the exclusions spelled out - https://www.reddit.com/r/Contractor/comments/1x6sku2/best_ai_to_use_for_my_construction_company/
- Reddit r/Contractor (February 2026): an owner spending about an hour per estimate every night after jobs; one reply speaks the scope into ChatGPT for line items and edits them in an estimating app - https://www.reddit.com/r/Contractor/comments/1qxelr4/how_to_create_estimates_faster_without_spending/
- Reddit r/handyman (June 2026): 45 to 60 minutes writing each quote after a walkthrough; a reply splits it into field notes and a saved desk template "with common line items and exclusions" - https://www.reddit.com/r/handyman/comments/1u2hlcq/how_long_does_it_take_you_to_send_a_quote_after_a/
- Reddit r/smallbusinessuk (January 2026): a small electrical firm back to quoting in the evenings and at weekends from Word and PDF templates - https://www.reddit.com/r/smallbusinessuk/comments/1q8mcat/back_to_doing_invoicing_and_quotes_at_evenings/
- Reddit r/smallbusiness (March 2026): an electrician cut estimates from 45 to about 10 minutes with templates because most of the language (scope, terms, payment schedule) is the same each time - https://www.reddit.com/r/smallbusiness/comments/1riwzl9/how_do_you_handle_proposals_and_invoicing_as_a/
- Reddit r/Machinists (July 2026): "How do u handle quoting rn" - spreadsheets and gut feel are the norm, and a buyer says the easiest quotes to compare break out material, setup, machine time, outside processes "and any assumptions" - https://www.reddit.com/r/Machinists/comments/1uxl5bx/how_do_u_handle_quoting_rn/
- Reddit r/Machinists (August 2026): a shop asking about automated quoting tools; replies say automated prices get revised once a person looks, and one helper used past jobs as a starting point "rather than having an AI guess what the new job should cost" - https://www.reddit.com/r/Machinists/comments/1vzvjh8/hows_your_experience_with_automated_quoting_tools/

This skill takes the line those posts point to: the person who knows the job sets the price and confirms the scope, the write-up and the sums are automated, every figure is traceable, and sending stays with a person.

Not an estimating or costing tool, an invoice or contract generator, a pricing adviser or legal advice on terms.
