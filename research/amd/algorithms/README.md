# AMD — Algorithm Research and Discovery (ALG)

Status: owner-directed subprogramme of AMD (2026-12-15); proposed scope and gates, no execution authorization.

## Mission

Study existing algorithms, explain their mathematical structure and limitations, improve algorithms, and discover new algorithms for well-defined mathematical and computational problems. Treat algorithms, correctness proofs, complexity bounds and evidence of the discovery method as distinct research outputs.

## Research streams

- ALG-S1 — Analysis: formal specification, assumptions, correctness, termination, cost models, asymptotic bounds and known limitations.
- ALG-S2 — Improvement: establish meaningful baselines, investigate improvements on benign problems, and distinguish better bounds from better constant factors or implementation effects.
- ALG-S3 — Discovery: derive and validate new constructions and algorithms on approved benign tasks; preserve failed conjectures and counterexamples.
- ALG-S4 — Computational complexity: study complexity classes, reductions, computation models, and open foundational questions without assuming a preferred answer.

## Research discipline

Use the AMD charter and shared SRES governance. For each approved algorithmic task record the problem, input encoding, specification, computational model, assumptions, correctness and termination obligations, worst-case/expected/resource bounds as applicable, comparison to prior art and independent review. A timing experiment is not a complexity proof. A verified implementation is not necessarily an optimal or novel algorithm. Formal tools are selected according to the task.

## Initial agenda

See [PROBLEMS.md](PROBLEMS.md) for the first two owner-prioritized foundational questions and a calibration task. See [ALG0/BRIEF.md](ALG0/BRIEF.md) for the proposed initial documentary stage. Registration of an open problem does not authorize an operational search, implementation, experiment or publication. Potentially security-sensitive research is confined here to non-operational mathematical context and responsible risk assessment; no cryptographic key recovery, attack tooling, or real-system testing.

## Integration

ALG is a subprogramme, not a replacement for AMD, ARM, ASA, ACR, ATE or Engineering. ALG0 is a proposed component of AMD0; subsequent algorithmic work remains subject to AMD gates, separate resource approval and independent review. No claim of a solution or novelty is made.
