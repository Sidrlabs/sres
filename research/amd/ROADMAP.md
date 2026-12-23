# AMD — research roadmap

Status: proposed local gates, not calendar commitments. Each gate requires independent review and owner acceptance. No experiment is authorized by this file.

| Gate | Objective | Exit evidence |
|---|---|---|
| AMD0 | Prior art and problem taxonomy | Pinned source register, comparison, gap analysis, candidate benchmark families, risks, independent review |
| AMD1 | Mathematical discovery model | Precise episode/claim semantics, operational hypotheses, rival explanations, benchmark and measurement design |
| AMD2 | Calibration and validation | Frozen benign tasks with known results, proof/semantic checks, matched baselines, contamination and cost report |
| AMD3 | Discovery system experiments | Authorized versioned experimental workflow, held-out task results, ablations, negative evidence and reproducibility |
| AMD4 | Bounded open-ended discovery | Candidate results with exact statements, proof or refutation, novelty comparison, independent mathematical assessment |
| AMD5 | Replication and synthesis | Independent reproduction where feasible, scope limits, scientific conclusions, decision on engineering transfer |

AMD0/AMD1 are research design; AMD2–AMD4 require explicit execution scope and budget. AMD4 is not contingent on claiming a breakthrough. Null results, counterexamples and confirmed rediscoveries are valuable when correctly labelled. Mathematical findings and claims about agent efficacy have separate review tracks. No gate closes another SRES track.

## Intended artefacts

Within research/amd/: charter, local stage briefs, source register and synthesis, hypothesis register and decisions. Use shared benchmarks/, experiments/, verification/, references/ and case-studies/ only after authorization and with track-specific IDs, versions and provenance. Keep validation data and exploratory traces separate. Any future skill or discovery engine is an Engineering decision, not an automatic milestone.

## Resources and open decisions

Start with documentary review; propose explicit caps on model calls/tokens, wall time, tool compute, human review and repetitions before execution. Toolchain, models, baseline tasks, metrics and sample sizes remain open. Prefer existing tools over implementation unless a testable need is demonstrated. Review confidentiality, licensing, dual-use concerns and disclosure boundaries before selecting new tasks.
