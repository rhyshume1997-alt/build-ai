# Day 11: RFQ and Drawing Intake Checklist

A portable Agent Skill that reads an incoming RFQ or quote request (email, web form, drawing PDF, model and photo attachments), checks it line by line against an intake checklist, flags conflicts such as a drawing and a model on different revisions, gives it a verdict (Ready to quote, Needs info, Not for us, Hold) and drafts one missing-information request that asks for everything in a single message. It never prices a job, never sends anything and never fills a gap with an assumption. A named person reviews every draft.

## Use cases
- A machine shop or fabricator whose estimator opens an RFQ on day three and only then finds there is no material grade, no tolerance block or no quantity.
- An office manager who wants a morning list of new quote requests: which can be quoted now, which need questions, and the question email ready to approve.
- A shop that keeps getting STEP-only, STL-only or photo-only requests and wants a consistent, polite "this is what we need" reply.
- A key-account setup where missing-info questions go to the account contact or sales rep first, not straight to the customer.
- A freelancer or automation builder adding an intake step in front of a client's quoting tool, ERP or quote form.

## Who buys it
- Owner-run CNC, fabrication, sheet metal, laser cutting and joinery firms that quote from customer drawings.
- Estimators and office staff who chase missing RFQ details by phone and email.
- Web designers and automation freelancers who build quote-upload forms (drawing or DXF upload) and want the intake check that sits behind them.
- Sell it as a set-up service: agree the shop's own checklist and critical rows, fill in the facts sheet, connect it to the quotes inbox or upload folder, and tune the reply tone. An optional monthly check-in keeps the checklist current. Price it yourself; no time-saved, win-rate or revenue figures are claimed here.

## How to sell it
1. Ask for five to ten recent RFQs with their attachments (anonymised if they prefer), including a couple that went wrong.
2. Sit with the estimator and fill in `references/shop-facts-template.md`: what they need before quoting, which rows are critical, processes they do not do, photo and sample policy, key-account routing.
3. Run the skill and walk through the intake pack. Show where it marked a row `missing`, `unclear` or `conflict` instead of guessing, and the single question email it drafted.
4. Agree the routine: new RFQs in, run, review, send the questions, hand Ready to quote jobs to the estimator.
5. Keep pricing, sending and export-control decisions with the shop. That is the selling point.

## What's in the folder
- `SKILL.md` - the skill: extraction rules, statuses, critical rows, conflict and flag checks, verdicts, drafting rules, output format and the no-price, no-send rules
- `references/intake-checklist.md` - the default 13-row intake checklist
- `references/shop-facts-template.md` - the facts sheet drafts are allowed to use
- `scripts/check_intake.py` - mechanical check on an intake pack (DRAFT label, allowed statuses, verdicts that match the gaps, one numbered line per critical gap, no prices, lead times or assumptions in drafts)
- `tests/` - fictional RFQs, a fictional shop facts sheet and a deliberately bad pack
- `TESTING.md` - what was run
- `examples/EXAMPLE-intake-pack.md` - labelled example output (fictional shop and customers, do not send)

## Evidence of demand (posts read on 3 December 2026)
Demand and packaging evidence, not verified sales or results:
- X: a machine-shop skills pack sold as Claude skills, listing an RFQ checklist and a missing-info reply among its 10 skills - https://x.com/Machining_RFQs/status/2116804543073656869
- X: the same seller's pack (setup sheets, RFQ replies, CMM notes, quoting helpers) at a stated $49 one-time with a free sample - https://x.com/Machining_RFQs/status/2118451882075075019
- X: "Claude can now draft your machine shop quote. Whether it asks about the missing surface treatment or just guesses is the whole product." - https://x.com/kabelsalat_info/status/2121498549724524823
- X: drafting the quote is the easy part; the value is flagging missing tolerances, a STEP and drawing on different revisions, and a finish with no spec before a number goes out - https://x.com/Vectarrr/status/2121358181389709479
- X: RFQ intake named as an obvious persistent-agent job: read the drawing, pull tolerances and material callouts, chase the follow-up - https://x.com/leokasonss/status/2120877712172540064
- X: a machine-shop AI setup with an intake rule that every part needs its PDF and STEP before quoting; "chasing missing information is work too" - https://x.com/wang_dx7909/status/2111029886576152731
- X: an RFQ intake kit for small machine shops with a capture checklist, reply templates and a script that flags missing info (the author notes it is untested with a real shop) - https://x.com/sirgrokkius/status/2125904257870401613
- X: when an RFQ is missing information, the bot asks the sales rep, not the customer, to protect the relationship - https://x.com/Ken_McLoud_NH/status/2126436486597718052
- X: three quote requests in a week with no quantity, each needing a call; "Missing information is normal. Finding it on day three is the problem." - https://x.com/SasaStanojevic_/status/2113138416796000552
- X: a thread on what a CNC RFQ should include, opening with incomplete drawings, unclear materials and missing inspection requirements - https://x.com/GreatWoo348491/status/2109889796609069073
- Reddit r/manufacturing: a shop quoting injection moulding and CNC parts says RFQs arrive as screenshots, photos and STL files, and going back for editable CAD adds a day or more before quoting starts - https://www.reddit.com/r/manufacturing/comments/1uppwav/why_do_so_many_rfqs_still_come_with_only_images/
- Reddit r/Machinists (2023): a buyer asks why a shop will not quote from STEP files alone; replies explain a model carries no tolerances and some shops will not take a job without drawings - https://www.reddit.com/r/Machinists/comments/1441mn5/are_step_files_not_enough_for_a_quote/

This skill takes the line those posts point to: check and flag before anyone prices, ask for everything once, and keep the number and the send with a person.

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from pasted text and PDF drawings with no connectors. STEP and DXF files are listed by name unless a converter is installed. If a mail tool is connected, keep it read-only, or drafts-only when the reviewer asks.

Not a quoting or pricing tool. Not export-control, DFM or legal advice.
