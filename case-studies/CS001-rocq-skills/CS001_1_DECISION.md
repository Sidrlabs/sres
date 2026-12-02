# CS001.1 gate decision — 2026-12-02

## Authority and scope
Owner instruction following control review: “давай устраним недостатки, и переходим к следующему шагу” (remove the shortcomings and proceed to the next step). This is treated as conditional authorization to correct CR01–CR03 and enter CS001.2, with the bounded operational interpretations of OQ-01–OQ-08 recorded in OWNER_QUESTIONS.md. It is not separate explicit approval of every policy entry, publication, or merge.

- Setup baseline for this case: 16da44cc0aac1971ab7a648a32fab05fd8026093.
- Original Arena RV1 audit reviewed at 904ff7a8127170e578eec39523c9925fd056589c.
- Supervisory review: https://github.com/sidrlab/sres/pull/4#pullrequestreview-6142769409 (static audit PASS within reviewed scope; CR design corrections).
- CR amendment: 18a779cc65bb9147eec3eb7785de0a01da0a02ba; subsequent consistency edits and this decision are linked in PR #4. No change to original static evidence.
- Gate disposition: **CS001.1 accepted for the static-audit scope under the owner's transition instruction; CS001.2 preparation authorized.** No independent certification of the amended oracle and no empirical claim. The same supervisory assistant authored and checked the CR amendment; role overlap is explicit. The oracle remains a design proposal until freeze and calibration. This decision can be reopened by the owner or contrary evidence.

## Consequences
Proceed on a named child with stage-2 preparation only. Before scored execution: resolve evidence storage/disclosure, pin actual toolchain and dependency artifacts, freeze concrete fixture/target/policy manifests, and calibrate the independent oracle. Record blocks rather than infer PASS. D05b remains OPEN/deferred. No upstream contact or PR, repair, main integration, other-project modification, or stage-3 advancement. PR #3 and #4 are not merged. R0 is not accepted by this case decision.

Alternatives considered: repeat full static audit (unnecessary given reviewed evidence and unchanged target); require independent re-review of design amendment (not required for static gate, but calibration and stage-2 review remain necessary); stop at owner ratification (owner explicitly requested transition after correction). Rationale: preserve separation of static observations, proposed oracle, experimental results and publication authorization.
