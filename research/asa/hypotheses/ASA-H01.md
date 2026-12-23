# ASA-H01 — Epistemic amplification and evidence grounding

- Version: 0.1 (2026-12-20)
- Type: empirical / theoretical research hypothesis
- Scientific status: proposed
- Parent hypothesis: [ASA-H00](ASA-H00.md) (unifying research hypothesis; this record retains independent evaluation)
- Governance status: registered for owner and reviewer consideration; execution not authorized
- Origin: owner discussion on information, uncertainty and agentic systems; AI-assisted formulation
- Dependencies: [shared definitions](README.md); S01–S03 in [sources](SOURCES.md); ARM-H02/H03; ASA-Q02/Q05
- Evidence: preliminary analytical constraint below; no SRES experiment or verified effect

## Hypothesis

For a predeclared family of evidence-dependent tasks, adding generative agent stages whose claims are reused without independent grounding can increase the burden of unsupported or incorrectly accepted claims compared with a matched-budget single-stage or independently grounded workflow. Explicit claim-to-evidence bindings and independent checks can limit that burden while retaining a nontrivial correct-completion rate.

The hypothesis does not assert that every agent increases entropy, that all generated claims are false, or that deliberation is useless. It distinguishes the diversity of possible messages, knowledge about a target, and warranted confidence.

## Analytical constraint (standard result, not a discovery)

Let X be a target state, E the complete existing evidence accessible to a fixed system (including relevant background information), and Z an output derived from E with randomness conditionally independent of X given E. The Markov assumption X → E → Z implies, by the data-processing inequality,

$$
I(X;Z)\le I(X;E),\qquad I(X;Z\mid E)=0.
$$

An ideal observer cannot acquire additional information about X merely by reprocessing E under those assumptions. A resource-limited observer may nevertheless discover implications, correct its own reasoning or produce a useful representation. External measurements or independently informative sources invalidate the closed-input assumption and may reduce conditional entropy in expectation. The theorem says nothing by itself about error rates, semantic correctness, or a change in thermodynamic entropy.

## Proposed operationalization

Use a bounded synthetic document/claim task population with independently adjudicated truth or explicitly underdetermined answers. Freeze the input evidence bundle, task distribution, model versions, available tools, budget, claim granularity, scorer, thresholds and missing-data policy before confirmation.

Compare: (A) a single agent given the combined budget; (B) an ungrounded multi-stage generation/reuse pipeline; (C) an otherwise comparable pipeline with claim provenance, independent evidence assessment and abstention. Separately vary access to genuinely new observations so that gains from information acquisition are not attributed to architecture alone. Keep shared-model dependence visible.

Report unsupported material claims per task, false acceptance per attempted task, error among accepted claims (when denominator nonzero), calibration with independently known outcomes (e.g. proper scoring rule if probabilistic claims are elicited), correct completion, coverage, and total cost. Do not treat token entropy, agreement or confidence as truth. Charge all reviewers, retries and denied results.

## Disconfirmation and limits

A lower unsupported-claim burden in B or no added risk of reuse under declared conditions may defeat the amplification prediction; effective correction through reasoning alone is a plausible rival explanation. If C only rejects more, or its gains disappear when budgets and evidence access are matched, narrow or reject the grounding prediction. Underidentified truth, incomplete provenance and correlated sources can prevent valid scoring. A null result is informative.

No claim of generality to all information fields, society, or physical systems follows. The bridge to actions is a separate [ASA-H02](ASA-H02.md).
