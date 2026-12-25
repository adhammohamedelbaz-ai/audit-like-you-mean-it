---
name: validate-procurement-data
description: "Validate procurement extracts, reconcile populations at the proper grain and design documented risk-based selections before audit testing. Use with purchase-order, receipt, supplier or invoice data."
---
# 02 | Validate and sample

## Inputs
Data extracts and their metadata, approved period and scope, source field definitions, criteria/test matrix. Keep the original read-only; work on copies in an approved location.

## Workflow
1. Profile each table: source, extract timestamp, coverage, record count, currency, business grain and candidate keys. Do not equate row count, order count and order-line count.
2. Check blanks, invalid types, duplicate candidates, revision status, canceled records, dates/timezones, quantity/UOM and arithmetic. Keep all flags and original row IDs. A blank approval field is unknown, not a negative confirmation.
3. Define the analytical population before aggregating values. Classify active/current, superseded, cancelled, out-of-period, duplicate and unresolved records. If two current rows conflict, quarantine the key for reconciliation instead of selecting one by guessing. Preserve separate totals for excluded and unresolved buckets.
4. Reconcile each transformation: raw count and sum → adjustments → retained count and sum, by currency. Never mix currencies without documented conversion. Do not sum header totals across order lines.
5. For each join state keys, declared cardinality, unmatched counts and duplicated matches. Check whether joining to receipts or invoices multiplies purchase-order values. Aggregate at the correct grain before linking; retain one-to-many child relationships.
6. Generate risk flags related to the agreed objectives: high value, unusual approvals, amendments, timing, missing links, selection exceptions, UOM ambiguity, repeated suppliers and other relevant criteria. Distinguish data-quality flags from control exceptions.
7. Propose an explicit risk-based sample with rationale for each selected case plus a small lower-risk comparison where appropriate. Set the size using objectives, population, resource, assurance expectations and approved methodology; do not invent a statistically representative sample. Save the selection rule, date, exclusions and seed if random selection is used.
8. Stop for audit review. If the population is unreliable, identify which conclusions remain supportable and which cannot be extrapolated.

## Output
- Population manifest and reconciliation (counts and amounts by currency and comparable grain).
- Data-quality log with row IDs, source anchors, impact on tests and disposition.
- Selection table: case key, linked rows, risk flags, rationale, test IDs, inclusion basis, and whether the sample is statistical or judgmental.
- Scope/data limitations and approved next action.

## Guardrails
Never silently delete or merge duplicates, impute missing approvals, mix versions or UOM, or extrapolate targeted results to the full population. Do not generate new evidence requests when testing has been closed unless the engagement owner expressly reopens it.

## Exit condition
A reviewer can reproduce the chosen population and sample from the recorded rules and independently verify reconciliation. Unresolved records remain visible, not hidden.
