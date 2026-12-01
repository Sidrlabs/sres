# Research workflow

Status: candidate process to be evaluated by SRES itself.

1. Scope: state question, intended contribution, prior knowledge, exclusions, risks and criteria for success/failure.
2. Evidence: collect primary sources and versioned artefacts; distinguish direct inspection from secondary accounts; register inaccessible evidence.
3. Analysis: define terms, assumptions and alternatives; derive candidate claims and identify counterexamples, proof obligations or empirical tests.
4. Validation design: specify baseline, metrics, test set, resource budget and stopping rules before observations when possible. Document any deviations separately.
5. Execute: preserve commands/configuration, actual outputs, provenance and failures. Use formal methods where relevant, with assumptions and proof status explicit.
6. Review: a separate reviewer challenges the claims, coverage and inference. Author responds to objections; unresolved limitations remain visible.
7. Decide: owner accepts, revises, rejects or defers; link decision to immutable evidence. New evidence can reopen a decision.
8. Transfer: document which conclusions are generalizable and which are case-specific. Method changes are versioned, reviewed and evaluated against held-out tasks before promotion.

## Method-level research (ARM)
Treat the method itself as a research object. Specify the intervention, comparator, task population, resource budget, predicted mechanism and failure conditions before confirmatory evaluation. Keep exploratory discovery separate from confirmatory tests; preserve a frozen method version and independent evaluation criteria. Use matched budgets, repeated runs and ablations when feasible, and report confounders, variation and failures. Do not equate multi-agent agreement with truth or formal workflow compliance with scientific correctness. Record external validation and the limits of transfer.

## Skill assurance research (ASA)
Pin the skill, host, model, tools and environment; reconstruct promised and enforced contracts separately. Register suspected defects with scope, evidence, alternative interpretations and expected/observed behavior. Use static analysis, controlled reproduction and independent checks as distinct evidence classes. Test repair against the accepted contract and adverse cases, including false alarms, regressions and unavailable tools. A clean static audit is not a proof of behavioral correctness. Record disclosure restrictions and separate independent review from public contribution. The [ASA charter](research/asa/CHARTER.md) and case plans define specific gates.

## Evidence record
Each substantive claim should have an ID, exact statement, type, status, supporting/refuting evidence, assumptions, uncertainty, dependencies, author/reviewer and last revision. Suggested statuses: proposed, supported-within-scope, formally-proved-relative-to-assumptions, empirically-supported, contested, refuted, superseded. Status is not a numerical confidence score.

## Review and acceptance
Record scope, evidence inspected, objections by severity, reproducibility checks, unresolved items and verdict (accept / revise / reject / defer). A separate context or model can reduce shared errors but does not guarantee independence. Human sign-off remains necessary for stage acceptance.
