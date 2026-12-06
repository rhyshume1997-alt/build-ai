# Day 13: Missed-Call and After-Hours Reply Pack

A portable Agent Skill that writes the short messages a trades or service firm needs when nobody can pick up the phone: SMS text-backs for in-hours, after-hours and closed-day missed calls, an urgent and safety reply, one no-reply follow-up with a STOP line, a catch-up text, a WhatsApp Business away message, a voicemail greeting and an email auto-reply. Every message uses only the firm's own hours, phone numbers, callback promises and emergency lines, so nothing promises a price, an arrival time or 24/7 cover the firm does not offer. It adds a wiring plan for the phone and messaging tools the firm already has, and can sweep a weekend's missed-call log and voicemails to merge repeat callers, flag urgent, safety, landline, do-not-text and suspicious calls, set a callback with an owner and a due date, and draft catch-up texts. It never sends anything and never switches anything on. It is the wording and the plan, not an AI receptionist.

## Use cases
- A plumber, electrician, roofer or joiner who misses calls on jobs and wants an honest text-back that names the business, says when they will ring back and asks one useful question.
- A firm with no out-of-hours service that needs after-hours replies which say so plainly and give the right emergency lines, instead of leaving callers guessing.
- An office manager who comes in on Monday to a list of weekend missed calls and voicemails and wants to know who to ring first, who cannot be texted and who has already had a reply.
- A firm closing over Christmas that needs matching SMS, WhatsApp, voicemail and email wording for the closed dates.
- A web designer or automation freelancer setting up missed-call text-back in a client's cloud phone system, n8n, Make or Power Automate who needs approved wording and send rules before anything goes live.

## Who buys it
- Owner-run trades and home-service firms (plumbing and heating, electrical, roofing, joinery, fabrication call-outs) where the person on the tools is also the person answering the phone.
- Office managers and small teams covering a shared business number.
- Web designers and automation freelancers who already build sites and contact forms for trades clients and want a repeatable, low-risk add-on.
- Sell it as a set-up service: fill in the facts sheet with the owner (hours, closed dates, callback promises, emergency cover, emergency lines, do-not-text list), produce the pack, agree the wording, then wire it into the tools they already have and test it with a staff phone. An optional monthly sweep of missed calls keeps it honest. Price it yourself; no recovered-job, conversion or revenue figures are claimed here.

## How to sell it
1. Ask the owner for their opening hours, upcoming closed dates, current voicemail greeting and, if they are happy to share, last week's missed-call report.
2. Fill in `references/business-facts-template.md` with them. The two questions that matter most: when will you really ring back, and do you offer emergency call-outs or not?
3. Run the skill and walk through the pack together. Show that every time and number in a message comes from their own answers, and that the urgent reply gives the emergency lines they chose.
4. Wire the approved templates into their existing tools (cloud phone system text-back, WhatsApp Business away message, voicemail greeting, email auto-reply) and test each one before it goes live.
5. Keep the decisions with the business. That is the selling point: no message reaches a customer and nothing is switched on without a person saying yes.

## What's in the folder
- `SKILL.md` - the skill: inputs, time bands, the nine templates, message rules, wiring plan, missed-call sweep, output format and the draft-only, nothing-switched-on rules
- `references/message-rules.md` - time bands, channel limits, plain-character rules for SMS, urgent and safety handling, alert codes, send rules and sort order
- `references/business-facts-template.md` - the facts sheet every message is allowed to use
- `scripts/check_reply_pack.py` - mechanical check on a reply pack (DRAFT label, lengths and character set, no prices or promises, no invented times or numbers, correct time bands, repeat callers merged, no texts to landlines, withheld or do-not-text numbers, urgent, safety and injection flagged, wiring not switched on)
- `tests/` - a fictional facts sheet, a fictional weekend missed-call log and a deliberately bad pack
- `TESTING.md` - what was run
- `examples/EXAMPLE-reply-pack.md` - labelled example output (fictional business and callers, do not send)

## Evidence of demand (posts read on 6 December 2026)
Demand and packaging evidence, not verified sales or results:
- X: a free starter for people who set up admin automations for electricians, HVAC and plumbers, including missed-call text-back in n8n and a Claude skill for customer replies, "tested in a real n8n install, not on live accounts yet" - https://x.com/namke0g/status/2112582127678267861
- X: after two evenings reading home-service posts, the same problem in every thread was "the phone", and the loop most of these businesses need is missed call, text back, booking, reminder - https://x.com/arnavshr09/status/2112939848546062759
- X: building a text-back plus follow-up version for HVAC and plumbing shops; "The hard part isn't the AI, it's getting the handoff to the owner right" - https://x.com/dunnohten/status/2113617195175707131
- X: a trades kit that has Grok Bot watch missed-call emails and draft a text back so the owner can answer in one tap between jobs - https://x.com/JustTapYes/status/2116341908129624185
- X (4 December 2026): set up voicemail to email and have a Grok bot check it every morning and at noon - https://x.com/EricPEllsworth/status/2128695968627605510
- X (4 December 2026): first of ten jobs AI can already do for a small business is "Turn a voicemail into a 3-line summary + a text reply" - https://x.com/Alex7apw/status/2128663146663416103
- X (4 December 2026): the biggest leak is "after-hours calls that go to voicemail with no text back" - https://x.com/innoekeh/status/2128912608509989144
- X (4 December 2026): missed-call text-back is usually the easiest yes because owners can picture it right away - https://x.com/MarkLindheimer/status/2128872216964038877
- X (3 December 2026, #smallbusinessuk): phone scripts covering the voicemail that gets messages and the missed-call text - https://x.com/klypgroup/status/2128410364442194343
- X: one pick for a sellable automation is missed-call text-back for local trades, sold as a monthly fee - https://x.com/aibigmoneydaily/status/2117287317165777018
- Reddit r/Plumbing (February 2026, replies to October 2026): "Plumbing business owners - how do you handle missed calls or after hour calls?" Replies say urgent callers often don't leave a voicemail, an automatic text within about a minute asking what's wrong and the address buys time, and after hours the text should set the expectation ("we'll call you back at 7am") - https://www.reddit.com/r/Plumbing/comments/1r5kpbl/plumbing_business_owners_how_do_you_handle_missed/
- Reddit r/AusPropertyChat (March 2026): a solo plumber's mate set up a text within about a minute of a missed call ("Sorry I missed your call, I'm on a job, I'll get back to you ASAP") and callers texted back saying they would wait - https://www.reddit.com/r/AusPropertyChat/comments/1s6j4lw/helped_my_plumber_mate_stop_losing_jobs_from/
- Reddit r/smallbusiness (April 2026): replies say a specific opener that names the business beats "Sorry we missed you, how can we help?", urgent trades calls may need a voice pickup rather than a text, and one follow-up after 24 hours is enough - https://www.reddit.com/r/smallbusiness/comments/1ssgd6d/reengaging_with_leads_from_missed_calls_via_text/

This skill takes the line those posts point to: a short, specific, honest text that names the business and says when a person will reply, safety handled plainly, one follow-up at most, and the handoff to the owner kept clear.

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from a pasted facts sheet and a call log or voicemail transcripts with no connectors. If a phone, SMS or mail tool is connected, keep it read-only and apply only the rows the reviewer approves. Pairs with [Day 9](../09-enquiry-triage-drafts/) for written replies, [Day 10](../10-quote-follow-up-drafter/) for quote follow-ups and [Day 12](../12-lead-management-workflow/) for the wider lead pipeline.

More skills in the Library at [buildai.here](https://buildai.here/library) and on [GitHub](https://github.com/rhyshume1997-alt/build-ai).

Not an AI receptionist, a marketing text tool, a pricing tool or legal advice on texting rules.
