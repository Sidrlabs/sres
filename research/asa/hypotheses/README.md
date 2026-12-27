# ASA — information uncertainty and system assurance

Status: owner-requested hypothesis registration, 2026-12-20; candidate research portfolio for ASA2 review. AI-assisted drafting; independent reviewer not assigned. No hypothesis, experiment, formalization, scope expansion or gate has been accepted by this document.

## Motivation

An agent's outputs are not merely descriptions: they can become premises for subsequent agents, executable artefacts, and commands with real effects. The motivating question is whether uncertainty in information and agent interpretation can propagate to the behavior and stability of human-made and physical systems, and what architecture is needed to control that propagation. A related question is whether exploratory diversity and justified determinacy should be balanced rather than eliminating either indiscriminately.

## Fundamental hypothesis

[ASA-H00 — Fundamental hypothesis of information uncertainty and system stability](ASA-H00.md) is the overarching scientific hypothesis of this portfolio. It connects the causal transfer of information uncertainty into digital and physical systems with architectural preservation of system invariants under declared conditions. It organizes the four constituent hypotheses without changing their scope, proof status or independent falsifiers.

## Constituent hypotheses

| ID | Candidate | Main locus |
|---|---|---|
| [ASA-H01](ASA-H01.md) | Epistemic amplification and evidence grounding | Claims and skill outcomes |
| [ASA-H02](ASA-H02.md) | Propagation of uncertainty into actions and system states | Composition and external effects |
| [ASA-H03](ASA-H03.md) | Architectural compensation and enforced assurance | Skill/tool contracts and guarded execution |
| [ASA-H04](ASA-H04.md) | Functional balance of exploration and constraint | Resource-bounded adaptive inquiry |

Each statement has its own scope, candidate formulation, falsifiers, and proposed validation. They need not all be true. In particular H02 does not entail H03 or H04 without additional premises.

## Shared distinctions

- **Shannon entropy:** uncertainty of a specified random variable under a specified probability law, not necessarily semantic error, deception, or ignorance. Output token entropy is not epistemic uncertainty.
- **Epistemic uncertainty:** uncertainty about a target claim or state, conditional on evidence and a stated belief/measurement model. A highly confident but false belief is not knowledge. Examine calibration, independent evidence and false acceptance separately.
- **Aleatoric and operational uncertainty:** declared stochastic variation, nondeterministic choices, unresolved observations and disturbances in an execution or state transition. Determinism is repeatability relative to fixed inputs/state; it is neither truth nor adequacy.
- **Physical uncertainty / stability:** variability of specified physical state variables and resilience or invariance of a specified system. Variance, constraint violations, stability in a control-theoretic sense and thermodynamic entropy are distinct quantities.
- **Thermodynamic entropy:** a physical quantity under stated physical conditions. The information-thermodynamic literature establishes links for modeled physical processes, not a universal conversion between semantic uncertainty and entropy production. No conservation or equal-and-opposite balance law is assumed.

A deterministic computation can systematically return a false value. A stochastic verifier may provide a rigorous error bound. A generator can expose previously unrecognized logical consequences without obtaining new Shannon information about an external world conditional on its complete inputs. The risk stems from a causal path from information to action and from missing, bypassable, inadequate or failed constraints—not from randomness alone.

## Interfaces and boundaries

**Related method candidate (2026-12-27).** [Verified Analogical Reasoning (VAR)](../../arm/VERIFIED-ANALOGICAL-REASONING.md) operationalizes ARM-H06. A bounded ASA application would test whether explicit structural correspondence, mismatch checks and independent validation improve transfer of defect patterns and assurance methods between skills (ASA-Q01/Q03/Q04), without treating analogy as evidence of a defect. It relates to ASA-H01/H03/H04 but is not a constituent of ASA-H00 or a new ASA hypothesis. No change of scope, status or execution authorization is implied.

ASA-Q02/Q03/Q05 and assurance layers 4–5 in the [charter](../CHARTER.md) motivate the skill-level study. The existing [ASA roadmap](../ROADMAP.md) places these as candidate ASA2 topics, not stage completion. CS001 can supply only independently accepted bounded skill-level evidence; it cannot establish any general entropy, causal or stability law. The existing U3 proposal on provenance, coverage and independent acceptance is a complementary candidate, not evidence of these hypotheses.

- ARM: epistemic dependencies, competing hypotheses and method evaluation (ARM-H02–H05, H07).
- ACR: model sensitivity and compensation; see [ACH-H1–H4 and ACH-T1](https://github.com/Sidrlabs/sres/blob/29639768f6210a8f1ace4cc795641422a6a3cfba/research/acr/FOUNDATIONS.md). Do not redefine them here.
- AGS: general trace/guarantee semantics, safety and progress; see [AGS foundations](https://github.com/Sidrlabs/sres/blob/e71e410162bc9946f7d821d4b1a375d422c855b8/research/ags/FOUNDATIONS.md). Formal extensions belong in a jointly reviewed interface, not an implicit expansion of ASA.
- ATE: tool exposure, permissions and measurement; see [ATE charter](https://github.com/Sidrlabs/sres/blob/4bb4f3a72f0dfa1cf643d3e9c0aa916eb4969102/research/ate/CHARTER.md).

These linked tracks are on separate public branches at pinned revisions; no integration or acceptance is implied. Initial work should stay at documentary prior-art and model-design level; subsequent experiments require owner authorization, independent scoring, predeclared metrics, budgets, and bounded synthetic or sandboxed systems. No high-consequence deployment or real infrastructure intervention is proposed.

See [initial source register](SOURCES.md), [programme-wide hypothesis register](../../hypotheses/REGISTER.md), and the [record template](../../hypotheses/TEMPLATE.md).
