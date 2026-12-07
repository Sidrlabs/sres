# Roadmap

Status: proposed. Stages are evidence gates, not calendar promises.

| Stage | Deliverable | Exit evidence |
|---|---|---|
| R0 | External landscape and methodology review (including ARM prior art) | Source register, comparative matrix, method-by-method novelty assessment, gaps, limits and independent review |
| R1 | Internal project experience audit | Authorized, commit-pinned evidence; successes, failures, transfer limits; triangulation |
| R2 | Candidate principles and ARM method hypotheses | Definitions, mechanisms, rival explanations, falsifiable claims, objections and acceptance |
| R3 | Methodology model and method-specific formalisation | Explicit artefact/state/transition semantics, assumptions, obligations, testable predictions and limits |
| A0 | Architecture | Alternatives, ADRs, portability and threat model |
| A1 | Protocols | Contracts, failure handling, worked examples and review gates |
| A2 | Skill implementation | Standard-compliant SKILL.md packages, fixtures and adapter tests |
| V0 | Experimental evaluation of methods and implementations | Predeclared benchmarks, resource-matched baselines, ablations where feasible, reproducible runs and uncertainty |
| V1 | Independent validation | Held-out tasks, replication, failure analysis and external critique |
| v1.0 | Stable release | Accepted scope, license audit, documented limitations and evidence report |

## Open programme structure

[FOUNDATIONS.md](FOUNDATIONS.md) defines scientific eligibility; it does not create an unbounded execution backlog. New directions must have a bounded charter, relationship to existing work, prior-art plan, evidence requirements, resources, risks, deliverables and owner approval. Each may define local stage identifiers and appropriate research gates consistent with shared evidence discipline. The stages below remain the original methodology/engineering baseline, not a requirement that every direction produce a skill or release. Pure scientific results may complete through appropriate independent validation and owner acceptance.

Existing tracks retain their own scopes, obligations, status and approval conditions. No direction automatically depends on, advances, or closes another. Shared infrastructure and evidence may support several directions without collapsing their validation criteria. Parallel branches must be integrated with explicit reconciliation of overlapping governance changes.

## Core guarantee research (AGS)

[Agentic Guarantee Science](research/ags/CHARTER.md) is a core parallel scientific direction. Its [local roadmap](research/ags/ROADMAP.md) covers prior art, definitions, formal models, countermodels, proof obligations, limits, optional implementation and independent validation. It may develop cross-track assurance concepts through reviewed proposals. Its designation as core neither advances a gate nor creates a mandatory dependency for other approved research. The first proposed task is [AGS-R0](research/ags/R0_BRIEF.md).

## Parallel scientific and engineering tracks

ARM has its own research outputs and acceptance criteria within the shared stages, not a separate repository or a dependency requiring completion of every pilot project.

- R0/R1: prior-art comparison and authorized project evidence; identify gaps without presupposing novelty.
- R2/R3: specify candidate mechanisms and distinguish theoretical claims from empirical hypotheses. Register proposed tests and adverse cases.
- A0/A1/A2: implement only reviewed scope; experimental implementations may test conjectures without implying acceptance.
- V0/V1: evaluate against relevant baselines, compare methods separately from implementation effects, seek replication and generalization on external tasks. Reject, narrow or revise unsupported hypotheses.
- Research findings can be reviewed and reported independently of the engineering release. Any promotion into normative methodology requires a versioned, owner-approved decision; an experiment must not change its own evaluation criteria mid-run.

R0 and authorized R1 evidence collection may overlap; R2 acceptance requires both. Subsequent stages may iterate when evidence warrants revision. No gate is passed by document existence alone. Owner accepts each gate after reviewer findings are resolved or explicitly waived with rationale. v0.1 denotes a first usable methodology prototype, not a scientifically validated standard.
