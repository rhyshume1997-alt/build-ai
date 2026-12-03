# Default RFQ intake checklist

Use the shop's own list if it has one. Otherwise use these rows, in this order. "Critical" means a firm quote is blocked until the row is `present` or `n/a`.

| # | Item | Critical by default | What counts as present |
| ---: | --- | --- | --- |
| 1 | Customer and contact route | yes | Company or person, plus the email or phone to reply to |
| 2 | Part number and revision | yes | A part ID and a revision letter or number, on the drawing or in the RFQ |
| 3 | Quantity or price breaks | yes | A number per part (or a list of breaks). "A few" is unclear |
| 4 | 2D drawing with tolerances | yes | A readable PDF or DWG with dimensions and a general tolerance block or toleranced features |
| 5 | 3D model (STEP, Parasolid, DXF for flat parts) | only if the shop facts require it | File attached and openable |
| 6 | Revision match across drawing, model and RFQ | yes | Same part number and revision everywhere |
| 7 | Material and grade | yes | Material plus grade or spec (6082-T6, 316L, S275, mild steel CR4). "Steel" or "ali" is unclear |
| 8 | Finish, coating or treatment | yes when any finish is mentioned or required | Process plus spec or colour code (powder coat RAL 9005, clear anodise 10-15 µm). "Black" is unclear. "None" is present |
| 9 | Inspection and certification | yes | What is needed (material certs 3.1, FAI, CMM report, CoC) or a clear "none" |
| 10 | Required date | yes | A date, or "x weeks from order". "ASAP" is unclear |
| 11 | Delivery or collection | no | Delivery address or collection stated |
| 12 | Quote due date | no | Date the customer wants the quote by |
| 13 | Special markings | no (flag only) | Export-control, ITAR, NDA or confidentiality notes, copied as written |

Also check, without a row of their own: units (mm or inch), number of drawings vs number of parts listed, thread callouts with no spec, welding or special processes the shop does not do.
