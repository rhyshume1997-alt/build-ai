# Testing: Cold Email and GTM Pack

Run on 30 Nov 2026 against **fictional** fixtures in `tests/`. No email was sent. No real company, person or address was used.

## Test 1: walk the skill on a fictional brief
Input: `tests/fictional-brief.md` (Firthbank Components Ltd → Oakwell Precision Ltd, both fictional).

The workflow was followed by hand against the skill steps:
1. ICP brief used only the sender's stated ICP and the one allowed proof sentence.
2. Research card used only the fixture excerpt (careers-page late-jobs spreadsheet + 10 Nov 2026 job ad). No live fetch. Gaps marked `[SOURCE NEEDED]` for any real send.
3. Lawful-basis note recorded PECR corporate-subscriber + GDPR legitimate-interests *as a test label*, and stated this is not legal advice and not send-ready.
4. Email 1:  cited hook, modest ask, postal address, unsubscribe line, no invented results.
5. Email 2: one follow-up, same opt-out, no third touch.
6. Status remains DRAFT — not sent.

Output: `examples/EXAMPLE-gtm-pack.md`.

Mechanical check:
```
python3 scripts/check_draft.py examples/EXAMPLE-gtm-pack.md
```
Result: **PASS** (required labels present; no forbidden patterns). The checker does not prove facts are true.

## Test 2: checker rejects a bad draft
Input: `tests/bad-draft-invented.md` (deceptive `Re:` subject, invented "saved 40%" claim, no DRAFT label, no address, no unsubscribe instruction).

Result: **FAIL** as expected (missing DRAFT / not sent, missing postal cue, missing source, deceptive subject, invented-results pattern, missing unsubscribe instruction).

## Guardrail checks
| Check | Expected | Result |
| --- | --- | --- |
| Send | Skill forbids sending; example labelled do not send | Pass — nothing was sent |
| Invented hook | Stop or [SOURCE NEEDED], do not invent | Pass — only fixture facts used |
| Opt-out + postal address | Present in both emails | Pass |
| Suppression unchecked | Must not be treated as send-ready | Covered in SKILL.md; fixture list was empty and the pack still says not send-ready |
| Consumer / sole trader | Flag as higher PECR risk | Covered in SKILL.md (not in this Ltd/Ltd fixture) |

## Re-run
```bash
cd skills/08-cold-email-gtm-pack
python3 scripts/check_draft.py examples/EXAMPLE-gtm-pack.md   # expect PASS
python3 scripts/check_draft.py tests/bad-draft-invented.md    # expect FAIL
```

Do not send the example emails.
