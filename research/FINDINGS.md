# SRES — Accepted findings

One row per accepted finding, negative ones included (D-043, section 5, item 6). Entry here does not raise the status of
a finding. Limits and evidence are in the report.

## Findings

### CS001 — Rocq Skills

Accepted by the owner in the CS001 register under D037 (2026-12-13; a different decision from D-037 of the
consolidation). Entered by D-046.

**Report.** [FINAL_REPORT.md](../case-studies/CS001-rocq-skills/FINAL_REPORT.md), from commit
`de4aeaf33868dbcf3c716a4cd93e27e9f68f7c53`. The last column names its section. **The full evidence it cites
is not published yet, so these findings cannot be fully checked from this repository.**
The proposed repair and a reproducible example of the main defect are public: https://github.com/LLM4Rocq/rocq-skills/pull/1.

**Common scope.** [Rocq Skills](https://github.com/LLM4Rocq/rocq-skills) 0.1.0 at
`11cbe8807e6e572530bd56905e65b6861ec47dd3`, unless a row names another version; synthetic examples;
Rocq 9.3.0 for all runs. The findings concern scripts, not the behaviour of agents that use them.

| ID | Statement | Type | Status | Scope | Report section |
|---|---|---|---|---|---|
| ASA-F01 | The scanner `check_axioms.sh` makes no per-declaration assumption query; the loop body is a no-op. | observation | accepted; static | Pinned source; author intent open | Baseline, D01 |
| ASA-F02 | A green scanner result does not establish absence of disallowed assumptions. It missed axiom-only files, several lexical forms, project axioms with allowlisted short names, and imported assumptions. | empirical result | accepted | 55 false passes in 100 selected comparisons; some share a variant, so this is not a rate | Baseline, D02–D05a; Coverage |
| ASA-F03 | The scanner can also raise a false alarm, on a signature parameter the file does not own. | empirical result | accepted | One case (C14), frozen policy | Baseline, D03b |
| ASA-F04 | The scanner can return green for a non-`.v` or unreadable input, and alongside a failed build or missing dependency. | empirical result | accepted | Tested inputs; compilation is outside the scanner's CLI contract | Baseline, D04/D07/D08 |
| ASA-F05 | On the same input the scanner reports a finding with GNU grep and green with BusyBox grep. | empirical result | accepted | One input, two executables; no compatibility rate | Baseline, D08/H-08a |
| ASA-F06 | `admitted_analyzer.py` reported zero findings for a compiled non-UTF-8 file with an admission and for a generated admission. | empirical result | accepted | Cases C27, C29 | Baseline, D11 |
| ASA-F07 | On tested cases the repaired audit rejects disallowed assumptions, passes supported clean controls and returns INCONCLUSIVE for tested unsupported primitives. | empirical result | accepted; bounded | PR head `044531faabeb5af45de05436ab670cb0e2567dae`, local manifest-driven profile; no general soundness; listed boundaries unexercised; PR unmerged on 2026-12-13 | Repair and review |
| ASA-F08 | If coverage, extraction and policy decisions are complete and correct, PASS implies no violation in scope; if every witness is sound, FAIL implies a real one. | formal result | accepted; conditional paper derivation | Not mechanized; correspondence of the code to the premises is open | Conditional formal results |
| ASA-F09 | **Negative.** Two readings are refuted: that the scanner never detects an axiom, and that exit 0 always means a clean result. | empirical result | accepted | Controls C03, C08d | Refuted readings |
| ASA-F10 | **Negative.** Two suspected defects are not defects (D07c, D16e); D14 is a documented limitation. | observation | accepted | D16e, D14: static record; D07c: also one run | Refuted readings |
| ASA-F11 | **Negative.** The study's own instruments erred. Independent challenges found three omissions in earlier reference versions. The first accepted repair `12e5726` gave false witnesses and an unjustified PASS on primitive types; corrected by `07fa2f5`. | observation | accepted | No comparison with ordinary review; no claim about method effect | Object and method; Repair and review |

**Unknown.** Error rates in any population, the cost of the method and its advantage over ordinary review.

## Working hypotheses of the core

Stated in [FOUNDATIONS.md §2.2](../FOUNDATIONS.md#22-scientific-core). Only the owner changes a
status, and only on accepted findings (D-043, section 4).

| ID | Status | Findings for | Findings against |
|---|---|---|---|
| CH1 Architecture | proposed | none | none |
| CH2 Components | proposed | none | none |
| CH3 Human capacity | proposed | none | none |

CS001 supplies no evidence on them: it compared no architectures, did not vary model capability and did not measure
people's ability to evaluate the work. ASA-F11 has no comparison and does not count for CH1.
