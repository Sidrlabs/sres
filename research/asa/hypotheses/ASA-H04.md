# ASA-H04 — Functional balance of exploratory diversity and assurance

- Version: 0.1 (2026-12-20)
- Type: empirical hypothesis with a proposed analytical model
- Scientific status: proposed
- Parent hypothesis: [ASA-H00](ASA-H00.md) (unifying research hypothesis; this record retains independent evaluation)
- Governance status: registered for owner and reviewer consideration; execution not authorized
- Origin: owner question on counterbalancing determinacy with uncertainty; AI-assisted formulation
- Dependencies: [ASA-H01](ASA-H01.md), [ASA-H03](ASA-H03.md), [shared definitions](README.md), S01/S04/S08 in [sources](SOURCES.md); ARM-H02/H04/H07, ACH-H1/H3
- Evidence: prior-art motivation only; no confirmed optimum or universal law

## Hypothesis

On a declared class of nontrivial research or adaptive tasks with resource constraints and imperfect information, preserving structured diversity of candidate hypotheses/actions while enforcing stable acceptance and action constraints can improve the frontier of independently validated discovery or correct completion versus rigid under-exploration and unconstrained generation. The useful amount of diversity and strength of constraint are task-, risk-, information- and budget-dependent.

The proposal concerns functional complementarity between exploration and regulation, not a conservation law of entropy, a universal equal ratio between uncertainty and determinism, or a requirement for random behavior in every deterministic system. Exhaustive deterministic search can generate diversity; randomness need not improve it.

## Candidate model

For fixed task population D, budget b, independently fixed evaluator V and admissible architectures, distinguish a policy parameter d governing exploratory diversity (e.g. number of distinct hypotheses from a declared equivalence relation), and c describing coverage/strength/cost of constraints against a fixed safety contract. Evaluate a vector of outcomes:

- correct, independently accepted completion within b;
- number of independently supported nonredundant findings and false discoveries;
- unsafe transition or false acceptance probability, including tails;
- total resource consumption, time and human effort.

Study Pareto tradeoffs or a constrained optimization (maximize valid yield subject to safety and budget bounds). Define a nonzero completion floor and the unit of diversity before testing. No scalar entropy-to-correctness exchange rate is assumed.

Ashby's law of requisite variety motivates a regulator capable of distinguishing and handling relevant disturbances. It does not prescribe adding stochastic noise, and diverse deterministic responses may suffice. A comparison with existing exploration/exploitation, robust control, adaptive experimentation and constrained search is required at ASA2 before claiming novelty.

## Proposed validation

Predeclare a benign task population stratified by ambiguity, novelty of input and observability; use known-answer calibration and held-out tasks with independent adjudication. Compare deterministic/ordinary search and controlled diverse search at matched budgets, crossed with ordinary review, unconstrained generation and enforced assurance. Include an existing adaptive or constrained search baseline. Vary exploration and constraint as separate factors, avoiding the confound of more compute or additional external evidence. Candidate diversity is measured semantically with predefined equivalence rules, not token variation alone. Measure valid yield, correct completion, false acceptance, guard overhead and refusals, tail failures and recovery cost. Freeze risk/utility margins and all thresholds before a confirmatory round.

## Disconfirmation and limits

A fixed deterministic policy might dominate because a task is exactly solvable, or diversity may simply create redundant noise. An unconstrained but inherently safe search may perform better in its task class. Enforcement overhead can erase benefits; greater constraint strength need not be monotonic in final quality. The hypothesis is not supported if the predicted frontier improvement disappears under matched costs or if valid yield increases at the expense of a predeclared safety or completion constraint. Report null/adverse outcomes and narrow scope.

An architectural principle requiring stable invariants for a specified task is different from an ontological claim of a natural equilibrium between order and disorder. The broader physical claim remains unestablished; it must not be used as a premise or proof of the proposed balance.
