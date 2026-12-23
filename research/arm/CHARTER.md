# Agentic Research Methodology (ARM) — research charter

Status: owner-approved research direction; proposed charter and unvalidated candidate hypotheses. ARM is a working name within SRES, not a claim of priority or disciplinary independence.

Source: `research/arm/CHARTER.md` at commit `57a34c10609d252b74ae5f019c4e31d9e4b14fa2`, entered with small edits by CON-01.6, part C. Entry changes no status. "§" and "principle" refer to [FOUNDATIONS.md](../../FOUNDATIONS.md).

## Question, problems and goals

Which methods of inquiry involving agents work, where and at what cost?

FP2 and FP6, partly FP12 and FP14. SG4, SG6 and SG19 (D-043).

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

**Unaccepted inputs.** `research/R0/ARM_PRIOR_ART.md` and `research/R0/ARM_RESEARCH_CANDIDATES.md` at commit `1f6dc5088c68a14581f55e75213e2f6695b22dbe` are a map of sources as of 2026-12-01, not evidence. R0 was not independently checked or accepted. Cite the commit, open the primary source before relying on a statement, and draw no conclusion about novelty or priority from them (D-048, item 2).

## Lessons of CS001

Four lessons enter as hypotheses (D-046, item 4). In each case the hypothesis is that the practice makes findings more reliable. CS001 did not show this: it made no comparison with ordinary review. The norms in the last column hold by decision.

| Lesson | ARM hypothesis | Existing norm |
|---|---|---|
| State each guarantee and the route that enforces it | ARM-H03 | principle 2 |
| Paired examples and a separately calibrated reference | ARM-H05 | principle 4 |
| Pin evidence to exact versions; record output, exit code and completeness separately | ARM-H05 | principle 6 |
| Independent reconstruction and a test of a rival explanation | ARM-H03, ARM-H05 | principles 3, 8 |

## Evidence and validation

- Separate conceptual contribution, formal result, empirical result and engineering capability. Record which is claimed.
- Specify baseline, resource allocation (model calls/tokens, tools, human effort and runtime where relevant), task sampling, seeds/repetitions where meaningful, independent review and uncertainty.
- Use task-appropriate outcomes: valid proof or verified specification where applicable; independently checked factual claims, experimental validity, calibration, reproducibility, error detection and cost. Do not aggregate incompatible scientific outcomes without justification.
- Compare components and complete workflows where feasible; distinguish extra compute, model choice, reviewer expertise, prompt changes and tools from the effect of the method.
- Pilot on authorized internal projects; reserve independent external tasks for generalization. Prevent training/test leakage where practicable and report residual contamination risk. Preserve null and adverse results.
- Prevent self-confirmation: an adapting method may propose improvements but cannot unilaterally approve them, redefine success or access protected held-out answers. Use versioned protocols, separate review and owner acceptance.
- A theoretical argument, verified formal property or empirical improvement supports only its stated scope. Novelty requires a documented comparison to closest prior art; efficacy requires relevant evidence; neither implies the other.

## Special rules

1. Treat the method itself as a research object. Specify the intervention, comparator, task population, resource budget, predicted mechanism and failure conditions before confirmatory evaluation.
2. Keep exploratory discovery separate from confirmatory tests; preserve a frozen method version and independent evaluation criteria.
3. Use matched budgets, repeated runs and ablations when feasible, and report confounders, variation and failures.
4. Do not equate multi-agent agreement with truth or formal workflow compliance with scientific correctness. Record external validation and the limits of transfer.
5. Treat ARM candidates as unvalidated hypotheses. Do not promote a method based only on its author's examples, claim priority from terminology, or alter evaluation criteria to favor SRES. Distinguish method evidence from implementation evidence.

## Programme outputs and gates

These gates bind work towards a normative methodology or a production skill ([ROADMAP.md](../../ROADMAP.md), line 3). Other studies follow the [light order](../../RESEARCH_WORKFLOW.md#2-a-study) and do not wait for R0.

R0: prior-art matrix and research candidates. R1: authorized evidence from internal projects, including failures and transfer limits. R2: accepted research questions and operational hypotheses. R3: precise models, assumptions, formal obligations and testable predictions where appropriate. A0–A2: traceable research implementations and skills. V0: controlled evaluations. V1: independent review, held-out testing and replication where feasible.

Use shared SRES governance, references, benchmarks and experiments. Maintain method IDs and versions linking proposals, implementations, evidence and review decisions. Research conclusions can be reported separately from release maturity. No candidate becomes a normative requirement merely by being implemented.

## Boundaries and open questions

- ARM is not the whole of SRES research. Methodology in general (FP14), the theory of knowledge (FP10) and emergence (FP9) are open to other directions too (D-043).
- ASA studies agent skills and their repair. It receives evidence and research-method discipline from ARM and returns observations and hypotheses.
- HDA asks what the use of a method does to the person, ARM whether the method gives better results.
- The boundary with AMD is open.

Final terminology, formalism, metrics, resources, sample sizes, benchmark datasets and division of modules remain open. R0/R1 inform these decisions. No separate repository is required at inception. Scope expansion requires review; research in SRES should not block ongoing pilot development merely to await completion.
