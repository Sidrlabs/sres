# Agentic Mathematical Discovery (AMD) — research charter

Status: owner-directed research direction (2026-12-15); proposed charter, unvalidated hypotheses and unapproved execution gates. AMD is a working label, not a priority claim.

## AMD-01. Scientific objective

Investigate how agentic systems can produce genuinely new, correct and independently assessable mathematical knowledge: definitions, constructions, conjectures, counterexamples, theorems, algorithms and complexity bounds. Study the mechanisms, conditions, limits and resource costs of discovery, not merely whether an agent can reproduce an existing proof.

Two outputs must remain distinct: (A) mathematical results, assessed on their precise statements and proofs; (B) scientific evidence about the discovery system, assessed against controls and reproducible observations. A verified theorem may be known; a novel conjecture may be false. Neither establishes the other output.

## AMD-02. Relationship to SRES

AMD is a first-class proposed direction under FOUNDATIONS F03/F06. ARM studies general research methodology; AMD studies mathematical discovery as a domain and its distinctive evidence requirements. ASA studies assurance of skills, ACR architectural compensation for model limitations, ATE tooling and efficiency. AMD may reuse versioned methods, assurance results and authorized instrumentation; it does not accept, amend, block or close their gates. Engineering may translate accepted findings into tools separately. Research Observatory may host permitted evidence, but is not a prerequisite.

## AMD-03. Research objects and scope

Mathematical structure discovery, conjecture formation, counterexample generation, abstraction and generalization, lemma selection, proof construction, finite combinatorial constructions, symbolic and numerical exploration, algorithm discovery and proof of correctness/complexity, and human-agent division of intellectual work.

Start with bounded non-security mathematical tasks (finite combinatorics, graph invariants, recurrence identities, elementary algebra and verified algorithms for benign problems). Complexity-theoretic questions may be surveyed at a conceptual level; do not turn this charter into an operational effort against deployed cryptography, authentication, or real systems. Potentially dual-use results require separate risk and disclosure review before research expansion or publication. No claim about P vs NP, P vs BQP or a solution to an open problem is assumed.

The [Algorithm Research and Discovery (ALG)](algorithms/README.md) subprogramme covers algorithm analysis, improvement and discovery. Its initial [problem register](algorithms/PROBLEMS.md) records polynomial-time integer factorization and P versus BQP as priority theoretical questions, with execution boundaries defined by the ALG charter.

## AMD-04. Candidate epistemic model

A discovery episode is a tuple E = (Q, K, A, B, M, T, H, V, O), where Q is the exact question, K is the pinned prior-knowledge snapshot, A explicit assumptions, B budget, M model and method configuration, T recorded trajectory, H candidate mathematical objects, V validation evidence, and O outcomes. This is a proposed record schema, not a universal theory of discovery.

Track separate axes:
- correctness: untested / refuted / empirically supported in a stated domain / proof candidate / independently reviewed proof / kernel-checked relative to listed assumptions;
- originality: unknown / reproduced / equivalent to identified prior work / candidate new within recorded search scope;
- relevance: trivial or degenerate / meaningful within declared domain / unresolved.
Do not collapse these into a single confidence score. A finite test does not prove an unrestricted universal statement. A kernel check does not establish that the formal statement matches the intended problem.

## AMD-05. Candidate hypotheses

| ID | Hypothesis (not result) | Comparator / disconfirmation |
|---|---|---|
| AMD-H01 | Explicit competition among conjectures plus adversarial counterexamples increases valid nontrivial results per matched resource budget | Ordinary iterative single-agent inquiry; reject or narrow if gains vanish under matched budgets or correctness decreases |
| AMD-H02 | A persistent typed graph of definitions, lemmas, conjectures and refutations improves transfer and reduces repeated invalid reasoning | Flat logs or standard retrieval; measure overhead and stale dependencies |
| AMD-H03 | Independent semantic review plus formal checking reduces false acceptance compared with proof checking alone | Kernel-only and informal review comparators; measure wrong-statement acceptance and review cost |
| AMD-H04 | Structural transfer across benign mathematical domains improves discovery of useful generalizations | Retrieval and ordinary analogy; track false analogies and equivalent rediscoveries |
| AMD-H05 | A modular discovery/validation architecture reduces sensitivity to model substitution within a defined task distribution | Fixed workflow with matched models/tools; compare quality, variance and cost, not universal independence |

All hypotheses require prior-art comparison and operational refinement before confirmatory execution; no positive result is required.

## AMD-06. Discovery and validation

Separate exploration (propose, compute, refute, revise) from confirmation (freeze statement, assumptions, protocol and evidence; check independent of generation). Preserve failures and competing claims. Use proof assistants such as Rocq or Lean where justified, not as mandatory substitutes for mathematical insight. Record exact statements, definitions, dependencies, axioms/admissions, trusted base, tool versions and actual verification outputs. Review semantic adequacy, vacuity, hidden premises, boundary cases and correctness of encoding independently. For algorithmic claims on benign tasks, specify input encoding, computation model, correctness, termination, worst-case vs expected complexity and bit costs as relevant. Experimental timing is not a complexity proof.

Assess novelty through documented search and mathematical comparison to closest sources, including equivalence under transformations and special cases. Never treat absence in a search or an LLM's assertion as proof of novelty. Keep rediscovery, extension, new proof, new construction and new theorem distinct.

## AMD-07. Evaluation

Separate known-result rediscovery (calibration), frozen held-out or procedurally generated tasks (generalization), and open-ended candidate discovery (exploration). Known-answer tasks cannot establish novelty. Control answer leakage, benchmark contamination, proof/library reuse and evaluator conflicts; report remaining uncertainty. Predeclare task strata, success/failure criteria, resource accounting, stopping rules and baseline methods, including non-agent symbolic methods where relevant. Match total resources across alternatives; report distributions, invalid candidates, verified yields, cost per valid result and coverage. No metric may reward conjecture volume alone. Independent review checks both mathematical claims and the experiment.

## AMD-08. Gates and outputs

See ROADMAP.md and AMD0/BRIEF.md. Initial scope is charter review and proposed landscape planning only. Experiments, budget, data access, tool execution, development, claims of novelty and publication require applicable owner authorization and review. Preserve exact provenance, licenses, negative results and reproducible evidence. Public documentation must exclude protected material. The human owner accepts or rejects each gate; separate mathematical and methodological findings may be published only within their authorized scope.

No external repositories, accepted decisions, unrelated branches or production skills are changed by this proposal.
