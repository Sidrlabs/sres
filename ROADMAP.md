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

## Parallel scientific and engineering tracks

ARM has its own research outputs and acceptance criteria within the shared stages, not a separate repository or a dependency requiring completion of every pilot project.

- R0/R1: prior-art comparison and authorized project evidence; identify gaps without presupposing novelty.
- R2/R3: specify candidate mechanisms and distinguish theoretical claims from empirical hypotheses. Register proposed tests and adverse cases.
- A0/A1/A2: implement only reviewed scope; experimental implementations may test conjectures without implying acceptance.
- V0/V1: evaluate against relevant baselines, compare methods separately from implementation effects, seek replication and generalization on external tasks. Reject, narrow or revise unsupported hypotheses.
- Research findings can be reviewed and reported independently of the engineering release. Any promotion into normative methodology requires a versioned, owner-approved decision; an experiment must not change its own evaluation criteria mid-run.

## ASA parallel research track
ASA is an owner-approved research direction, with a candidate charter and an independent first external case. Its initial evidence gathering may proceed while R0 remains under review. It does not close, replace or amend R0 findings. The [ASA roadmap](research/asa/ROADMAP.md) defines evidence gates; [CS001](case-studies/CS001-rocq-skills/PLAN.md) is its first bounded case. Findings inform ARM and Engineering as proposals, not automatic normative changes. No production SRES assurance skill before A2 approval.

## Proposed follow-up to CS001

The [Rocq dependency analysis proposal](research/asa/ROCQ_ANALYSIS_PROPOSAL.md)
links the Rocq Skills case to a proposed standalone Rocq analyser in
SRES Engineering and a later transfer test under ARM and ASA. The
proposal defines the initial scope and the decisions required before
each pilot can start.

## Stage decisions

R0 and authorized R1 evidence collection may overlap; R2 acceptance requires both. Subsequent stages may iterate when evidence warrants revision. No gate is passed by document existence alone. Owner accepts each gate after reviewer findings are resolved or explicitly waived with rationale. v0.1 denotes a first usable methodology prototype, not a scientifically validated standard.
