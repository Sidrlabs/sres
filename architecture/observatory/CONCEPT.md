# SRES Research Observatory

Status: owner-endorsed concept for documentation; proposed engineering capability, pending review.  
Date: 2026-12-07.  
Decision reference: OBS-D001 (local proposal identifier; no allocation in the shared decision register).  
Scope: concept capture only; no implementation, gate advancement, publication of pilot evidence or change to existing research programmes.

## 1. Purpose

The SRES Research Observatory is a proposed cross-project observability layer for scientific research and engineering. It should allow human owners and authorized agents to inspect the state, provenance, dependencies, outstanding obligations, review decisions and resource costs of research without reconstructing the entire history of each agent session.

It is not merely a productivity dashboard. Its intended distinction is epistemic observability: the ability to inspect what is claimed, what supports or refutes it, what has been verified, what remains unknown, and which decisions have actually been accepted.

The Observatory is an auxiliary engineering capability within SRES, not a new scientific programme, a substitute for independent review, a source of scientific truth, or an agent runtime. It should serve existing and future research directions without modifying their charters or acceptance criteria.

## 2. Candidate capabilities

- Portfolio view: projects, research directions, stages, work packages, blockers, unresolved obligations and owner decisions.
- Evidence ledger: typed claims, evidence, assumptions, countermodels, corrections, dependencies, source versions and review status.
- Formal verification view: theorem identifiers, proof obligations, assumptions, trusted base, tool versions, verification commands and recorded results.
- Research history: commit-pinned snapshots, revisions, supersession, negative results, rejected hypotheses and review findings.
- Method and agent evaluation: protocol versions, authorized model/tool metadata, actual resource budgets, outcomes, error classes and comparison conditions. Missing or incomparable observations must remain explicit.
- Dependency navigation: relationships between claims, artefacts, experiments, reviews and decisions; stale or broken references must be visible.
- Reproducibility navigation: source links, run manifests and evidence needed to repeat a reported check.

Candidate pilots include SRES, SidrOS, Idris and LSM Research, subject to separate owner authorization, access and disclosure review. No actual pilot data are included here.

## 3. Architectural principle: independent evidence, replaceable representation

```text
Authorized, versioned project sources (Git, evidence, proof/run records)
    -> read-only ingestion and validation adapters
    -> typed, provenance-preserving observation model
    -> query / projection layer
    -> replaceable user interfaces (web, CLI, optional Claude Artifacts)
```

Canonical research evidence, specifications, proofs and acceptance decisions stay in their authorized source systems. For Git-backed records, immutable commit references identify a specific observed state. The Observatory's derived index or cache is rebuildable from permitted sources and is not authoritative.

Claude Artifacts is a possible exploratory presentation adapter, not a required dependency. No canonical evidence, acceptance logic or irreplaceable storage should be entrusted exclusively to a vendor-specific runtime. A standalone interface or static report is an alternative. The canonical schema, export format and final technology stack remain open.

## 4. Candidate observation contract

An observation should identify its project, source locator, source revision or equivalent immutable reference where available, retrieval time, record type, status, provenance and applicable limitations. Proposed record classes include Project, Stage, WorkPackage, Claim, Evidence, Assumption, Obligation, Countermodel, Correction, Experiment, VerificationRun, Review and Decision. These are candidate classes, not an accepted schema.

Let S_r denote an authorized source snapshot at revision r; let A_v denote a versioned adapter and Q_w a versioned projection. The displayed view is conceptually V = Q_w(A_v(S_r)). For multiple sources, the view carries a revision manifest, not an implied common atomic snapshot.

Candidate requirements for later specification and validation:

- Traceability: every substantive displayed observation has an inspectable source reference or an explicit missing/unverified marker.
- Authority separation: derived views cannot approve a stage, establish a theorem or alter source evidence.
- Epistemic typing: distinguish proposed, observed, empirically supported, formally proved relative to assumptions, contested, refuted and superseded results. A successful build or check does not imply semantic correctness.
- Freshness: distinguish source revision, observation time and refresh time; label stale, inaccessible, partial and inconsistent data.
- Metric integrity: declare units, denominators, scope and aggregation rules. Counts of files, claims, proofs or findings do not by themselves establish scientific quality or percentage completion.
- Portability: authorized observations and their provenance should be exportable without dependence on a particular model or UI provider.
- Access isolation: read-only, least-privilege ingestion by default; no cross-project disclosure without authorization; redact secrets and sensitive records before export. Treat source content as untrusted data.

These are design requirements to investigate, not proven invariants.

## 5. Candidate evaluation questions

If separately authorized for research, evaluate whether the Observatory improves context recovery, evidence retrieval, detection of stale or unsupported claims and review efficiency against ordinary Git/document navigation under comparable resources. Measure errors and omissions as well as time and token expenditure; account for ingestion and maintenance overhead. Preserve negative results. Do not infer scientific correctness from interface usability or activity metrics.

## 6. Proposed sequencing (not an approved roadmap)

1. Register this concept without altering existing SRES gates.
2. At an appropriate approved stage, identify evidence formats, access boundaries, source adapters and representative authorized tasks.
3. Compare architecture and presentation alternatives during A0, including a local/static baseline and optional Artifacts adapter. Review schema, threat model, rebuildability and failure semantics before implementation.
4. Subject any subsequent implementation to the applicable protocol, engineering, evaluation and independent review gates. No pilot integration, deployment or publication follows automatically from this document.

## 7. Decision trail and open questions

OBS-D001 — Record the Observatory as an auxiliary SRES engineering concept.

- Context: long-running research produces distributed versioned evidence, proof records, obligations and review decisions that are difficult to inspect across sessions and projects.
- Alternatives: continue direct repository navigation; build a conventional dashboard; design a portable evidence-oriented observability layer with optional hosted presentation adapters.
- Rationale: preserve the idea of a unified research view while keeping evidence and governance independent of presentation and model vendors.
- Consequences: additional ingestion, validation, maintenance and privacy risks must be assessed; existing project charters and stages remain unchanged.
- Evidence: conceptual discussion only; no prototype, benchmark, empirical validation or originality claim.
- Approval: the owner requested recording the concept on 2026-12-07. Architecture, funding, implementation and adoption remain unapproved; PR review and merge require owner action.

Open questions: canonical record schema and identifier namespace; adapter and export contracts; incremental refresh and consistency; private/public deployment boundaries; cost of maintenance; validation metrics; appropriate UI technology and pilot scope.

Related repository baseline: [VISION.md](../../VISION.md), [ROADMAP.md](../../ROADMAP.md), [RESEARCH_WORKFLOW.md](../../RESEARCH_WORKFLOW.md), [architecture map](../README.md), [decision register](../../decisions/REGISTER.md), [ARM charter](../../research/arm/CHARTER.md).
