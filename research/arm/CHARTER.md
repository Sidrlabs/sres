# Agentic Research Methodology (ARM) — research charter

Status: owner-approved research direction; proposed charter and unvalidated candidate hypotheses. ARM is a working name within SRES, not a claim of priority or disciplinary independence.

## Scientific objective

Develop, formalise and experimentally validate methods of scientific inquiry in agentic intelligent systems. Study how human-agent and multi-agent configurations acquire, represent, challenge, revise and transfer scientific knowledge. A method is a specified, repeatable intervention or procedure; a skill is a deployable implementation, not evidence that the method works.

## Scope and unit of analysis

A research episode comprises a question, initial evidence and assumptions, resources, actors and tools, method version, actions, intermediate artefacts, outcomes and reviews. The unit of comparison may be an episode, task or defined method step; choose and justify the unit before evaluation. Include mathematical, empirical and engineering inquiries while keeping their correctness criteria distinct. No claims about consciousness, universal epistemology or guaranteed truth follow from this programme.

## Initial candidate hypotheses

All are candidates for R0 prior-art review, not original discoveries. Comparators below are illustrative and must be refined in R2; a negative or null outcome is admissible.

| ID | Candidate mechanism | Testable prediction | Comparator / possible failure |
|---|---|---|---|
| ARM-H01 | Recursive methodological research: versioned outer-loop evaluation of the research method | Method revisions improve performance on unseen tasks without reducing integrity | Fixed method under matched total resources; reject or narrow if gains disappear on held-out tests or integrity worsens |
| ARM-H02 | Distributed inquiry: separate investigators construct alternatives before evidence sharing and adjudication | More valid error detections or independently supported hypotheses per resource unit | Single agent and ordinary multi-agent debate; shared bias, redundant work or correlated errors may eliminate gains |
| ARM-H03 | Epistemic architecture: typed claim-evidence-assumption-refutation graph with dependency-aware revision | Fewer unsupported or stale dependent claims after evidence updates | Flat notes and standard provenance/argument graph methods; overhead or incomplete graph may negate gains |
| ARM-H04 | Competitive theory evolution: retain rival explanatory models and select discriminating tests | Better discrimination and fewer premature closures | Sequential single-hypothesis and existing competing-hypothesis methods; selection bias or combinatorial growth may dominate |
| ARM-H05 | Formally governed inquiry: check explicit methodological invariants on artefacts and transitions | Fewer detectable protocol violations and invalid inference dependencies | Checklist or review-only workflow; formal compliance may not improve substantive scientific correctness |
| ARM-H06 | Cross-domain structural transfer: map relations and invariants with explicit mismatch checks | More valid transferable hypotheses without increased false analogies | Ordinary analogy/retrieval and established transfer methods; spurious mappings may outweigh benefits |
| ARM-H07 | Adaptive method selection: choose a research procedure based on task features and uncertainty | Improved task-appropriate outcomes relative to a fixed method or standard router | Fixed and learned selection baselines; selection overhead, leakage or unstable policies may erase benefit |

R0 must seek relevant prior art for each mechanism and may retain, reformulate, combine or discard candidates. R2 must define actual interventions, outcome measures, adverse cases, success/failure thresholds and feasible tests before confirmatory work. No obligation to demonstrate positive or novel results.

## Evidence and validation

- Separate conceptual contribution, formal result, empirical result and engineering capability. Record which is claimed.
- Specify baseline, resource allocation (model calls/tokens, tools, human effort and runtime where relevant), task sampling, seeds/repetitions where meaningful, independent review and uncertainty.
- Use task-appropriate outcomes: valid proof or verified specification where applicable; independently checked factual claims, experimental validity, calibration, reproducibility, error detection and cost. Do not aggregate incompatible scientific outcomes without justification.
- Compare components and complete workflows where feasible; distinguish extra compute, model choice, reviewer expertise, prompt changes and tools from the effect of the method.
- Pilot on authorized internal projects; reserve independent external tasks for generalization. Prevent training/test leakage where practicable and report residual contamination risk. Preserve null and adverse results.
- Prevent self-confirmation: an adapting method may propose improvements but cannot unilaterally approve them, redefine success or access protected held-out answers. Use versioned protocols, separate review and owner acceptance.
- A theoretical argument, verified formal property or empirical improvement supports only its stated scope. Novelty requires a documented comparison to closest prior art; efficacy requires relevant evidence; neither implies the other.

## Programme outputs and gates

R0: prior-art matrix and research candidates. R1: authorized evidence from internal projects, including failures and transfer limits. R2: accepted research questions and operational hypotheses. R3: precise models, assumptions, formal obligations and testable predictions where appropriate. A0–A2: traceable research implementations and skills. V0: controlled evaluations. V1: independent review, held-out testing and replication where feasible.

Use shared SRES governance, references, benchmarks and experiments. Maintain method IDs and versions linking proposals, implementations, evidence and review decisions. Research conclusions can be reported separately from release maturity. No candidate becomes a normative requirement merely by being implemented.

## Boundaries and open questions

Final terminology, formalism, metrics, resources, sample sizes, benchmark datasets and division of modules remain open. R0/R1 inform these decisions. No separate repository is required at inception. Scope expansion requires review; research in SRES should not block ongoing pilot development merely to await completion.
