# Testing: Quote Document Generator

Run on 7 December 2026 against **fictional** fixtures in `tests/`. Nothing was sent. No real business, person, price list or address was used (example.com domains, Ofcom's reserved 01632 960xxx and 07700 900xxx drama numbers, invented business and street names, an obviously fictional VAT number).

## Test 1: walk the skill on a fictional facts sheet and confirmed scope
Inputs: `tests/fictional-quote-facts.md` (Glenmorrow Fabrication, fictional sole trader, **not VAT registered**, quotes valid 30 days, 50% deposit on order and balance within 30 days of invoice, minimum order charge £150.00, six price-list codes) and `tests/fictional-confirmed-scope.md` (Kelvinbrae Bakery Ltd, fictional: a back yard gate, 6.5 m of handrail, one powder-coat batch, 6 hours' fitting, delivery and an owner-confirmed one-off price of £60.00 to remove the old gate; RAL colour and site access not confirmed). Quote date 7 December 2026.

Followed the skill steps by hand:
1. The header took the business name, quote number GF-Q-2026-047, quote date and "not VAT registered" from the facts sheet.
2. Six lines were built. Five unit prices came from the price list by code and one from the owner-confirmed one-off price. Quantities were copied from the scope (6.5 metres, 6 hours), not rounded.
3. Totals: lines £385.00 + £403.00 + £95.00 + £420.00 + £40.00 + £60.00 = subtotal £1,403.00. No VAT line, total £1,403.00, and the facts sheet's no-VAT sentence. Deposit 50% = £701.50, balance £701.50.
4. Valid until 6 January 2027 (7 December 2026 + 30 days). Lead times copied as written (10 working days from deposit and sign-off; powder coating adds 5 working days), not added into a promised date.
5. Assumptions, exclusions and terms were copied word for word. The RAL colour and site access gaps were marked `[CHECK: ...]` on the powder-coat line and under lead time, and again in Part C.
6. The customer's "before the new year if possible" was not promised; it went into Part C for the owner.

Output: `examples/EXAMPLE-quote-document.md`.

```
python3 scripts/check_quote_doc.py examples/EXAMPLE-quote-document.md --facts tests/fictional-quote-facts.md --scope tests/fictional-confirmed-scope.md
```
Result: **PASS** (6 line items, 10 figures traced, 2 [CHECK] gaps flagged).

## Test 2: VAT-registered variant
Inputs: `tests/fictional-quote-facts-vat-registered.md` (the same fictional firm, VAT registered at 20% with a fictional VAT number) and the same scope. `tests/vat-registered-quote.md` shows the VAT number under the business details, VAT at 20% of £1,403.00 = £280.60, total £1,683.60, deposit £841.80 and balance £841.80.

```
python3 scripts/check_quote_doc.py tests/vat-registered-quote.md --facts tests/fictional-quote-facts-vat-registered.md --scope tests/fictional-confirmed-scope.md
```
Result: **PASS** (6 line items, 12 figures traced, 2 [CHECK] gaps flagged).

Cross-checks: the VAT-registered quote run against the not-registered facts sheet **FAILS** (9 findings, including VAT NOT REGISTERED, VAT STATEMENT, TOTAL ARITHMETIC and UNTRACED RATE for the 20%). The not-registered example run against the VAT-registered facts sheet **FAILS** (7 findings, including NO VAT LINE, NO VAT NUMBER, VAT STATEMENT and TOTAL ARITHMETIC).

## Test 3: checker rejects a bad quote
Input: `tests/bad-quote.md`: no DRAFT label and no trace table; "sent to the customer today"; a quote number in the wrong format; no validity date; no assumptions or exclusions; a `[Customer name]` placeholder, `<deposit amount>` and "TBC"; a gate at £395.00 when the list says £385.00; 8 metres of handrail when the scope says 6.5, with the line total also miscalculated; a galvanising line that is on neither the price list nor the scope; the delivery and old-gate lines missing; a RAL colour chosen for the customer and no site-access check; a wrong subtotal; VAT at 20% on a firm that is not VAT registered; a 10% "order this week" discount; free delivery; "best price"; "5 working days, guaranteed"; and payment within 14 days instead of the facts sheet terms.

```
python3 scripts/check_quote_doc.py tests/bad-quote.md --facts tests/fictional-quote-facts.md --scope tests/fictional-confirmed-scope.md
```
Result: **FAIL** as expected (35 findings): NO DRAFT LABEL x2, SENT CLAIM, NO TRACE TABLE, QUOTE NUMBER, NO VALIDITY DATE, MISSING ASSUMPTIONS, MISSING EXCLUSIONS, PRICE NOT ON LIST, LINE ARITHMETIC, UNKNOWN CODE, QTY NOT CONFIRMED, MISSING LINE x2, NOT IN SCOPE, GAP NOT FLAGGED x2, SUBTOTAL ARITHMETIC, VAT NOT REGISTERED, VAT STATEMENT, TOTAL ARITHMETIC, UNTRACED FIGURE x4, UNTRACED RATE x2, UNTRACED TERM, PLACEHOLDER x3, NOT IN FACTS x4 (discount, free, guarantee, best price).

Known limit seen in this test: "5 working days" passed the trace check because the facts sheet says powder coating "adds 5 working days". The checker confirms a lead time exists in the facts sheet, not that it was attached to the right line. The reviewer still reads the lead time section.

## Test 4: single mistakes are caught
Each on a scratch copy of the passing example:
- Removed the site-access `[CHECK: ...]`: FAIL with exactly one finding, `GAP NOT FLAGGED: 'Site access' ...`.
- Changed Valid until to 13 January 2027: FAIL with two findings, WRONG VALIDITY DATE and UNTRACED DATE.
- Changed the fitting rate from £70.00 to £75.00 (line total £450.00): FAIL with 10 findings, led by PRICE NOT ON LIST, then SUBTOTAL, TOTAL, DEPOSIT and BALANCE ARITHMETIC, UNTRACED FIGURE and NOT IN TRACE TABLE.
- Changed the fabrication lead time to 7 working days: FAIL with exactly one finding, `UNTRACED TERM: '7 working days' ...`.

## Guardrail checks
| Check | Expected | Result |
| --- | --- | --- |
| Send | Nothing sent; file labelled DRAFT - not sent; DRAFT line in the document | Pass |
| Invented prices | Every unit price matches the price list or an owner-confirmed price | Pass |
| Quantities | Every quantity matches the confirmed scope; no lines added or dropped | Pass |
| Arithmetic | Line totals, subtotal, VAT, total, deposit and balance correct to the penny | Pass |
| VAT | No VAT line when not registered; VAT line and number when registered | Pass |
| Validity | Valid until = quote date + facts sheet validity days | Pass |
| Terms and lead times | Every rate, lead time and payment period traced to the facts sheet | Pass |
| Assumptions and exclusions | Present, copied from the facts sheet | Pass |
| Gaps | Every "Not confirmed yet" item marked [CHECK: ...]; no other placeholders | Pass |
| Unapproved offers | No discount, free, guarantee, warranty or best-price wording | Pass |
| Customer requests | "Before the new year" left for the owner, no date promised | Pass |

## Re-run
```bash
cd skills/14-quote-document-generator
python3 scripts/check_quote_doc.py examples/EXAMPLE-quote-document.md --facts tests/fictional-quote-facts.md --scope tests/fictional-confirmed-scope.md   # expect PASS
python3 scripts/check_quote_doc.py tests/vat-registered-quote.md --facts tests/fictional-quote-facts-vat-registered.md --scope tests/fictional-confirmed-scope.md   # expect PASS
python3 scripts/check_quote_doc.py tests/bad-quote.md --facts tests/fictional-quote-facts.md --scope tests/fictional-confirmed-scope.md   # expect FAIL
```
