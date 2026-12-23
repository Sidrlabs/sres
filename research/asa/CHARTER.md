# Agentic Skill Assurance (ASA) — charter

Status: owner-approved direction; proposed scientific programme. ASA is a working name, not a claim of historical priority. It remains within SRES.

Source: `research/asa/CHARTER.md` at commit `7dd2a6206e44362abed7219cb4a0684980fe32eb`, entered with small edits by CON-01.6, part C. Entry changes no status. "§" and "principle" refer to [FOUNDATIONS.md](../../FOUNDATIONS.md).

## Question, problems and goals

How can defects in agent skills be found, confirmed and repaired?

FP1, FP2 and FP3. SG4 and SG5 (D-043).

## Mission and object
Develop, formalise and evaluate reproducible methods for detecting, classifying, confirming and repairing defects in agent skills, internal and external. Study a skill as a versioned socio-technical artefact: instructions and metadata, scripts, tools, dependencies, host policies, agent interpretation and execution traces. An author intention is not a specification unless supported by evidence.

## Candidate assurance layers
1. Intent and declared guarantees: identify scope and ambiguity.
2. Instruction semantics and activation: applicability, contradictions, omission, discovery and precedence.
3. Implementation: deterministic code, inputs, errors, dependencies and trust boundaries.
4. Interpretation and execution: model/host/version-dependent behavior and tool invocation, with stochastic variation.
5. Outcomes and composition: independently measured results, side effects, cross-skill conflicts, resource and policy constraints.
6. Repair and lifecycle: regression evidence, disclosure, maintainer feedback, version drift and re-audit.

## Research questions
ASA-Q01: Which methods reveal discrepancies between declared guarantees and independently observable behavior?
ASA-Q02: Which guarantees are deterministic, conditional, probabilistic, or unobservable in a given environment? What can be formally proved relative to a precise contract and trusted base?
ASA-Q03: Which properties transfer across models, hosts and versions? Under what assumptions do they compose?
ASA-Q04: Can a reproducible audit-and-repair protocol improve detection and repair precision, cost and residual defect rate over established software review and agent testing?
ASA-Q05: How should uncertain findings, false accusations, incomplete tests and undisclosed failures be represented and propagated?

## Candidate methods
Contract extraction with ambiguity register; layered claim-to-witness traceability; static analysis and metamorphic/differential tests; controlled behavioral evaluation; adversarial counterexamples; repair contract and regression suite; independent re-evaluation; longitudinal re-audit. Compare with software verification, testing, prompt/program analysis, AI evaluations, agent safety and assurance cases. Do not infer novelty from names or combination alone.

## Evidence and evaluation
Use explicit target population, sampled versions, coverage denominator and independently adjudicated ground truth where feasible. Distinguish observed code facts, reproduced failure, inferred risk, maintainer-confirmed defect and verified repair. Record false positives and negatives, severity, effort and limits; missing evidence is unknown, not pass. For stochastic claims use repeated isolated trials and matched controls with uncertainty. Seeded cases complement real cases; external tasks and independent reviewers limit overfitting. A single case cannot establish general validity. Do not reward defect count alone.

## Special rules

1. Pin the skill, host, model, tools and environment; reconstruct promised and enforced contracts separately.
2. Register suspected defects with scope, evidence, alternative interpretations and expected/observed behavior.
3. Use static analysis, controlled reproduction and independent checks as distinct evidence classes. A clean static audit is not a proof of behavioral correctness.
4. Test repair against the accepted contract and adverse cases, including false alarms, regressions and unavailable tools.
5. Distinguish code defects, documented limitations, instruction ambiguities, host integration defects and stochastic behavioral failures.
6. Preserve negative findings and do not claim security impact or priority without evidence.
7. Record disclosure restrictions and separate independent review from public contribution. Follow case-specific authorization and responsible disclosure; no upstream write, fork, issue or PR until the owner approves publication after independent review.
8. New studies follow the [light order](../../RESEARCH_WORKFLOW.md#2-a-study). A study that needs more stages sets them in its `PLAN.md`. Case plans define specific gates. The seven stages of CS001 ended with it (D-046, item 3).

## Governance
Audit only authorized/public artefacts within scope; read first, execute only reviewed code in isolated least-privilege environments, no secrets or unrelated data. Do not publish sensitive findings without disclosure review and owner approval. Follow upstream policies and licenses, report honestly, and minimize patch scope. Do not merge upstream. Separate author, reviewer and acceptance roles. An independent review is not guaranteed by a different model alone.

## CS001

The first case, CS001 (Rocq Skills), is accepted and closed under D037 of its own register. Its findings are ASA-F01 to ASA-F11 in [FINDINGS.md](../FINDINGS.md). The [final report](../../case-studies/CS001-rocq-skills/FINAL_REPORT.md) is published. The rest of the record, `case-studies/CS001-rocq-skills/` at commit `de4aeaf33868dbcf3c716a4cd93e27e9f68f7c53`, is not published yet. ASA2 is a proposal and needs separate authorization.

## Lessons of CS001

Four lessons enter as hypotheses (D-046, item 4). In each case the hypothesis is that the practice makes findings more reliable. CS001 did not show this: it made no comparison with ordinary review. The norms in the last column hold by decision.

| Lesson | ASA question | Existing norm |
|---|---|---|
| State each guarantee and the route that enforces it | ASA-Q01, Q02, Q05 | principle 2 |
| Paired examples and a separately calibrated reference | ASA-Q01, Q03, Q04 | principle 4 |
| Pin evidence to exact versions; record output, exit code and completeness separately | ASA-Q02, Q03, Q05 | principle 6 |
| Independent reconstruction and a test of a rival explanation | ASA-Q04, Q05 | principles 3, 8 |

## Interfaces
AGS supplies general notions of guarantee; ASA tests them on skills (D-043).

ARM supplies evidence and research-method discipline; ASA returns candidate observations and hypotheses (especially H03/H05). Engineering implements accepted methods. ASA may propose a dedicated skill-audit pack only after generalization and applicable SRES gates. [Roadmap](ROADMAP.md).

## Registered candidate hypotheses

The fundamental hypothesis [ASA-H00](hypotheses/ASA-H00.md) unifies the proposed inquiry into the transfer and architectural compensation of information uncertainty and its system-level effects. The ASA uncertainty and system-assurance [hypotheses](hypotheses/README.md), ASA-H00 to ASA-H04, document owner-raised questions for possible ASA2 review, with cross-track boundaries and proposed falsifiers. Registration is not acceptance of a result, expansion of the charter, or authorization to execute a study. They and the [SRES hypothesis register](../hypotheses/REGISTER.md) are candidate drafts, entered unchanged from commit `7dd2a6206e44362abed7219cb4a0684980fe32eb` (SRES-D057). Where they differ from this charter or [RESEARCH_WORKFLOW.md](../../RESEARCH_WORKFLOW.md), the charter and the workflow govern. The hypothesis register describes the state of the branches on 2026-12-20.
