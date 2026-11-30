# R0 — External research landscape

Status: task specification; not executed. Start after owner accepts bootstrap baseline.

## Objective
Establish what is already known, implemented and evaluated in AI-assisted scientific research and scientific engineering; identify defensible requirements and gaps, not an assumed novelty claim. In addition to skill packages, investigate methods of inquiry themselves under the [ARM charter](../arm/CHARTER.md).

## Research streams
1. Scientific methodology: hypothesis testing, falsification, scientific inference, reproducibility, research integrity, design science and systematic evidence synthesis.
2. Agent skills and interoperability: current Agent Skills specification and official documentation of Codex, Claude Code and other relevant hosts; inspect actual package contents and limitations.
3. Scientific agents: literature review, hypothesis generation, mathematical discovery, scientific software, autonomous experiments, critiques and replication. Include negative findings and limitations.
4. Formal methods and engineering: specification, proof assistants (Rocq, Lean and relevant alternatives), refinement, traceability, verification and validation, assurance cases.
5. Evaluation: agent baselines, cost and time, calibration, citation correctness, proof validity, reproducibility, independent review, held-out tasks, contamination and benchmark gaming.

6. ARM prior art: compare candidate mechanisms with philosophy of science, computational discovery, automated reasoning, multi-agent debate and collaboration, distributed cognition, belief revision, provenance and truth maintenance, adaptive experimental design, meta-learning, metascience and research on scientific workflows. Search across terminology, not just the ARM working name. Include human and non-agent methods as relevant comparators.

## Starting leads (unverified here)
The Agentic Researcher; Scientific Agent Skills (K-Dense); AI Research SKILLs (Orchestra Research); Rocq Skills; AI Scientist; Agent Laboratory. These are leads, not endorsements or established capabilities. Resolve canonical sources and repository identities, pin revisions, record licensing, inspect representative files and evaluation evidence. Add or exclude projects transparently.

## Method
Record search sources, exact queries, dates, eligibility and selection rules, screening decisions and limits. Prefer primary papers, standards and repositories. Distinguish peer-reviewed, preprint, documentation, code and marketing claims. Compare what each system claims, implements and actually demonstrates; absence of evidence is not evidence of absence. For every candidate, record stable locator, revision, scope, license, verified capabilities, limitations and evidence strength. Do not execute third-party code merely to inspect it; use an isolated authorized environment for any experiments.

## Deliverables
- SEARCH_PROTOCOL.md: queries, selection criteria, coverage and deviations.
- SOURCE_REGISTER.md: source IDs, links, dates, revisions, license, evidence locators.
- LANDSCAPE.md: concise synthesis and taxonomy.
- COMPARISON.md: source-linked comparative matrix with unknown/not applicable explicitly marked.
- GAP_ANALYSIS.md: prior art, candidate gaps, alternative interpretations and falsifiable hypotheses.
- REQUIREMENTS_CANDIDATES.md: proposed SRES requirements with evidence links, priority and uncertainty; no final architectural decisions.
- REVIEW_REQUEST.md: key claims, objections, missing evidence and checks for a separate reviewer.

- ARM_PRIOR_ART.md: per candidate method (ARM-H01–H07), identify closest mechanisms, source-backed overlaps and differences, unresolved equivalences, evidence and plausible tests. Use labels such as known, adaptation, possible new combination, unresolved; do not assert novelty without a defensible comparison. Include relevant alternatives even if they undermine the proposed direction.
- ARM_RESEARCH_CANDIDATES.md: propose prioritized method hypotheses, mechanisms, predictions, failure criteria, competing explanations, evaluation designs and resource/feasibility limits. Explicitly retain, revise, defer or drop each initial candidate with rationale. These are proposals, not approved experimental protocols.

## Gate R0
All substantive claims traceable; comparison separates advertised and observed features; search limitations explicit; serious counterevidence addressed; no unsubstantiated uniqueness claim; review-ready PR with source register and no unauthorized disclosure. ARM coverage must include the closest identified prior art, negative evidence and distinguish algorithmic, methodological, integrative and empirical contributions. No requirement to find a novel method. Independent reviewer and owner determine closure. Do not start R2 or production skills, and do not silently mark R0 accepted.

## Agent handoff
Read the bootstrap documents and ARM charter, create branch research/r0-landscape from the accepted baseline, perform the above research, save deliverables in research/R0/, update only relevant references/decisions with proposals, open PR and report commit SHA, verified findings, limitations, open questions and requested review. No merge without owner approval.
