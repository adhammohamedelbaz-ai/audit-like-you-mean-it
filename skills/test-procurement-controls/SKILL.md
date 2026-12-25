---
name: test-procurement-controls
description: "Execute procurement transaction tests under confirmed criteria and preserve source-level evidence for approvals, awards, amendments, delivery and receipts. Use when testing authorized, selected cases."
---
# 03 | Test transactions

## Inputs
Approved work program, selected case register, linked original evidence and criteria register. Test only approved scope, using the supplied material; no vendor or management contact without authorization.

## Workflow
1. Identify stable case keys (order or request, item/line, revision, event and source). Build a timeline from independent evidence; separate document date, approval time, physical event time, displayed ERP date and actual system-entry timestamp. Same day with no time does not establish before/after.
2. For approval tests, identify the action, applicable version, value/threshold, authority and approval timestamp. A request, submission, email transmission or created date is not approval. If only the recorded trail is visible, say “recorded approval” and do not exclude earlier authorization without evidence.
3. For award tests, record evaluation criteria before reading your conclusion. Compare all evidenced alternatives on like-for-like specification, quantities, currency, delivery, commercial terms and approved criteria. A cheaper headline price is not necessarily the cheapest compliant offer. Do not create a retrospective criterion or infer missing supplier terms.
4. For amendments, link the original, superseding revision, changed lines and incremental quantities or value. Determine whether criteria require reapproval and which revision covers the item. Do not apply original authorization to additional scope.
5. For fulfillment, match delivery/source receipt to order, item and quantity. Distinguish actual delivery from ERP display date. Compare receipt/invoice/order UOM only if conversion is verified. Separate unmatched, partial, reversed and canceled cases; an ERP receipt is not by itself proof of physical delivery or delayed posting.
6. For every test use only the relevant source and cite its locator. Retain supporting and contradictory evidence. Quantify only comparable, supported amounts and label the measurement basis.
7. Assign one test outcome: **supported pass**, **observed exception**, **not verifiable**, or **not applicable**. Record the fact, reason, evidence IDs and boundary. A single missing document is not automatically evidence of wrongdoing; if retention itself is a verified criterion, a documented recordkeeping gap can be tested separately.

## Workpaper
| Test ID | Case key | Criteria ID | Procedure | Evidence/locators | Actual fact | Outcome | Amount basis | Missing or contrary evidence |
|---|---|---|---|---|---|---|---|---|

## Guardrails
No unsupported intent, fraud, overpayment, loss, root cause or universal conclusion. Keep first-pass testing separate from later management clarification and maintain changes in a review log. If testing is closed, summarize only the existing pack and disclose limitations.

## Exit condition
Every outcome can be traced to exact evidence and criteria, and uncertainty is explicit. A human approves the workpaper before consolidation.
