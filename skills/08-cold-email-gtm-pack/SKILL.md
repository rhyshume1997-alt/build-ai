---
name: 08-cold-email-gtm-pack
description: Builds a GTM outbound pack from a real ICP and sourced prospect facts — prospect research brief, personalised first-touch draft, one follow-up, and a short sequence plan. Use when asked to research prospects, write cold email, plan outreach sequences, or define an ICP. Drafts only; never sends, never invents facts, always includes an opt-out, and follows GDPR, UK PECR and US CAN-SPAM.
---

# Cold Email and GTM Pack

Turn a real offer and a real list of companies into an **ICP brief**, a **sourced research card** per prospect, a **first-touch draft**, **one follow-up**, and a **short sequence plan**. Everything stays a draft until a named human approves a send.

## When to use

- "Write a cold email / outreach sequence / follow-up for this prospect."
- "Who is our ICP?" / "Research this company before I email them."
- Building a repeatable outbound pack for a specific offer (B2B, named firms).

Do **not** use it for mass unsolicited mail to personal/consumer addresses, purchased lists of unknown origin, or anything that needs invented praise to work.

## Inputs

| Input | Required | Notes |
| --- | --- | --- |
| Sender identity | Yes | Legal name, role, company, website, physical mailing address (CAN-SPAM), reply-to |
| Offer | Yes | What you actually sell, who it is for, one proof point you can source |
| ICP notes | Recommended | Industries, size, geography, trigger events; or ask to draft an ICP first |
| Prospect | Yes, per email | Company name and a source URL, or a research brief the human already verified |
| Suppression list | Yes before any send list | People and domains that opted out, bounced, or must not be contacted |
| Jurisdiction | Recommended | Default: treat as UK PECR + GDPR *and* US CAN-SPAM if the list may include US recipients |

If a fact is missing, leave a `[SOURCE NEEDED]` placeholder. Never fill gaps with guesses.

## Steps

1. **ICP brief (once per offer).** From the sender's real customers, site and offer — not invented personas — write: who buys, who does not, trigger events, disqualifiers, and the one sentence the email is allowed to claim. Mark every claim with a source (the sender's site, a case study they provided, or "unverified — do not use in email").
2. **Prospect research.** Use only public pages the human pointed to, or pages you actually opened this turn. Capture: what the firm does, one specific, dated, cited observation (a page, a hire, a product, a job ad), the likely buyer role, and any reason *not* to email (existing customer, already opted out, consumer/personal address only). Output a research card. If you cannot find a real hook, say so and stop or ask for a better source — do not invent one.
3. **Lawful-basis check (before drafting).**
   - **UK / UK PECR:** unsolicited marketing email to a *corporate* subscriber (e.g. a generic or work address at a limited company) can be sent if you identify yourself, say how you got the address if asked, and offer a simple opt-out. Do not email sole traders or consumers without consent or another PECR-valid route. Personal data still needs a GDPR lawful basis (often legitimate interests for B2B, with a recorded balancing test).
   - **GDPR:** minimise data; do not scrape private profiles or login walls; keep a record of source and suppression; honour opt-outs promptly.
   - **US CAN-SPAM:** accurate From and Subject (no deceptive headers), a physical postal address, a working opt-out, honoured within 10 business days, and no selling of the opted-out address.
   - If the prospect is in a jurisdiction you cannot reason about, say so and do not draft a send-ready email.
4. **First-touch draft.** Plain text, 80–150 words. Structure:
   - Subject: specific and honest (no "Re:" or "quick question" tricks).
   - Opening line that uses only a cited fact from the research card.
   - One relevant observation + one clear, modest ask (a 15-minute call, a pointer to the right person, or permission to send a one-pager). No fake urgency, no invented clients, no fabricated results, no "I noticed you were struggling".
   - Sign-off with real name, role, company, website, and physical address.
   - **Opt-out line in every email**, e.g. "If this isn't relevant, reply 'unsubscribe' and I won't email again."
5. **One follow-up (default).** Wait at least 5 working days. Shorter, refers to the first email, adds at most one new sourced fact or a useful public resource, same opt-out. Do not write a third or later touch unless the human explicitly asks; if they do, cap the plan at 3 total touches and never "break up" or guilt language.
6. **Sequence plan (not a send).** A table: day 0 first touch, day 7 follow-up, optional day 14 last touch, then stop. Channels: email only unless the human also asked for LinkedIn and you have a policy for that. State: "Nothing is sent until [name] approves the exact text and the recipient list."
7. **Human approval gate.** Present drafts. Do not create a Gmail/Outlook draft, click send, or add anyone to a sequence in a tool unless the human named the recipients, approved the exact wording, and confirmed the suppression list was checked.

## Output format

```markdown
# GTM pack: <offer> → <prospect or segment>
Status: DRAFT — not sent
Lawful-basis note: <PECR / GDPR / CAN-SPAM as applied>
Suppression checked: yes/no (if no, do not treat as send-ready)

## ICP brief
...

## Research card
- Company, site (URL opened)
- Observation (fact + URL + date seen)
- Likely buyer
- Reasons not to email (if any)
- Gaps: [SOURCE NEEDED] ...

## Email 1 (first touch)
Subject: ...
---
<body with opt-out and postal address>

## Email 2 (follow-up, day 7)
...

## Sequence plan
| Day | Touch | Channel | Status |
| 0 | Email 1 | email | draft, awaiting approval |
| 7 | Email 2 | email | draft, awaiting approval |

## Do not use
Facts that were not sourced, personal/consumer addresses, anyone on the suppression list.
```

## Guardrails

- **Never send.** Drafts only until explicit approval of the exact text and named recipients.
- **Never invent facts, titles, metrics, clients, or compliments.** If the hook is weak, say so.
- **Always include a working opt-out and a physical postal address** in every email body.
- **Honour suppression, bounces and "don't contact" lists.** If the list is missing, the pack is not send-ready.
- **No purchased or scraped lists** of unknown lawful origin. No harvesting personal emails from unofficial sources or login-walled pages.
- **No deceptive subject lines**, fake "Re:"/"Fwd:", misleading From names, or tracking pixels presented as required.
- **UK Ltd/LLP preference** when the sender is a UK business writing to UK firms; flag sole traders and consumers as higher-risk under PECR.
- This skill is not legal advice. If the campaign is large, uses automated sending, or targets mixed jurisdictions, the human should check with their own counsel.

## Tool notes

- **Claude Code:** `.claude/skills/08-cold-email-gtm-pack/`. Keep sending tools (Gmail, APIs) out of the session unless the human has approved a send. If a mail tool is connected, still stop at draft text in the chat unless they named the recipients and wording.
- **GitHub Copilot:** `.github/skills/08-cold-email-gtm-pack/`; paste the ICP notes and the research sources, do not ask it to "just email them".
- **Grok Build:** `~/.grok/skills/`. Same send ban.
