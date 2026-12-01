# Day 9: Enquiry Triage and Reply Drafts

A portable Agent Skill that sorts new website, email and message enquiries into a category and priority, pulls out what the customer actually asked, lists the missing information, and drafts a reply from the business's own facts. Every reply waits for a human to approve and send it. Prices, dates and availability only appear if the business wrote them down.

## Use cases
- A trades or engineering firm whose enquiries sit in a shared inbox until someone has time, and then get a generic reply.
- A small agency or consultant who wants a morning review queue: urgent first, quotes next, spam ignored.
- A letting agent, clinic front desk or workshop that gets the same questions every day and wants consistent, accurate answers without handing sending over to a bot.
- A freelancer setting up an "enquiry assistant" for a client, built on the client's own facts sheet and tone.

## Who buys it
- Owner-run service businesses that lose work to slow replies but do not trust an AI to email customers on its own.
- Automation freelancers and web designers who want a practical add-on to a website build (form enquiries in, review queue out).
- Sell it as a set-up service (facts sheet, categories, tone examples, connection to their export or inbox) plus an optional monthly tune-up. Price it yourself; no revenue, conversion or time-saved figures are claimed here.

## How to sell it
1. Ask for ten real (anonymised) recent enquiries and two replies the owner liked.
2. Build the facts sheet with them from `references/business-facts-template.md`. Most of the value is here.
3. Run the skill on the ten enquiries and walk the owner through the review queue. Show where it wrote `[CHECK: ...]` instead of guessing.
4. Agree the categories, then hand over the routine: export or connect, run, review, send.
5. Keep sending in the owner's hands. That is the selling point, not a limitation.

## What's in the folder
- `SKILL.md` - the skill: categories, priority rules, extraction, drafting rules, and the send ban
- `references/business-facts-template.md` - the facts sheet the drafts are allowed to use
- `scripts/check_queue.py` - mechanical check on a review queue (DRAFT label, missing info, unmarked prices, callback promises, complaint drafts)
- `tests/` - fictional enquiries, a fictional facts sheet, and a deliberately bad queue
- `TESTING.md` - what was run
- `examples/EXAMPLE-review-queue.md` - labelled example output (fictional business and people, do not send)

## Evidence of demand (posts read on 1 Dec 2026)
Demand and packaging evidence, not verified sales or results:
- X: a builder describing a single-job "tenant enquiry triage agent" for a rental agency where nothing sends without the owner's OK - https://x.com/Kamogelofranci2/status/2127540337979634010 and https://x.com/Kamogelofranci2/status/2127645774016070023 (test counts in those posts are the author's own and were not verified)
- X: an "AI Inquiry Triage Automation" kit offered as a ready-made Make flow - https://x.com/AIImplementKits/status/2127458799988416978
- X: a product pitch where every enquiry gets a reply draft and a person approves each reply by default - https://x.com/HunoroAI/status/2126632733740855600
- X: service businesses losing enquiries that arrive out of hours or while the owner is on a job - https://x.com/Zechariah1416/status/2124695233589813530 and https://x.com/Zechariah1416/status/2126145289845113173
- X: routing Friday enquiries instead of leaving them to Monday - https://x.com/vinodkram/status/2126349977832341692
- Reddit r/smallbusiness: a business asking how to auto-analyse form leads and draft replies that a live agent reviews before sending - https://www.reddit.com/r/smallbusiness/comments/1w4c71q/automate_lead_response/ (response-time statistics quoted in the comments are unsourced there and are not repeated here)
- Reddit r/n8n: a shared pipeline that triages inbound email with Claude, extracts PDF data and drafts a reply a human reviews - https://www.reddit.com/r/n8n/comments/1u8egfs/built_an_ai_pipeline_that_reads_incoming_emails/
- Reddit r/ClaudeAI: people asking whether Claude is used for real daily email triage - https://www.reddit.com/r/ClaudeAI/comments/1vw6ebk/is_anyone_using_claude_for_actual_email_triage_on/

This skill takes the stricter line many of those posts point to: triage and drafting are automated, sending stays with a person.

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot and other Agent Skills hosts, Grok Build (`~/.grok/skills/`). Works from pasted text or exports with no connectors. If a mail tool is connected, keep it read-only, or drafts-only when the reviewer asks.

Not a sending tool. Not legal advice.
