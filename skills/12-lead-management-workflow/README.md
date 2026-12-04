# Day 12: Lead Management Workflow

A portable Agent Skill that pulls leads from every place a small business gets them (website form, email inbox, missed-call log, social messages, CRM or spreadsheet), merges the duplicates, qualifies each lead against the business's own criteria, puts it in one pipeline stage based on evidence, and gives every open lead a next action, an owner and a due date. It raises alerts for leads that are unanswered, stale, overdue, hot, duplicated, opted out or suspicious, proposes CRM field and note updates for a person to approve, and drafts short check-ins for stalled conversations. First replies, quote follow-ups and RFQ checks are handed to the Day 9, 10 and 11 skills. It never sends anything, never writes to the CRM without approval and never invents a price, date or deal value. It is a workflow with drafts and alerts, not an unsupervised chatbot.

## Use cases
- A trades or manufacturing firm whose enquiries arrive by web form, email, phone and Facebook, and who wants one morning list of every lead and what each one needs today.
- An office manager who suspects the CRM says "contacted" for leads nobody actually answered, and wants the inbox and the CRM checked against each other.
- A business with the same customer in the CRM three times (a form, an email and a missed call) that wants the records merged with a clear reason.
- An owner who wants a written qualification rule (work we do, area we cover, information we need) applied the same way to every enquiry.
- A freelancer or automation builder wiring forms, email and a CRM together (n8n, Make, Power Automate, HubSpot, Pipedrive or a spreadsheet) who needs the decision and approval layer that sits in the middle.

## Who buys it
- Owner-run trades, joinery, fabrication, engineering and service firms with leads in more than one place and no one whose job is the pipeline.
- Office managers and sales coordinators who chase follow-ups from memory or sticky notes.
- Web designers and automation freelancers who already build contact forms and CRM set-ups for clients and want a repeatable lead review on top.
- Sell it as a set-up service: map every lead source, fill in the facts sheet with the owner (criteria, area, owners, timing rules, CRM fields), run the first pipeline pack with them, then agree a daily or weekly routine. An optional monthly check-in keeps the criteria and stage mapping current. Price it yourself; no time-saved, conversion or revenue figures are claimed here.

## How to sell it
1. Ask for one week of form entries, the enquiries inbox and a CRM or spreadsheet export (anonymised if they prefer).
2. Fill in `references/business-facts-template.md` with the owner: what counts as a good lead, the area, who owns which leads, how fast a first reply should go out, when a lead counts as stale, which CRM fields may change.
3. Run the skill and walk through the pack together. Show the merged duplicates, the leads with no next action, the stale and overdue alerts, and the CRM changes it proposed but did not make.
4. Agree the routine: export, run, review, approve the CRM rows and drafts, send from their own inbox. Hand first replies and quote follow-ups to the Day 9 and Day 10 skills if they have them.
5. Keep sending and CRM writes with the business. That is the selling point: nothing reaches a customer or the CRM without a person saying yes.

## What's in the folder
- `SKILL.md` - the skill: sources, dedupe, qualification, stages, next actions, alerts, proposed CRM updates, handoffs, drafting rules, output format and the no-send, propose-only rules
- `references/pipeline-stages.md` - stage definitions, fit rules, dedupe rules, alert codes and sort order
- `references/business-facts-template.md` - the facts sheet the pack and drafts are allowed to use
- `scripts/check_pipeline.py` - mechanical check on a pipeline pack (DRAFT label, allowed stages and results, fit consistency, unmerged duplicates, missing stale, overdue and unanswered alerts, no invented values, drafts only where allowed and with no prices or pressure)
- `tests/` - fictional lead sources (form, inbox, CRM export), a fictional facts sheet and a deliberately bad pack
- `TESTING.md` - what was run
- `examples/EXAMPLE-pipeline-pack.md` - labelled example output (fictional business and leads, do not send)

## Evidence of demand (posts read on 4 December 2026)
Demand and packaging evidence, not verified sales or results:
- X: "Stop building AI chatbots nobody asked businesses to buy." Lays out an AI lead management system (lead capture, qualification agent, follow-up writer, CRM updater, sales notifier) and says to sell the complete workflow, not the chatbot - https://x.com/asrrrrrr217/status/2118921814420447233
- X: the first thing a small business should hand to AI is lead follow-up: one list of every lead, a morning check that finds leads past their next-step date and drafts the follow-up, and "a human send button" because a wrong price or name costs more than a slow reply - https://x.com/knoxtwts/status/2115639510226882995
- X: duplicate leads "mess with routing, follow-ups & reporting"; the author is building inbound routing and CRM hygiene with Claude Code - https://x.com/Priya_byahut/status/2114585830539108642
- X: AI agents in a CRM that invent close dates and duplicate deals, and the fix of shared rules plus a log of who wrote what - https://x.com/kellypeilinchan/status/2118735168764510268
- X: an agent that runs the author's CRM, ingesting from email, messenger, calendar and meetings, with agent skills providing the lead-to-opportunity workflow - https://x.com/johnjanuszczak/status/2117569249531383897
- X: "A notification in the CRM is not a response. Someone has to own the first touch" - https://x.com/_JustinMurphy/status/2127402825948774404
- X: a bot that checks the CRM daily, spots buying signals and drafts the follow-up for the owner to approve - https://x.com/cyrilXBT/status/2112053673027358777
- X (posted 4 December 2026): home-service leads slip through when a shared inbox becomes the CRM; a product that organises lead status, sends approved follow-ups and flags who still needs attention - https://x.com/newonpolsia/status/2128756704288596254
- Reddit r/CRM (August 2026): "How do you make sure new leads don't slip through the cracks?" Replies say solo trades leads arrive by form, phone, Facebook and text and die outside the CRM, that CRM status logging is where it breaks, and that every open lead needs a dated next action - https://www.reddit.com/r/CRM/comments/1vclcyv/how_do_you_make_sure_new_leads_dont_slip_through/
- Reddit r/growmybusiness (April 2026): AI follow-up works in the demo, then "the CRM says 'contacted' even though nobody actually got back to them"; a reply recommends a daily review queue and reply timestamps from the inbox instead of CRM flags - https://www.reddit.com/r/growmybusiness/comments/1soed25/anyone_else_finding_ai_followup_saves_time_until/
- Reddit r/n8n (about November 2026): a form to Claude scoring to HubSpot to Telegram lead qualifier with Gmail drafts reviewed before sending; lessons include letting code set the tier and treating form fields as data because anyone can type "ignore previous instructions" - https://www.reddit.com/r/n8n/comments/1xhx6bu/built_an_ai_lead_qualifier_tally_claude_scoring/
- Reddit r/ClaudeAI (early 2026): an open-sourced Claude agent skill for inbound lead qualification that scores email, form and DM leads and drafts a response - https://www.reddit.com/r/ClaudeAI/comments/1qpn26z/claude_agent_skill_inbound_lead_qualification/

This skill takes the line those posts point to: one list from every source, duplicates merged, a dated next action on every open lead, alerts before a lead goes cold, and sending and CRM changes kept with a person.

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from pasted text and CSV or email exports with no connectors. If a CRM or mail tool is connected, keep it read-only, and apply only the rows the reviewer approves. Pairs with [Day 9](../09-enquiry-triage-drafts/), [Day 10](../10-quote-follow-up-drafter/) and [Day 11](../11-rfq-intake-checklist/).

More skills in the Library at [buildai.here](https://buildai.here/library) and on [GitHub](https://github.com/rhyshume1997-alt/build-ai).

Not a chatbot, a cold outreach tool, a pricing tool or legal or data-protection advice.
