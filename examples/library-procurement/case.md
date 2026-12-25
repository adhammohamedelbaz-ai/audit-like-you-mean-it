# Fictional lab: the Juniper Reading Room

**All records below are invented for learning.** Names, transaction identifiers, dates, policies and values are illustrative only. DEMO is a fictional unit of account. This is not a real organization, a legal threshold or a professional standard. Use the evidence IDs and row IDs as exact source locators.

## Brief

A community reading room operates a library and events space. It purchases supplies and small equipment. It wants equipment delivered before workshop dates, purchases authorized before delivery, and clear links from orders to supporting receipts and bills. The illustrated month is January 2027. Audit scope: selection, purchase approval, amendments, receipt traceability and UOM verification in the provided goods sample. Payroll, services, cash payments and legal compliance are out of scope. Fieldwork is closed for the exercise.

## Criteria register (fictional document JR-1, version 1, effective 1 January 2027)

| ID | Section | Requirement |
|---|---|---|
| C1 | JR-1 §1 | For the printer purchase, choose the lowest quoted price among offers meeting the stated specification and delivery within five business days. Record the comparison and award rationale. |
| C2 | JR-1 §2 | Goods must be covered by recorded approval of the applicable order/line and revision before delivery. This lab shows only the records supplied. |
| C3 | JR-1 §3 | Any increase in ordered quantity requires approval of the revised quantity before delivery of the added units. |
| C4 | JR-1 §4 | Receipt and invoice records must be traceable to the correct order line, with consistent units or a documented conversion. Resolve mismatches before certifying a match. |
| C5 | JR-1 §5 | Canceled order lines are not included in the active open/current order population. |

There is **no** elapsed-day target for entering GRNs in this fictional policy. Do not invent a timeliness violation solely from displayed dates. The extract has no actual system-entry timestamp. All recorded approval roles and thresholds beyond the supplied criteria are unspecified.

## Evidence pack

Each evidence entry is a fictional document excerpt reproduced for this exercise; use its ID as the locator.

| Evidence ID | Record | Recorded fact |
|---|---|---|
| E01 | L100 request, §requirements | One label printer, same specification for all offers; delivery no later than five business days. Select lowest quoted price meeting requirements. |
| E02 | L100 Offer A | Meets technical specification; price 880 DEMO; promised delivery eight business days. |
| E03 | L100 Offer B | Meets technical specification; price 960 DEMO; promised delivery four business days. |
| E04 | L100 Offer C | Meets technical specification; price 990 DEMO; no recorded delivery commitment. |
| E05 | L100 signed award memo | Select B at 960 DEMO; A exceeds the delivery limit; C does not document a delivery commitment. |
| E06 | L100 approval record and delivery slip | Approval recorded Jan 5 for line 1; delivery Jan 6, one printer; ERP receipt display Jan 7. |
| E07 | L101 approval history | Applicable line approved Jan 9 (recorded); no earlier approval record provided. |
| E08 | L101 signed delivery slip | Jan 8, twelve boxes of office paper, L101 line 1. |
| E09 | L101 ERP receipt | Displayed GRN date Jan 10. No actual posting timestamp provided. |
| E10 | L102 Rev 0 approval | Jan 6, four toner units, 50 DEMO each. |
| E11 | L102 Rev 1 approval | Jan 12, quantity revised from four to six; extra two at 50 DEMO each. |
| E12 | L102 delivery slip | Jan 11, explicitly identifies the additional two toner units under Rev 1. No records for the other four units' delivery provided. |
| E13 | L102 ERP receipt | Displayed date Jan 13 for the added two. No actual posting timestamp. |
| E14 | L103 order and delivery | Order approved Jan 8; three cases of wipes, Jan 10 delivery, 40 DEMO per case. |
| E15 | L103 invoice extract | Quantity three, UOM pack, same line reference. No pack-to-case conversion or actual payment record provided. |
| E16 | L104 cancellation | Order canceled, no delivery evidenced. |
| E17 | L105 ERP extract | Jan 10 displayed GRN date; approval blank in supplied extract; no approval history or site slip provided. |
| E18 | L106 approval/receipt | Line approved Jan 11; six stands delivered Jan 12; matching ERP date and invoice UOM. |

## Data notes

The accompanying CSV represents order **versions**, not invoice payments. R01 and R02 have identical business fields except the extract row ID. Treat one as an exact duplicate for this exercise but retain both row IDs in the data-quality log. R04 is the superseded revision of R05; R07 is canceled. For L102 revision 1, the line amount is the full revised quantity, but the delivery evidence concerns two incremental units only. For L105, record active line value and mark evidence insufficient.

## Award alternatives for the machine-check exercise

| Offer | Quoted price (DEMO) | Delivery (business days) | Meets specification |
|---|---:|---:|---|
| A | 880 | 8 | yes |
| B | 960 | 4 | yes |
| C | 990 | unknown | yes |

## Learner tasks (keep the answer key closed)

1. Define scope, criteria and five or more risk hypotheses. What is not an approved criterion?
2. Reconcile counts and values by status at source and active-current grain. Document a targeted selection (include all risky cases and a comparison where feasible). No statistical inference.
3. Test the approval timeline, award decision, revision, receipt dates, UOM and missing evidence. Cite source IDs. Be precise about what the L102 delivery does and does not prove.
4. Perform an independent second review before seeing the lead's answer. Where might an AI overstate the evidence?
5. Consolidate findings without duplicating cases or counting an order value as loss.
6. Write one management-ready finding with concrete actions and follow-up criteria. If an improvement is only good practice, label it appropriately.

Do not open the answer key until the learner and independent reviewer have recorded their first judgments. No real data or system connection is needed.
