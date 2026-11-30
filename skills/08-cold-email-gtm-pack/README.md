# Day 8: Cold Email and GTM Pack

A portable Agent Skill that builds a go-to-market outbound pack from a real ICP and sourced prospect facts: a research card, a personalised first-touch draft, one follow-up, and a short sequence plan. Drafts only. It refuses invented facts, always includes an opt-out and a postal address, and is written to follow GDPR, UK PECR and US CAN-SPAM as practical working rules (not legal advice).

## Use cases
- A founder or salesperson who wants research + a first email that only uses facts they can stand behind.
- An agency packing a repeatable outbound brief for a client's offer (ICP, hooks, sequence) without turning the model into a spam cannon.
- Reviving a stalled B2B outreach process with a two-touch default and a hard stop.

## Who pays for it
- B2B founders and small commercial teams who already have an offer and need better first-touch writing and research, not a bigger list.
- Freelancers and agencies who sell "outbound pack" or "prospect research + draft sequence" as a scoped service.
- Sell as a one-off pack per offer, or a monthly research-and-draft retainer. Price it yourself; no unit sales or reply-rate figures are claimed here.

## What's in the folder
- `SKILL.md` — the skill, including lawful-basis checks and the send ban
- `references/compliance-checklist.md` — tick-list before anything is called send-ready
- `scripts/check_draft.py` — mechanical check for DRAFT label, opt-out, postal cue, and a few forbidden patterns
- `tests/` — fictional brief and a deliberately bad draft
- `TESTING.md` — what was run
- `examples/EXAMPLE-gtm-pack.md` — labelled example output (fictional firms, do not send)

## Evidence of demand (posts read on 30 Nov 2026)
Demand and packaging evidence, not verified sales:
- r/ClaudeAI thread on a "full sales team" skill set (lead-sourcing, research, ICP, email-copywriter, campaign-sender): https://www.reddit.com/r/ClaudeAI/comments/1q6ylnk/claude_code_skills_are_underrated_i_built_a_full/
- r/SaaS post about an open-sourced GTM toolkit of 166 marketing/sales skills (outbound included) — https://www.reddit.com/r/SaaS/comments/1rlntd4/open_sourced_a_gtm_automation_toolkit_for_saas/ . Author-reported customer, star, or reply-rate claims in promotional posts were **not** independently verified and are not repeated here as facts.
- X: how to run cold email through Claude Code with an ICP brief — https://x.com/RCIllingworth/status/2110445729395139064
- X: a GTM library assembled from SKILL.md files — https://x.com/AlfieJCarter/status/2075248506483183853
- X: https://x.com/jack_9947/status/2075160144766222452 , https://x.com/hugh_le_gtm/status/2127476086258737594 , https://x.com/yanndine/status/2042313518498689060
- X: marketingskills / cold-email mention — https://x.com/gardenforshadow/status/2043874313456234583 (any star or install counts in that post are unverified)

This skill is deliberately stricter than many of those packs: human approval before send, no invented personalisation, opt-out in every draft.

## Compatibility
Claude Code (`.claude/skills/`), GitHub Copilot / Agent Skills hosts, Grok Build (`~/.grok/skills/`). Keep mail-sending tools out of the session until a named human has approved the exact text and recipients.

Not legal advice. Not a sending tool.
