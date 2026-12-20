# Agentic Skill Assurance (ASA) — charter

Status: owner-approved direction; proposed scientific programme. ASA is a working name, not a claim of historical priority. It remains within SRES.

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

## Governance
Audit only authorized/public artefacts within scope; read first, execute only reviewed code in isolated least-privilege environments, no secrets or unrelated data. Do not publish sensitive findings without disclosure review and owner approval. Follow upstream policies and licenses, report honestly, and minimize patch scope. Do not merge upstream. Separate author, reviewer and acceptance roles. An independent review is not guaranteed by a different model alone.

## Interfaces
ARM supplies evidence and research-method discipline; ASA returns candidate observations and hypotheses (especially H03/H05). Engineering implements accepted methods. ASA may propose a dedicated skill-audit pack only after generalization and applicable SRES gates. [Roadmap](ROADMAP.md); [CS001](../../case-studies/CS001-rocq-skills/PLAN.md).

## Registered candidate hypotheses

The [fundamental hypothesis ASA-H00](hypotheses/ASA-H00.md) unifies the proposed inquiry into the transfer and architectural compensation of information uncertainty and its system-level effects. The [ASA uncertainty and system-assurance hypotheses](hypotheses/README.md) document owner-raised questions for possible ASA2 review, with cross-track boundaries and proposed falsifiers. Registration is not acceptance of a result, expansion of the charter, or authorization to execute a study. See the [SRES hypothesis register](../hypotheses/REGISTER.md).
