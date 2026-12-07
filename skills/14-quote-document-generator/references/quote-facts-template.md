# Quote facts sheet template

Fill this in once with the owner, then update it whenever a price, rate or term changes. It is the only place the quote document may take prices, rates, lead times, payment terms, VAT treatment and standard wording from. If a line is blank, the document writes `[CHECK: ...]` instead of guessing.

Keep the `Key: value` lines and the price-list table in this shape. `scripts/check_quote_doc.py` reads them.

## Business
- Business name: <legal or trading name exactly as it should appear on the quote>
- Owner: <name, and sole trader / partnership / Ltd>
- Address: <address printed on quotes>
- Email: <address quotes are sent from>
- Phone: <number printed on quotes>
- Company number: <Ltd only, or none>
- Facts checked by: <name> on <d Month yyyy>

## VAT
- VAT registered: <yes / no>
- VAT number: <number, or none>
- VAT rate: <for example 20% standard rate on all lines, or none>
- VAT wording we use: <for example "No VAT is charged: <business> is not VAT registered." or "Prices exclude VAT, which is added at 20%.">

If the firm is not VAT registered, the quote shows no VAT line and says plainly that no VAT is charged. If it is registered, the quote shows the subtotal, the VAT line at the stated rate, the total and the VAT number. Lines at a different rate (reduced or zero-rated) must be listed here by code; otherwise the skill writes `[CHECK: VAT rate for <line>]`.

## Quote rules
- Quote number format: <for example ABC-Q-YYYY-NNN>
- Next quote number: <the next free number, or "owner assigns">
- Currency: <GBP, prices to 2 decimal places>
- Validity: <N days from the quote date>
- Deposit: <N% on order, or none>
- Payment terms: <exact wording, for example "50% deposit on order, balance within 30 days of invoice">
- Minimum order charge: <£ amount, or none>
- Discounts: <none, or the exact discount rules the owner allows>
- Reviewer who checks and sends quotes: <name>

## Price list
| Code | Item | Unit | Price (£) | Lead time |
| --- | --- | --- | --- | --- |
| <CODE> | <description as it should read on a quote> | <each / metre / hour / batch / kg> | <0.00> | <N working days / - > |

One row per thing the firm sells at a set price or rate: products, labour rates, machine rates, outside processes, delivery, drawing time. Anything without a row needs an owner-confirmed price in the confirmed scope, or it is a `[CHECK: ...]` gap.

## Lead times
- Standard lead time: <N working days from deposit and sign-off>
- <Process>: <adds N working days>

## Standard assumptions
- <assumption printed on every quote>

## Standard exclusions
- <exclusion printed on every quote>

## Terms text we use (copy word for word)
- <term>

## Lines we never want
- <phrases, offers or claims the owner never wants in a quote>
