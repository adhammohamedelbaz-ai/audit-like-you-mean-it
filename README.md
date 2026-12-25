# Audit Like You Mean It.

## Don't Know How to Audit Procurement? Start Here.

**A hands-on, evidence-first toolkit for internal auditors.**
From a blank engagement to a defensible report, without letting AI do your professional judgment for you.

> **v0.1 — early public preview.** All examples and policies in this pack are fictional. Licensed under the MIT License; see [LICENSE](LICENSE). This is an independent educational resource, not an official certification product, legal interpretation, audit opinion, or replacement for approved procedures.

### Why this project exists

An AI can generate an audit program in seconds. That doesn't mean it understands how the business works, that its population is complete, or that it can prove an exception. This toolkit gives auditors a repeatable workflow for asking better questions, connecting each conclusion to evidence, and making recommendations management can actually implement.

The first pack is **Procurement Audit**. The design is reusable across industries, tools, and levels of experience. It can work manually as a checklist, or with an Agent Skills-compatible client.

### The six skills

| Stage | Skill | What you actually get |
|---|---|---|
| 01 | [Scope and understand](skills/scope-procurement/SKILL.md) | Engagement boundaries, process map, risk hypotheses, testable criteria |
| 02 | [Validate and sample](skills/validate-procurement-data/SKILL.md) | Population reconciliation, data-quality exceptions, risk-based sample plan |
| 03 | [Test transactions](skills/test-procurement-controls/SKILL.md) | Traceable workpapers for approval, award, delivery, amendments and quantity |
| 04 | [Challenge evidence](skills/challenge-audit-evidence/SKILL.md) | Independent first judgment, contrary evidence, uncertainty and evidence limits |
| 05 | [Consolidate findings](skills/consolidate-audit-findings/SKILL.md) | Unique case register, issue grouping, overlap and amount checks |
| 06 | [Write and follow up](skills/write-audit-findings/SKILL.md) | Business-first narrative, practical action steps, follow-up and presentation storyboard |

The skills can be used individually. Begin at the earliest uncompleted stage, not automatically at Stage 01. A human approves each handoff; a new chat does not silently overwrite an earlier decision.

### Quick start

1. Read the relevant skill’s `SKILL.md`. Use the [fictional library case](examples/library-procurement/case.md) and [transaction CSV](examples/library-procurement/transactions.csv) for a dry run before using approved real data.
2. Supply scope, the applicable criteria, the actual source version and your explicit task. If your client supports Agent Skills, follow its installation instructions and keep each skill folder intact. Otherwise, use the Markdown manually in your preferred AI or as a human checklist.
3. Ask for a structured draft and source-linked evidence, not a final audit opinion. Retain the earlier workpaper IDs and review status.
4. Independently check the results. Compare with the [expected judgment](examples/library-procurement/answer-key.md) only after you complete your first review.
5. Only move to the next stage when the reviewer explicitly accepts the handoff or records a bounded limitation. The auditor owns the report.

Example starter request (fictional exercise):

> Apply validate-procurement-data to the supplied transactions and case. Reconcile raw to active-current populations, identify excluded and unresolved rows, propose a targeted sample, and stop for my review before testing.

### Evidence over confidence

- **Actual criteria first.** Use the applicable approved policy, delegation, contract or other verified criteria. Good practice is not automatically a requirement.
- **Clear source anchors.** Use file/version, page, row, transaction and extract ID. No document or clause may be invented.
- **Evidence gaps are not proof of misconduct.** Label facts, inferences and unknowns separately.
- **Do not overstate money.** Transaction value, difference, exposure, potential loss and confirmed loss are different quantities.
- **Understand before automating.** Validate joins, units, dates and revisions; an attractive chart is not a substitute for reliable data.
- **Respect scope and authorization.** Never connect systems, request real evidence from other people, publish findings or change records without explicit authority. Use approved environments and data handling rules.
- **Human control.** Do not assign management acceptance, owners, due dates, risk ratings or implementation status unless agreed and evidenced.

### What a handoff looks like

```text
ENGAGEMENT: [ID / objective / period / exclusions]
CRITERIA: [approved document, version, section; gaps]
POPULATION: [source, grain, reconciliation; limitations]
EVIDENCE: [case ID, source anchors, confirmed fact, unknown]
DECISIONS: [review status, agreed wording, unresolved issue]
NEXT: [one specific stage or test; no implied approval]
```

### Try the lab

- [Case and evidence](examples/library-procurement/case.md)
- [Transactions](examples/library-procurement/transactions.csv)
- [Expected judgment and reconciliation](examples/library-procurement/answer-key.md)
- [Adversarial evaluation cases](tests/evaluation.md)
- `python3 tests/check_pack.py` checks structure, reference paths and deterministic demo calculations. It **does not** test an LLM or certify the toolkit.

### Background reading and release status

See [Sources and boundaries](SOURCES.md) for primary public references and what they do not establish. This release passes deterministic fixture and structure checks. Live client compatibility and model evaluation still require independent validation; contributions and reproducible results are welcome.

Not affiliated with any professional body, AI provider, or employer. The examples are original fictional learning materials. The actual auditor must verify the applicable standards and criteria for their engagement.

**The goal is not to automate judgment. It is to make judgment harder to fake.**
