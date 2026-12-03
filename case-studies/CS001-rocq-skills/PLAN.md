# CS001 — Rocq Skills assurance case

Status: authorized research direction, setup candidate; no experiment or repair completed.
Research repository: https://github.com/sidrlab/sres
R0 candidate evidence (not accepted): https://github.com/sidrlab/sres/pull/2 at `1f6dc5088c68a14581f55e75213e2f6695b22dbe`, K08/F01, R0-C03.
Target: https://github.com/LLM4Rocq/rocq-skills version 0.1.0, pinned SHA `11cbe8807e6e572530bd56905e65b6861ec47dd3`; recheck upstream separately at each relevant gate. File: plugins/rocq/lib/scripts/check_axioms.sh. Rocq Skills is not Rocq kernel.
Initial suspected defects: D01 no actual Print Assumptions call in loop; D02 axiom-only file skipped; D03 transitive assumptions missed by textual scan; D04 success on incomplete audit; D05 allowlist identity ambiguity. All require independent classification and bounded confirmation. Prior static evidence is not a reproduced experiment. Avoid double-counting overlapping causes and consequences.

## Stage plan and deliverables
| Stage | Task | Required artefacts | Gate evidence |
|---|---|---|---|
| CS001.1 | Full architecture and source audit | RESEARCH_PROTOCOL.md, SOURCE_REGISTER.md, FILE_REGISTER.tsv, ARCHITECTURE_AUDIT.md, DEFECT_REGISTER.md | Full pinned tree accounted for; scope and suspected claims traceable; prior reports checked; no fix |
| CS001.2 | Reproduction | REPRODUCTION.md, fixtures/, runs/, updated DEFECT_REGISTER.md | Independent oracle, actual outputs/exit status, supported version matrix, controls and blockers |
| CS001.3 | Formal contract | FORMAL_CONTRACT.md, PROOF_OBLIGATIONS.md, FIX_DESIGN.md | Scope and allowed assumptions, exact target set, error semantics, trust model, reviewed properties and alternatives |
| CS001.4 | Minimal repair | patch provenance, regression tests, VALIDATION.md | Reproducible before/after results, upstream conventions, no unsupported pass, remaining limitations |
| CS001.5 | Independent review | INDEPENDENT_REVIEW.md | Fresh context, review of contract and code, independent tests, severity and verdict |
| CS001.6 | Remediation and upstream preparation | REMEDIATION.md, UPSTREAM_CONTRIBUTION.md, updated VALIDATION.md | All blocking findings resolved or explicitly waived with rationale; fresh checks; separate publication approval |
| CS001.7 | Scientific synthesis | LESSONS_FOR_SRES.md, FINAL_REPORT.md | Claim-to-evidence map, transfer limits, research candidates, recorded upstream status (even if pending) |

All stages produce a checkpoint and update HANDOFF.md and STATUS.md on the case branch or a reviewed child branch. Preserve prior checkpoint files; do not silently overwrite evidence. A stage may span multiple sessions: use bounded batches, immutable commits and handoffs when context or access limits threaten quality. Stopping at a blocker is preferable to pretending completion. Owner accepts every gate; stages 3 and 5 warrant explicit substantive review, and stage 5 reviewer must not author the fix. Stage 6 blocking repairs return to independent review before publication. No external publication without explicit owner approval at CS001.6; follow upstream disclosure rules. Do not require maintainer acceptance to close the scientific investigation; report pending response as pending, never as accepted. No edits to R0, LSM Research, Idris, Agentica or SidrOS.

## CS001.2 execution decomposition

Use [CS001_2_EXECUTION_PROTOCOL.md](CS001_2_EXECUTION_PROTOCOL.md) for the owner-approved E1–E5 internal workflow (D020), reviews, freezes and checkpoints. It does not change the seven-stage gate structure or authorize publication.

## Session launch
Use [agent tasks](tasks/README.md) in sequence, not all at once. Start working branch `research/cs001-rocq-skills` from accepted ASA setup SHA. Review submissions against the previous accepted SHA; use dedicated child branches where helpful, especially review. Record exact tested commit (not just branch), predecessor, commands and coverage. Do not merge any PR without owner approval. All canonical artefacts in English. Keep sensitive reproduction details out of public repository if disclosure is restricted.

D023: [public-only scope](PUBLIC_SCOPE.md) removes expanded restricted custody prerequisites for open synthetic CS001 work; all seven stages and repair review remain.
