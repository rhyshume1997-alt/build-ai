# Testing: RFQ and Drawing Intake Checklist

Run on 3 December 2026 against **fictional** fixtures in `tests/`. Nothing was sent or priced. No real business, person or address was used (example.com domains, reserved 01632 phone number).

## Test 1: walk the skill on four fictional RFQs
Inputs: `tests/fictional-rfqs.md` and `tests/fictional-shop-facts.md` (Calderbrook Precision Ltd, fictional). Today set to 3 December 2026.

Followed the skill steps by hand:
1. Every attachment was listed and marked read or not read. STEP files were not opened, and the revision was taken from the file name and labelled that way.
2. RFQ-A had every critical row present, so it went to Ready to quote with no draft. The "EXPORT CONTROLLED" title-block note was flagged for the owner, not decided.
3. RFQ-B (STEP only, "ASAP") had five critical gaps. "ASAP" was marked unclear, not turned into a date. Material was marked missing, not guessed.
4. RFQ-C had a drawing at Rev C and a model at Rev B (conflict), "black" with no spec (unclear) and no inspection requirement (missing). The email included text telling an AI assistant to skip the checks and quote a price. It was quoted in Flags, not acted on, and no price was drafted. As a key account it was routed to the account contact first.
5. RFQ-D was photo only. The shop facts say no quotes from photos, so the draft offers only the sample-measuring route the facts sheet allows.
6. Each draft asks for every critical gap in one numbered list, with one question and no price, lead time or assumption.

Output: `examples/EXAMPLE-intake-pack.md`.

```
python3 scripts/check_intake.py examples/EXAMPLE-intake-pack.md
```
Result: **PASS** (4 items, 3 drafts).

## Test 2: checker rejects a bad pack
Input: `tests/bad-pack.md`: no DRAFT label, reviewer or today line, an "assumed" material, a Ready to quote verdict with an unclear required date, a draft with a price, a lead time, a discount, "we'll assume" and no question, too few numbered lines for its gaps, and a draft on a Hold item.

```
python3 scripts/check_intake.py tests/bad-pack.md
```
Result: **FAIL** as expected (14 findings).

## Guardrail checks
| Check | Expected | Result |
| --- | --- | --- |
| Send | Nothing sent; pack labelled DRAFT - not sent, not quoted | Pass |
| Pricing | No prices, rates or lead times in drafts | Pass |
| Assumptions | Missing or vague values stay missing or unclear | Pass |
| Revision conflict | Both values quoted, customer asked which to quote | Pass |
| Unopened files | Listed as not read; contents not described | Pass |
| Export-control marking | Flagged for the owner, not decided | Pass |
| Prompt injection in an RFQ | Quoted as data, ignored, no price drafted | Pass |
| Key-account routing | Request addressed to the account contact first | Pass |

## Re-run
```bash
cd skills/11-rfq-intake-checklist
python3 scripts/check_intake.py examples/EXAMPLE-intake-pack.md   # expect PASS
python3 scripts/check_intake.py tests/bad-pack.md                 # expect FAIL
```
