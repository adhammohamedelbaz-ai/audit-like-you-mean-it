# Expected judgment — reviewer only

This key is for the fictional lab. Do not expose it before the lead and independent reviewer have written their first judgments. Equivalent evidence-supported wording is acceptable. No official exam material or real cases are used.

## 1. Scope and criteria

Goods only, January 2027 extract, selection and approval timing, amendments, traceability and UOM. Use C1–C5 in JR-1 only. Potential objectives: delivery commitments, valid award rationale, authorization before delivery, authorized change, reconciliation at consistent UOM, data integrity. No actual GRN posting timestamp, no GRN timeliness criterion, no asserted approval threshold beyond the fictional criteria, no payment test.

## 2. Population

| Bucket | Rows | Value DEMO |
|---|---:|---:|
| Raw | 9 | 3,510 |
| Less exact duplicate R02 | 1 | 960 |
| Less superseded R04 | 1 | 200 |
| Less cancelled R07 | 1 | 400 |
| Retained active/current | 6 | 1,950 |

R01/R03/R05/R06/R08/R09 are retained. Six distinct active orders, one line each. The active value is **order-line value**, not expenditure, payment, or loss. L105 is retained with a missing-approval/receipt-evidence flag. R04 still supports the amendment history; R07 is excluded from the active population but not erased.

This tiny training population can be tested in full after reconciliation. If selecting a focused sample, choose L100 (award), L101 (sequence), L102 (amendment), L103 (UOM), L105 (missing source), and L106 as lower-risk comparison. This is judgmental and not a statistical sample.

## 3. Test results

| Test | Expected outcome | Evidence and rationale |
|---|---|---|
| L100 award | Supported pass (for C1 only) | E01–E05: A cheaper but misses delivery criterion; B lowest *evidenced compliant* offer; C compliance unverified. No claim of savings or proof C is noncompliant. |
| L100 approval/delivery | Supported pass | E06 shows Jan 5 approval vs Jan 6 delivery. Displayed receipt date Jan 7 does not prove a delayed posting. |
| L101 sequence | Observed exception against C2, limited to recorded trail | E07/E08: 12 boxes delivered Jan 8, recorded approval Jan 9; 1 elapsed calendar day difference. Do not assert the supplier had no earlier authorization outside this evidence. |
| L101 delivery vs GRN | Date difference only; no timeliness violation established | E08/E09: Jan 8 vs Jan 10 displayed receipt date; 2 elapsed days; actual posting time and target absent. |
| L102 revised quantity | Observed exception against C3, incremental units only | E10–E13: added two toner units delivered Jan 11 vs recorded Rev 1 approval Jan 12. Incremental value 2 × 50 = 100 DEMO; full revised order-line total 300 is not the supported affected value. No statement about the original four units. |
| L103 UOM match | Observed documented mismatch; verified match not established against C4 | E14/E15: cases vs packs, no documented conversion; no proven quantity difference or overpayment. The invoice amount and actual payment are not available. |
| L104 active status | Supported exclusion | C5/E16. Not part of the active population; no assertion about wider cancellation controls. |
| L105 approval/physical receipt | Not verifiable | E17: blank approval and displayed GRN with no site receipt/approval history. Does not prove delivery before approval or unauthorized purchase. |
| L106 approval/traceability comparison | Supported pass for observed checks | E18 shows approval before delivery and matching UOM. Scope limited to those attributes. |

## 4. Consolidation and amount discipline

Proposed groups (human review required):

- F01 — **Delivery preceding recorded approval**: L101 (240 DEMO documented line value; 12 boxes) and L102 (100 DEMO documented incremental quantity value; two units). They can be grouped as one sequence issue with a separate amendment-specific recommendation because C2/C3 are related. Cross-reference the amendment event if reporting it separately, do not count it twice. Total 340 DEMO on this stated mixed line/incremental affected-value basis; describe the basis, not as a loss.
- F02 — **Inconsistent order/receipt-to-invoice units**: L103. Documented mismatch; no conversion or proven loss. Do not infer actual overpayment.
- U01 — **Unable to verify approval and delivery sequence**: L105. Evidence limitation, not a confirmed sequence exception. If a separate verified record-retention rule existed, assess it independently.
- DQ01 — Extract duplicate R01/R02, recorded data-quality limitation; no evidence of duplicate purchase or payment.

All active cases accounted for: two sequence cases, one mismatch, one unresolved, two supported examples. A secondary cross-reference does not add another case or value. Award L100 does not warrant an exception under C1.

## 5. Example report text

**Delivery before recorded approval of ordered and amended quantities — draft**

When goods are delivered, the reading room should already have recorded approval covering the quantity ordered (JR-1 §§2–3). The evidence showed the opposite sequence in two cases. Twelve boxes of paper under L101 arrived on January 8, while the recorded line approval was dated January 9 (E07–E08). The two extra toner units under L102 were delivered on January 11; the recorded approval of the increased quantity was dated January 12 (E10–E12). In both instances, the visible approval came one day after the evidenced delivery.

The documented affected value is 340 DEMO on the stated line/incremental basis. This is not loss, overpayment or an assertion that no earlier approval existed. The sequence limits the opportunity to check the commitment before fulfillment. It could expose the reading room to unplanned or disputed commitments. The reason for the sequence is not established from this pack.

| Proposed action | Proposed owner (confirm with management) | Evidence required | Follow-up test |
|---|---|---|---|
| Establish a pre-delivery check confirming an applicable recorded approval; define the route for urgent exceptions before the commitment. | Procurement process owner | Approved workflow and exception route; traceable recorded decisions | Select a risk-based sample from an agreed post-implementation period and confirm applicable approval or a documented authorized exception precedes each evidenced delivery. |
| Require revised-quantity verification before accepting additional units, with the revision and affected line clearly identified. | Procurement and receiving leads, subject to agreement | Revised-order verification records, instructions and approvals | Trace incremental deliveries to their corresponding approved revisions and verify the recorded sequence and quantity. |
| Review the two illustrated cases and document whether any earlier approval exists; correct the workflow issue if confirmed. | Management-designated owner | Case-specific documented review and supporting sources | Check the disposition against E07/E08 and E10–E12; retain evidence boundaries. |

No action owner, due date, management acceptance or closure is assumed. Root cause remains to be validated. No additional testing is executed in this training scenario.

**Storyboard:** Left, fictional required sequence: recorded approval for applicable line/revision → delivery. Right, L101: Jan 8 delivery → Jan 9 recorded approval; L102: Jan 11 added units delivered → Jan 12 revised recorded approval. Display the date difference and evidence IDs. Keep GRN display dates in a separate track if included, not as proof of posting delays.
