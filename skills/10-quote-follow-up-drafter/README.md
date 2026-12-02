# Day 10: Quote Follow-up Drafter

A portable Agent Skill that reads a quote you have already sent (PDF, pasted text or the email thread), pulls out the exact price, expiry date, lead time and scope, checks whether the customer has replied, and drafts a short, factual follow-up with one clear next question. Every draft waits for a human to approve and send it. Prices, dates and lead times are copied from the quote, never made up, and anything missing is flagged as `[CHECK: ...]`.

## Use cases
- A fabrication, machining or joinery firm that sends quotes all week and never gets round to chasing them, or feels awkward doing it.
- A trades business that wants a Monday-morning list: which quotes need a nudge today, which have expired, which customers have replied and need an answer instead of a chase.
- An office manager who wants every follow-up to quote the right figure and the real expiry date, not a guess from memory.
- A freelancer or automation builder adding a "quote follow-up" step to a client's quoting app, inbox or CRM, with the client's own wording and cadence.

## Who buys it
- Owner-run trades and manufacturing firms that lose work because quotes go quiet, but do not want an AI emailing customers on its own.
- Web designers and automation freelancers who build quote forms or quoting workflows and want a practical add-on.
- Sell it as a set-up service (facts sheet, cadence, tone examples, connection to their quote folder or inbox) plus an optional monthly tune-up. Price it yourself; no revenue, win-rate or time-saved figures are claimed here.

## How to sell it
1. Ask for five to ten recent sent quotes (anonymised if they prefer) and the threads that followed.
2. Fill in `references/quote-facts-template.md` with the owner: validity, who handles price changes, cadence, and lines they never want used (for example no discounts).
3. Run the skill and walk the owner through the follow-up pack. Show the quote record next to the original PDF, and point out where it wrote `[CHECK: ...]` instead of guessing.
4. Agree the cadence, then hand over the routine: drop in new quotes, run, review, send.
5. Keep sending, pricing and negotiating in the owner's hands. That is the selling point.

## What's in the folder
- `SKILL.md` - the skill: quote record extraction, thread status rules, cadence suggestion, drafting rules, output format and the send ban
- `references/quote-facts-template.md` - the facts sheet drafts are allowed to use
- `scripts/check_followups.py` - mechanical check on a follow-up pack (DRAFT label, records, one question per draft, no unrecorded prices or dates, no discount or pressure wording, no drafts on stopped quotes)
- `tests/` - fictional quotes and threads, a fictional facts sheet, and a deliberately bad pack
- `TESTING.md` - what was run
- `examples/EXAMPLE-follow-up-pack.md` - labelled example output (fictional business and people, do not send)

## Evidence of demand (posts read on 30 Nov and 2 Dec 2026)
Demand and packaging evidence, not verified sales or results:
- X: save the three lines every quote follow-up needs (price reminder, expiry date, the question that gets a yes) as a Claude skill - https://x.com/ZenoFlow_AI/status/2119831697290133859
- X: a free starter for trades admin automation that includes a quote follow-up flow and a Claude skill for customer replies (author notes it was not yet tested on live accounts) - https://x.com/namke0g/status/2112582127678267861
- X: "draft the quote follow-up nobody sent" named as a first assistant win for a 10-person shop - https://x.com/SamJakAI/status/2113302934641352788
- X: a HubSpot pattern where an agent reads what was quoted and drafts the chase, and the rep reviews and sends (the author says it is in early testing with no results) - https://x.com/CloudFoxHQ/status/2127326770772783293
- X: quote follow-up set up so AI drafts the reply when a customer writes back and the owner approves it - https://x.com/SunCoastAiLab/status/2127451480944689497
- X: a quote follow-up demo where follow-ups stop the moment the customer replies - https://x.com/AdrianHJMcghee/status/2127864862558626063
- X: a paid product's workflow (labelled #ad by its author): paste the quote, the date sent and the customer's question, get a 3-line follow-up, edit, then send - https://x.com/CurtsDigital/status/2125927589969568006
- X: "the quote follow-up nobody owns" as the first job to hand to an agent - https://x.com/HypergrowthSI/status/2127558398178718177
- Reddit r/smallbusiness: a tradesperson asking whether silence after a quote means no, and whether short follow-ups come across as chasing - https://www.reddit.com/r/smallbusiness/comments/1sl4ipx/sent_a_quote_last_week_heard_nothing_does_silence/
- Reddit r/smallbusiness: an electrical contractor asking how others track quotes that go quiet; replies suggest a sent date, last contact and next follow-up date per quote, and keeping messages human-written - https://www.reddit.com/r/smallbusiness/comments/1x9elm6/how_do_you_keep_track_of_quotes_that_go_quiet/
- Reddit r/AiAutomations: a roofing follow-up build with estimate follow-ups on day 2, 5 and 10 (revenue figures in the post are the author's own and are not repeated here) - https://www.reddit.com/r/AiAutomations/comments/1xhidzb/breakdown_of_the_follow_up_system_we_built_for_a/
- Reddit r/HandymanBusiness: tradespeople describing how they track and follow up quotes today, including a dated list checked every Monday and existing job software - https://www.reddit.com/r/HandymanBusiness/comments/1xcspg9/tradespeople_how_do_you_manage_customer_enquiries/

This skill takes the line most of those posts point to: the record and the draft are automated, the price stays exactly as quoted, and sending stays with a person. If the firm's quoting app already sends reminders, use this skill to write better wording and to handle the replies, not to add a second chaser.

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from pasted text, PDFs or exports with no connectors. If a mail tool is connected, keep it read-only, or drafts-only when the reviewer asks.

Not a sending tool. Not for debt collection. Not legal advice.
