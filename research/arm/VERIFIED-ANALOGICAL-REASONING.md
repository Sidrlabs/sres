# Verified Analogical Reasoning (VAR) — method candidate

- Version: 0.1 (2026-12-27)
- Type: proposed method and operationalization of the existing [ARM-H06](CHARTER.md#initial-candidate-hypotheses), not an additional numbered hypothesis.
- Scientific status: proposed; no SRES experimental or formal result.
- Governance status: owner-requested registration of a draft; independent review, study authorization, implementation and acceptance pending.
- Origin: owner discussion of analogical inference and analogical prompting; AI-assisted formulation. The label VAR is provisional and claims no novelty or priority.
- Related: ARM-H03/H04/H05/H06; ASA-Q01/Q03/Q04, ASA-H01/H03/H04; AMD-H04. The charter of each direction governs its work.

## 1. Question and scope

Can an agentic research system use explicit structural analogies to generate useful candidate solutions and hypotheses, while independently checking the grounds and limits of their transfer, better than ordinary analogical prompting or other established methods under comparable resources?

Analogical prompting asks a model to generate relevant examples or knowledge before solving a new task (S1). VAR is a candidate procedure that makes the transfer itself an object of inspection, challenge and validation. A persuasive resemblance, a model's confidence or a successful source example does not justify the corresponding target claim. The intended object is the research procedure, not an assertion about a model's internal cognitive mechanisms.

The owning direction is ARM, within its existing question of which methods of inquiry work, where and at what cost (FP2/FP6, SG4/SG6/SG19). ASA may study the bounded application to agent-skill assurance; AMD may study mathematical transfer under its own boundaries. This does not establish a new direction, change charters, accept a hypothesis, advance a gate or authorize experiments, deployment, study of people or publication as a scientific result.

## 2. Prior work and intellectual motivation (initial leads)

| ID | Source and locator | Relevant point and access boundary |
|---|---|---|
| S1 | M. Yasunaga et al., *Large Language Models as Analogical Reasoners*, ICLR 2024. [Conference paper](https://proceedings.iclr.cc/paper_files/paper/2024/file/4990dad2c1696224de42573d0222554a-Paper-Conference.pdf), [preprint](https://arxiv.org/abs/2310.01714). Abstract, sections 4, 6 and 8, tables 1–5; particularly section 6.6. | Self-generated relevant examples and, for some tasks, explanatory knowledge. Published comparisons motivate a baseline, not a guarantee or validation of VAR. Abstract and selected paper excerpts inspected; full reading remains pending. Older models and task distributions do not settle performance on present systems. |
| S2 | D. Gentner, *Structure-Mapping: A Theoretical Framework for Analogy*, Cognitive Science 7(2), 155–170 (1983). [DOI](https://doi.org/10.1016/S0364-0213(83)80009-3), abstract. | Relational correspondence and systematicity distinguish structural analogy from mere feature overlap. Abstract inspected; full analysis and comparisons with structure-mapping implementations pending. |
| S3 | J. Hoover, *Ibn Taymiyya*, Stanford Encyclopedia of Philosophy, first published 2024-05-22. [Section 3.2](https://plato.stanford.edu/entries/ibn-taymiyya/), especially the discussion citing *Refutation of the Logicians*, pp. 116–118/157–160. | Secondary historical account of the relation between analogical and categorical inference and the importance of establishing the common ground that warrants a conclusion. Relevant passages inspected; primary text and its wider context not independently checked. This motivates a question; neither historical equivalence with VAR nor scientific validation follows. |

Source leads consulted on 2026-12-27. Searches covered analogical prompting, structure mapping, and the historical discussion of analogy and syllogism. This is not a comprehensive comparison. Before a study, document a broader search including computational analogy, analogical transfer, case-based reasoning, retrieval-augmented reasoning, analogical argument evaluation, proof reuse, verification and validation, and contrary evidence. Distinguish reproduced or adapted techniques from any proposed extension. No novelty claim is made.

### Reported empirical evidence and unresolved transfer failures

S1 provides empirical motivation for separating analogy generation from transfer validation. The figures below are reported by its authors, not independently reproduced SRES results. They describe the tested models, prompts and task distributions, not the proposed VAR intervention.

| Evaluation in S1 | Direct / zero-shot CoT | Fixed few-shot CoT | Self-generated exemplars | Self-generated knowledge and exemplars |
|---|---:|---:|---:|---:|
| GSM8K, GPT-3.5-turbo, accuracy (table 1) | 75.8% | 76.7% | 77.8% | — |
| MATH, GPT-3.5-turbo, accuracy (table 1) | 33.9% | 34.9% | 37.3% | — |
| Codeforces, GPT-4, Acc@1 (table 2) | 16% | 17% | 17% | 19% |

The Codeforces evaluation comprised 50 selected Level-A tasks and averaged two evaluations (appendix B); these are bounded benchmark comparisons, not estimates for all programming or scientific tasks. Section 6.2 describes a qualitative observation: generating high-level knowledge can lead the model towards examples with the same underlying method rather than surface-level lexical similarities. Sections 6.3–6.5 and table 4 report that stronger tested models generated more useful examples, while retrieval was superior for some smaller models; table 5 compares the number of generated examples. Section 8 identifies additional inference cost, model capability and prompt sensitivity as limitations.

Of a deliberately balanced sample of 50 correct and 50 incorrect mathematical solutions (GSM8K and MATH, section 6.6), the 50 incorrect solutions were categorized as follows:

| Observed category among incorrect solutions | Count / 50 |
|---|---:|
| Irrelevant generated examples | 10 |
| Relevant examples with incorrect solutions | 12 |
| Relevant, correct examples with a generalization gap | 12 |
| Relevant, correct examples with excessive reliance on a specific example | 8 |
| Relevant, correct examples with other errors (e.g. calculation) | 8 |

Thus 28 of the selected 50 failures occurred despite relevant and correct examples. This is a conditional description of the sampled failures, not a population-wide error rate or a causal estimate. In the 50 sampled correct solutions, 35 had relevant and correct generated examples, nine had relevant examples containing incorrect solutions, and six had irrelevant examples. Correct final answers therefore do not certify the correctness of the intermediate examples either.

**Research implication (SRES proposal, not S1's result).** Distinguish generation of a source analogy, warrant for the source-to-target correspondence and correctness of the transferred conclusion. Individually evaluate source validity, correspondence adequacy, scope and applicability of the transfer rule, and independent target correctness. The reported failures motivate but do not establish the value of such a procedure. An intervention must show a benefit against cost-matched baselines and independent target checking rather than merely add more computation. The results must not be generalized to current reasoning models, scientific discovery or model-independent guarantees without a new study.

## 3. Candidate procedure

For each target problem, record a versioned target specification, assumptions, resources, evaluation criteria and relevant source cases. The following is a proposed intervention, not a mandatory SRES procedure.

1. **Generate or retrieve analogies.** Produce several relevant candidate source tasks with purported solutions. Label generated material as unverified; distinguish actual source evidence from synthetic examples and provenance from correctness.
2. **Map structure.** Identify the objects, relations, constraints and relevant invariants in source and target. State the correspondence and what it leaves unmapped; do not rely on vocabulary or appearance alone.
3. **State the transfer ground.** Formulate the condition, relation or rule that would justify carrying a specific result or technique to the target; state the claim and its intended scope. If no sufficient ground is known, keep the transfer as a conjecture.
4. **Challenge the mapping.** Seek mismatches, hidden preconditions, rival analogies, counterexamples and cases with superficial similarity but different behavior. Reconstruct the strongest alternative explanation. Record each rejection and uncertainty.
5. **Transfer a candidate.** Adapt the source result, method or proof, explicitly listing changed assumptions and newly incurred obligations. Distinguish a proposed target result from an already justified result.
6. **Check and adjudicate.** Use task-appropriate independent evidence: an independently specified test oracle, mathematical proof and semantic review, or controlled empirical checks. Verify source claims as needed, target preconditions, the transfer rule and the target conclusion. Preserve negative findings, incomplete coverage and unresolved claims. A checker does not independently validate work merely by repeating the generator's reasoning.
7. **Revise or abstain.** If checks fail, revise or reject the mapping; if evidence is inadequate, withhold acceptance. Keep a dependency trail so that changed source evidence can reopen target claims. Final acceptance belongs to the owner or assigned person under SRES rules.

An analogy is a means of discovery or a possible route to justification. A useful analogy is not necessarily a correct inference: a valid target proof can arise from a misleading analogy, and a true source result need not transfer.

## 4. Candidate formal record and bounded obligation

Represent a transfer by the tuple `(S, T, P, M, C, R, Q, E)`: source and target specifications, source claim P, proposed correspondence M, target preconditions C, transfer rule R, target claim Q, and evidence E. Each item has a version, scope and epistemic status. Where formal semantics are available, record a proof obligation of the form

```text
P(S) and Correspondence(M, S, T) and Preconditions(C, T)
     and TransferRule(R, S, T, M, P, C, Q)
  imply Q(T).
```

Here TransferRule must be independently justified and noncircular; it is not an assumption that the target conclusion is true. Define the rule's semantics and prove the implication rather than taking the displayed schema as a proof. For example, a map between two state machines may preserve a particular reachable-state invariant only after initial-state and step-preservation obligations are established. Merely mapping names, data types or transition labels is insufficient. For empirical transfer, specify the domain and causal or statistical assumptions and test them when feasible; the same formula is not an empirical proof.

No general soundness theorem, formalization or machine check has been obtained. Even a checked implication is conditional on adequate specifications, premises, verified correspondence, and the trusted base. It cannot by itself establish the truth of empirical premises or the novelty of a scientific result.

## 5. Operational hypothesis and proposed test

**ARM-H06 / VAR operationalization.** On a predeclared population of bounded, benign research and engineering tasks with opportunities for transfer and independently assessable outcomes, explicit mapping, mismatch checks and independent target validation will increase valid, nonredundant transfers per matched resource budget, without increasing false transfer acceptance beyond a predeclared margin, compared with ordinary analogical prompting and suitable non-analogical alternatives.

The claim is empirical and may be narrowed, revised or refuted. Separately test whether generating analogies helps exploration, and whether inspecting transfer conditions improves acceptance decisions. A verifier alone may reduce false acceptance at the expense of useful yield; a candidate generator alone may increase yield and false analogies together. Neither constitutes the whole predicted improvement.

- **Task strata:** genuine structural correspondence; misleading surface resemblance; partial transfer requiring altered conditions; no valid analogy; target solvable directly. Use known-answer calibration and held-out tasks, including negative controls. No open problem, high-consequence deployment or real infrastructure intervention is authorized.
- **Comparators:** direct solving with appropriate reasoning; ordinary analogical prompting as described in S1; retrieval of relevant cases; existing structural analogy methods when feasible; ordinary independent target review with no explicit transfer record. Use ablations of correspondence, mismatch challenge and checking under matched budgets. Freeze model, version, settings, tools, evaluator, access to sources and budget rules in an authorized plan before results.
- **Outcomes:** valid nonredundant target solutions or hypotheses per task and per resource unit; false accepted transfers per accepted claim and per attempted transfer; missed valid transfers, calibration, abstention/coverage, correct completion, time, tokens, tool and human costs. Report denominators, uncertainty and failure severity; a system rejecting everything cannot pass via zero false acceptances.
- **Independence:** predeclare target specifications, judge criteria, minimum completion/coverage, acceptable error margins, budget, sample size and stopping rule. Keep protected held-out answers unavailable to the generator; record evaluator and model dependencies, leakage risks and actual runs. Do not treat agent agreement as independent confirmation.
- **Disconfirmation:** no improvement over cost-matched baselines, excessive false transfers, loss of useful coverage, trivial examples, contamination, gains attributable only to more compute or stronger access to external evidence, or overhead overwhelming useful yield. Report adverse and null results; separate genuine discoveries from rediscovery.

This is a design proposal, not a frozen PLAN.md, budget authorization or completed experiment. Quantitative thresholds and domain-specific semantics must be set before confirmatory work under the research workflow.

## 6. Bounded applications and interfaces

### ASA: transfer of skill-assurance methods

Given a validated defect pattern or checking procedure for one skill, propose its applicability to another skill only after mapping their declared contracts, trigger conditions, implementation paths, host/model dependencies and relevant invariants. For instance, a check that detects an omitted traversal in one dependency analyser might suggest a check for a different analyser. It is not evidence of the same defect until the second analyser's contract and reachable behavior are independently established. A superficial similarity in commands is a negative control.

Measure correctly confirmed or repaired defects and false accusations under authorized sampling and matched review budgets. See [ASA charter](../asa/CHARTER.md) and [ASA hypotheses](../asa/hypotheses/README.md). Such work addresses existing ASA questions; the generic method remains in ARM. No upstream or case-specific work is authorized by this note.

### AMD: mathematical discovery

Map structures, recurrences, invariants or proof obligations to generate a candidate lemma, generalization, benign algorithm or proof strategy. Require a proof or counterexample under the exact target assumptions and distinguish novelty from rediscovery. See [AMD-H04](../amd/CHARTER.md#amd-05-candidate-hypotheses). This is a possible application, not an authorization or a claim of a new mathematical result.

## 7. Evidence and review history

2026-12-27: owner requested entry of the idea into SRES; AI-assisted draft. Prior work leads and proposed falsifiers only. No study, independent review, formal check, trial, accepted finding, or production skill exists on this basis. The canonical ARM-H06 statement remains in its charter. This record may be revised, combined with established methods or rejected following review.
