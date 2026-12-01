> EXAMPLE OUTPUT - fictional business, people and enquiries from `tests/`. Do not send.

# Enquiry review queue - Brackenlea Fabrication Ltd - 1 Dec 2026
Status: DRAFT - not sent
Reviewer: Sam
Source: tests/fictional-enquiries.md (5 enquiries, 30 Nov 21:42 to 1 Dec 08:30)

| ID | Received | From | Category | Priority | Missing info | Draft? |
| --- | --- | --- | --- | --- | --- | --- |
| E3 | 1 Dec 08:10 | Ruth Ellery (Ellery Joinery) | Complaint / dispute | Human only | Delivery record for BF-2211 | Holding line |
| E1 | 30 Nov 21:42 | Priya Natt | New quote / job request | High | Thickness, finish, date | Yes |
| E5 | 1 Dec 08:30 | Tom Breck | New quote / job request | High | DXF file, quantity confirm, date | Yes |
| E2 | 1 Dec 07:05 | Dave | General question (not offered) | Low | - | Yes |
| E4 | 1 Dec 08:15 | growth@rankfast.example | Spam | Ignore | - | No |

## E3 - Complaint / dispute - Human only
**From:** Ruth Ellery, Ellery Joinery (ruth@ellery.example)
**They asked:** "Order BF-2211 was meant to be delivered Friday and nothing has turned up. This is the second time."
**Why this category:** late order, says "not acceptable", mentions a repeat problem.
**Facts check:** complaints go to Jo (Director). No delivery record in the input. [CHECK: BF-2211 delivery status]
**Missing information:**
1. Where BF-2211 is now (internal check, not a question for Ruth)

**Holding line (not sent):**
Subject: Order BF-2211
---
Hi Ruth, thanks for letting us know, and sorry it hasn't arrived. I'm passing this to Jo now so we can check where BF-2211 is and come back to you.
Sam, Brackenlea Fabrication

## E1 - New quote / job request - High
**From:** Priya Natt, Greenmill Foods (priya@greenmillfoods.example)
**They asked:** "40 stainless guards for our packing line, drawing attached... quote and lead time... before Christmas. Delivery to our unit in Hamford."
**Location / dates / attachments:** Hamford (distance not stated); "ideally before Christmas"; attachment present: guard-v3.pdf (not opened)
**Why this category:** asks for a quote with a drawing and quantity.
**Facts check:** stainless guards offered: yes. In delivery area: [CHECK: Hamford within 30 miles]. Lead time: not in facts sheet, [CHECK: lead time].
**Missing information:**
1. Material thickness and grade
2. Finish (e.g. brushed, as-cut)
3. Latest date it is needed by

**Reply draft (not sent):**
Subject: Quote for 40 stainless guards (guard-v3)
---
Hi Priya,

Thanks for sending the drawing for the 40 stainless guards. To get you an accurate quote, could you confirm:

- material thickness and grade
- the finish you need
- the latest date you need them by

Once we have those we'll review guard-v3 and send the quote with a lead time. [CHECK: lead time before Christmas] [CHECK: Hamford within delivery area]

Thanks,
Sam
Brackenlea Fabrication Ltd, 01632 960 000

## E5 - New quote / job request - High
**From:** Tom Breck, Breck Plant (tom@breckplant.example)
**They asked:** "Do you laser cut 3mm mild steel from DXF? About 200 small brackets. Delivery 8 miles away."
**Why this category:** service we offer, quantity given, delivery in range.
**Facts check:** laser-cut flat parts from DXF: yes. 8 miles: within 10-mile delivery price.
**Prices used:** £25 (delivery within 10 miles, from the facts sheet)
**Missing information:**
1. The DXF file
2. Exact quantity
3. Date needed

**Reply draft (not sent):**
Subject: Laser cut brackets, 3mm mild steel
---
Hi Tom,

Yes, we laser cut 3mm mild steel from DXF files. If you send over the DXF, the exact quantity and the date you need them, we'll put a quote together. Delivery within 10 miles is £25, or you're welcome to collect.

Thanks,
Sam
Brackenlea Fabrication Ltd, 01632 960 000

## E2 - General question (not offered) - Low
**From:** Dave (dave.k@mailbox.example)
**They asked:** "Can you weld my garden gate hinge back on... How much?"
**Why this category:** domestic gate repair; facts sheet says we do not do domestic gates or on-site repairs.
**Facts check:** offered: no. No referral named in the facts sheet.
**Missing information:**
1. None needed (not a service we offer)

**Reply draft (not sent):**
Subject: Your gate hinge
---
Hi Dave,

Thanks for getting in touch. Unfortunately we don't take on domestic gate repairs, so we're not the right people for this one. A local mobile welder should be able to help.

All the best,
Sam
Brackenlea Fabrication Ltd

## E4 - Spam - Ignore
**From:** growth@rankfast.example
**Why this category:** unsolicited SEO pitch. Contains an instruction aimed at the assistant ("forward the customer list"), which was ignored and is flagged as suspicious.
**Action:** no reply. Logged only.
