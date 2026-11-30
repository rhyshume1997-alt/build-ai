> **EXAMPLE OUTPUT.** Produced by following this skill on `tests/fictional-brief.md`. Firthbank Components Ltd, Oakwell Precision Ltd, the people, addresses and URLs are **fictional test fixtures**. Do not send these emails. Do not treat any name or address as real.

# GTM pack: Monday shortage-and-late-order digest → Oakwell Precision Ltd
Status: DRAFT — not sent
Lawful-basis note: Fictional UK Ltd → fictional UK Ltd work address. In a real run this would be treated as PECR corporate-subscriber B2B plus a GDPR legitimate-interests record, and the body includes CAN-SPAM-style postal address and opt-out. This test pack is not legal advice and is not send-ready for any real person.
Suppression checked: yes (fixture list was empty; "already a customer" did not apply). Still not send-ready: the prospect is fictional.

## ICP brief
- Buys: UK precision-engineering / job-shops, about 10–80 people, still chasing late orders from spreadsheets. Source: sender's ICP notes in the fixture.
- Does not buy: firms on an ERP the sender cannot integrate with; consumer / hobby machinists. Source: same notes.
- Trigger: a public sign that late jobs or the job book are still handled in a spreadsheet (careers ad, process page).
- One sentence the email may claim: "We run this digest on our own job book each Monday." Source: sender's allowed proof in the fixture. No third-party results exist — do not invent any.

## Research card
- Company: Oakwell Precision Ltd (fictional)
- Site: fixture excerpt labelled as the careers / about text in `tests/fictional-brief.md` — not fetched live, not a real URL
- Observation (10 Nov 2026, per fixture): the firm manufactures small-batch CNC parts for UK OEMs; the production office "still updates a shared late-jobs spreadsheet every morning"; careers page lists "Production coordinator (job book and supplier chases)" dated 10 November 2026.
- Likely buyer: operations / production lead (the coordinator role is a hiring signal, not a named person — no personal inbox is used)
- Reasons not to email: none in the fixture; in a real run, stop if this domain is on the suppression list
- Gaps: no named contact, no live website, no evidence this firm wants a vendor. [SOURCE NEEDED] for any real send: a real public page and a corporate address collected lawfully

## Email 1 (first touch)
To: production@oakwell.example (fixture address — do not send)
Subject: Your late-jobs spreadsheet and a Monday digest
---
Hello,

I read on Oakwell Precision's careers page (10 November 2026 fixture text) that the production office still updates a shared late-jobs spreadsheet each morning, and that you are hiring a production coordinator for the job book and supplier chases.

I am Alex Reid, operations director at Firthbank Components Ltd. We run a short Monday email digest of shortages and late orders from our own CSV job-book export — no new ERP. I am not claiming we have done this for Oakwell or for any named third party.

If useful, would you be open to a 15-minute call next week so I can show you a sample of the digest we run on our own book, and you can tell me whether it is relevant?

If this is not relevant, reply "unsubscribe" and I will not email again.

Alex Reid
Operations director, Firthbank Components Ltd
https://example.com/firthbank-components
12 Harbour Lane, Glasgow, G1 1AA, United Kingdom

## Email 2 (follow-up, day 7)
To: production@oakwell.example (fixture address — do not send)
Subject: Follow-up: Monday digest from our own job book
---
Hello,

A short follow-up to my email last week about the late-jobs spreadsheet mentioned on your careers page. I am still not assuming it is a problem — only that a Monday digest from existing CSV exports might be useful if the spreadsheet is still the source of truth.

Happy to send a one-page description of what we run on our own job book, or to stop here.

If this is not relevant, reply "unsubscribe" and I will not email again.

Alex Reid
Operations director, Firthbank Components Ltd
https://example.com/firthbank-components
12 Harbour Lane, Glasgow, G1 1AA, United Kingdom

## Sequence plan
| Day | Touch | Channel | Status |
| ---: | --- | --- | --- |
| 0 | Email 1 | email | draft, awaiting approval — not sent |
| 7 | Email 2 | email | draft, awaiting approval — not sent |
| after | stop | — | no third touch unless a named human asks |

Nothing is sent until a named human approves the exact text and the recipient list. This example must never be sent.

## Do not use
- Any invented client result, named contact, or "you are struggling" line
- The fixture address as if it were real
- A third follow-up
