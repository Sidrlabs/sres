# CS001 final report — Rocq Skills

> **Note to the public version, 2026-12-23.** The owner accepted this report on 2026-12-13 (D037 in the
> [register](../../decisions/REGISTER.md)). The text is that of commit `de4aeaf33868dbcf3c716a4cd93e27e9f68f7c53`,
> except that links to files not published here are replaced by their names and paths, and one local time is given in UTC only.
> Paths are relative to `case-studies/CS001-rocq-skills/` at that commit. **The evidence at that commit is not published
> yet.** Materials of an earlier stage are on the branch `research/cs001-rocq-skills-reproduction`. The status
> line below is that of the version submitted for review.

**CS001.7 CP02 · Revision for targeted independent review and owner decision.** The case
establishes specific discrepancies between the original scanner and the compiled
Rocq behavior it was used to assess. The proposed repair has bounded validation on
the local Rocq 9.3.0 profile. D036 covers the contribution, and the maintainer
decision is pending. Accepted predecessor (`checkpoints/CS001-6-CP05.md`) · [Decision
register](../../decisions/REGISTER.md)

## Audited object and method

The subject throughout the baseline audit was Rocq Skills 0.1.0, commit
`11cbe8807e6e572530bd56905e65b6861ec47dd3`. The package contains agent instructions,
plugin metadata, shell hooks and CLI helpers. The executed core concerns the
scripts-only route, particularly `plugins/rocq/lib/scripts/check_axioms.sh` and
selected behavior of `admitted_analyzer.py`. Rocq's compiler, kernel and checker
supplied reference observations. MCP integration, host enforcement and model
interpretation had static or dated evidence only where recorded. [Pinned
subject](https://github.com/LLM4Rocq/rocq-skills/tree/11cbe8807e6e572530bd56905e65b6861ec47dd3)
· Architecture audit (`ARCHITECTURE_AUDIT.md`) · Static scope
decision (`CS001_1_DECISION.md`)

1. The static audit accounted for 44/44 files at the pinned subject. The reviewed SRES snapshot is `904ff7a8127170e578eec39523c9925fd056589c`. It mapped instructions and tool routes, identified possible mismatches and recorded alternate readings. The owner accepted the bounded static scope after corrections. File register (`FILE_REGISTER.tsv`) · RV1 response (`REVIEW_RESPONSE_RV1.md`) · Gate decision (`CS001_1_DECISION.md`)
2. The reproduction team froze public synthetic fixtures, input and artifact bindings, scopes, policies and expected comparisons before scored execution. It captured stdout, stderr and exits separately. Fresh build, recursive check and structured queries in CP30 SRES `d11f5fe1a6a9e155fcb44499dc01ebe84721c955` provided the main reference. P1 is owned assumptions, P2 is reachable assumptions of selected targets, P3_M/P3_T are stored bypass markers and P3_E is the observed environment. C1 compares the literal file inventory, C2 the declared project inventory and C3 the script route against the workflow's target, stored-marker and environment requirements. Native queries in selected E4 rows authenticated specific compiled witnesses. The reference depends on the compiled representation, artifact binding and the trusted toolchain. Independent challenges found three earlier reference omissions involving stored motives, sealed exported types and visible manifest bodies. The final CP30 review `b57e1d0e19a92812c448000f2f4f7ca3bf66187d` credits supported reached interfaces on 9.3.0. Oracle specification (`ORACLE_SPEC.md`) · CP30 review (`E2_INDEPENDENT_REVIEW_d11f5fe.md`) · Package and raw evidence index (`CLAIM_EVIDENCE_MAP.md`)
3. The team specified the replacement contract and checked the repair through the producer and the enforcing caller, including clean, adverse, incomplete and empty cases. Separate reviews challenged the contract, the oracle, the repair and the reproducibility of the public recipe. Owner decisions and review verdicts attach to their exact revisions below. Contract acceptance (`checkpoints/CS001-3-CP06.md`) · Validation (`VALIDATION.md`) · Upstream package acceptance (`checkpoints/CS001-6-CP05.md`)

## Baseline observations on Rocq 9.3.0

Each row uses Rocq Skills `11cbe8807e6e572530bd56905e65b6861ec47dd3`. CP numbers and
SHAs in this table identify the **SRES execution records**, with independent review
commits, frozen policies, journals and replay locators in the package
index (`CLAIM_EVIDENCE_MAP.md`).

| Finding | Evidence and exact SRES execution SHA | Scope of the inference |
| --- | --- | --- |
| **D01 · Per-declaration query absent.** The apparent query loop has a no-op body. | Static inspection of the [pinned scanner, lines 54–83](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/lib/scripts/check_axioms.sh#L54-L83) and RV1 register (`DEFECT_REGISTER.md`) at `904ff7a8127170e578eec39523c9925fd056589c`. The runtime examples below corroborate the consequences indirectly. | Source fact about this helper. Whether it was intended as a deliberately lightweight fallback remains open. |
| **D02/D04 · Header-dependent skip and misleading green.** A file with only an owned axiom returned green/0. Five additional header variants were green despite an owned assumption. | CP34 `608c4ccbe005b89a5f2781d2006d306bfcdc0add`, C04 and C05 variants. Results and record sets (`e3/second-package/RESULTS.md`) | C04 has an empty selected-target scope and a violating inventory. All five C05 targets also reach the respective assumption. D04 describes a consequence shared by several mechanisms. |
| **D03a/D10 · Inventory and workflow guarantees diverge.** B alone has a clean owned inventory, while its selected theorem reaches A's disallowed axiom. C10 has a stored guard-checking bypass with clean ordinary assumptions and compliant sampled flags. C09 has a reachable admitted lemma. | CP32 `76e90598e93f238088ca013231c5924625e02852` (C08/C08d, C10) and CP36 `ad34e081f2c85553fbdd019b28444ca665511699` (C09). CP32 results (`e3/first-package/RESULTS.md`) · CP36 results (`e3/third-package/RESULTS.md`) | Green scanner results contradict the frozen C3 projections. The expanded C08d directory detects A's declaration. The stored marker records a check setting. C09's literal C1 interpretation and D10 agent behavior remain open. |
| **D03b · Lexical misses and a false alarm.** The scanner missed actual owned assumptions in plural, attributed, parenthesized and warning-suppressed examples. It flagged a signature-only parameter that the compiled inventory did not own. | CP36 `ad34e081f2c85553fbdd019b28444ca665511699`, C11–C14 and C15b. Results (`e3/third-package/RESULTS.md`) · Independent checks (`e3/third-package/INDEPENDENT_REVIEW_ad34e08.md`) | C14 is a C1 false alarm for the frozen policy. The discharged section parameter in C16 is a clean control. C15a has different warning settings and no successful build. |
| **D05a · Short-name suppression.** Paired project assumptions named `classic` and `archimed` were missed, while the otherwise matched `bad` was reported. The qualified project constant in C07 was also missed. | CP34 `608c4ccbe005b89a5f2781d2006d306bfcdc0add`, C06/C06b/C06c/C07. Matched results and policy scopes (`e3/second-package/RESULTS.md`) | The scanner keys on the short name. D05b, the agent's interpretation of native output, remains deferred. C02 separately shows that the same genuine pinned Stdlib identity fails under strict and passes under the classical policy while scanner output stays green. That control uses a workspace copy of Stdlib 9.2.0 objects with Rocq 9.3.0. C02 evidence, CP32 `76e90598e93f238088ca013231c5924625e02852` (`e3/first-package/RESULTS.md`) |
| **D04/D07/D08/D09 and H-44 · Input, discovery and status.** A non-.v input and an unreadable file could produce green/0. Other green outputs coexisted with failed build or missing dependency prerequisites. An argument-order contrast reproduced CLI parsing behavior. One partial-discovery fixture preserved a real witness and an error diagnostic. | CP36 `ad34e081f2c85553fbdd019b28444ca665511699` (C15a, C17–C19, C22/C23) and CP41 `be715c06c937a75c53a038c1a2415b5a1db703f7` (C24, C26a–b). CP36 input observations (`e3/third-package/evidence/INPUT_OBSERVATIONS.tsv`) · CP41 results (`e4/first-package/RESULTS.md`) · D024 exception (`checkpoints/CS001-2-CP42.md`) | Compilation is outside the scanner's CLI contract. Green did not establish those prerequisites. C24 kept its finding on stdout and permission diagnostic on stderr, with scanner `S_UNKNOWN` at exit 1 and an unclassified C2 pair. P1 and P3_M both had 1/2 examination and verdict coverage. D024 is the one-time CP41 exact-driver pre-execution review exception. The provenance REVISE and unverified outer Python startup remain recorded. The clean-visible counterpart stays open. C19d's valid empty reference scope and scanner error are unclassified. |
| **D08/H-08a · Grep capability.** The same input gave a finding with GNU grep and green with BusyBox, corroborated by the native owned assumption and a fresh paired replay. | CP51 `e91d912f338e343fe91d5f8c7414fd173bcf8807`, C25. Matched results (`e4/fourth-package/RESULTS.md`) · Independent readback (`e4/fourth-package/INDEPENDENT_RESULTS_REVIEW_e91d912.md`) | Applies to the selected executables, exercised `grep -P` capability and fixture. It supplies no host compatibility rate. |
| **D11 and analyzer D09 · Advisory output omissions.** The non-UTF-8 C27 input compiled and retained an owned admission while the analyzer emitted zero findings, unlike the UTF-8 control. C28 retained the absent-target error diagnostic while report-only changed exit 1 to 0. C29 has a native owned generated admission, analyzer exit 0 with zero findings and scanner green/0. | CP44 `7e6256a6e92266e71548fffe9283ae9edcb11e8d` (C27/C28) and CP48 `25a29ed3054a5f70003cf74f795eda3313891cd6` (C29). Analyzer controls (`e4/second-package/RESULTS.md`) · Generated-admission control (`e4/third-package/RESULTS.md`) | C28 is a CLI finding with no P1 comparison. C29's C1 false pass is conditional on the historical wording including generated admissions. A proved companion control supports the native attribution. |

### Refuted or narrowed readings

- C01 was clean. C03 detected the assumption and kept the finding in report-only mode at exit 0. C08d detected the declaration when scope included A. These controls at CP32 `76e90598e93f238088ca013231c5924625e02852` refute readings that the scanner never detects an axiom or that exit 0 always denotes a clean result. CP34 `608c4ccbe005b89a5f2781d2006d306bfcdc0add` distinguishes a successfully examined file with a clean inventory and empty targets (C20) from an unused owned violation alongside a clean selected target (C21). CP32 results (`e3/first-package/RESULTS.md`) · CP34 property units (`e3/second-package/evidence/PROPERTY_UNITS.tsv`)
- D07c's last-target behavior was observed at CP41 `be715c06c937a75c53a038c1a2415b5a1db703f7` outside the documented single-target CLI. The reviewed RV1 static record `904ff7a8127170e578eec39523c9925fd056589c` also withdraws the inferred D16e contradiction because MCP can be required for full functionality and optional for basic use. That record narrows D14 to a documented guardrail scope with a wording concern and corrects D15c to acknowledge local grep search. These are bounded negative classifications. C26c observation (`e4/first-package/RESULTS.md`) · RV1 dispositions (`DEFECT_REGISTER.md`) · Response (`REVIEW_RESPONSE_RV1.md`)
- D06's inconsistent policy lists and D12/D13/D15/D16 have static, dated, conditional or deferred dispositions in the accepted record. D12a's endpoint observations are dated. The inferred MCP server correspondence and behavioral effects remain unresolved. D14's host-level questions were outside the reproduced cases. The register records linked causes and consequences, so it supplies no count of independent defects. RV1 `904ff7a8127170e578eec39523c9925fd056589c` register (`DEFECT_REGISTER.md`) · E5 disposition at `9009906248b62576c8c8aa70eabfb7eda3e227f8` (`CLAIM_EVIDENCE_MAP.md`)

## Repair and review evidence

D031/D032 adopted the design at SRES `8c2d40363e8cbbeafdb130251a3ea609c9f2c61d`. It
distinguishes owned inventory from selected target reachability, binds fresh builds
and objects to independently reviewed exact source bytes, and separates stored
markers from sampled environment flags. The policy defaults to strict for in-scope
compiled `AX_OR_ADM`, including ordinary and generated admissions. Explicit opt-in
approval must match the qualified name, library, type and loaded object. A separate
caller binds the report to the live enforcing request and real exit, and accepts
only complete nonempty PASS. Legacy file-only usage returns structured `USAGE` and
exit 2 at the PR head. This is an intentional compatibility change for the
manifest-driven profile. FC-01–06 (`FORMAL_CONTRACT.md`) · Design (`FIX_DESIGN.md`) ·
PR-head replay (`VALIDATION.md`)

| Subject under review | Disposition and bounds |
| --- | --- |
| **Reference and synthesis.** SRES CP30 `d11f5fe1a6a9e155fcb44499dc01ebe84721c955` and E5 CP55 `9009906248b62576c8c8aa70eabfb7eda3e227f8`. | Scoped CP30 technical PASS after adverse probes on the reference itself. E5's earlier CP54 REVISE led to an evidence and replay-locator correction and a read-only CP55 PASS. Its fresh original review context shared the host, repository, handoff and likely model family. Exact historical replay needs local Git objects and environment pins. CP30 review (`E2_INDEPENDENT_REVIEW_d11f5fe.md`) · E5 re-review (`E5_INDEPENDENT_REVIEW_9009906.md`) · Replay prerequisites (`REPRODUCTION.md`) |
| **Design.** SRES CP03 `8c2d40363e8cbbeafdb130251a3ea609c9f2c61d`. | Targeted PASS after an earlier design REVISE and subsequent PASS on CP02. The contract and obligations are byte-identical to reviewed CP02. This review used shared evidence, host and probable model family. It made zero experimental invocations. D031/D032 record owner adoption of the design. CP03 review (`CS001_3_INDEPENDENT_REVIEW_8c2d403.md`) · Owner acceptance (`checkpoints/CS001-3-CP06.md`) |
| **First repair and qualification.** Rocq Skills `4108d9ac1a531cb7da5e425212b31c36ac1d95e8` then `12e57263ec87d1c36a866c321646ac0dba119cee`. SRES A15 follow-up `1a9c098ce6cd544e481f64684e8107b0a6ee7402`. | Initial REVISE found caller evidence and producer issues. The intermediate pairing passed replayed producer checks and still drew REVISE at the caller. The subsequent targeted PASS on the submission covered its corrected caller and replayed controls. The final producer matrix ran on `a7fdfb9c295c29c15c479f8ec7f36c2783ab3f0d`, with byte-identical producer, entry point and adapter at the submission. CP04's independent REVISE corrected an A14 cancellation-stage attribution before narrower qualification. Review `eef5c15d8731ccb44e9a85b1ef20bb1a3f6b6cb2` confirmed complete strict controls for `Case.ci_ind` and `Proj.mind`. The array evidence retains a competing constructor path. D034 accepted those exact bounds. Validation (`VALIDATION.md`) · CP04 correction (`checkpoints/CS001-4-CP04.md`) · CP07 applicability (`checkpoints/CS001-4-CP07.md`) |
| **Full repair review and remediation.** Rocq Skills `12e57263ec87d1c36a866c321646ac0dba119cee`, then `e96a91cd970a0976bf580cd6c9c553a9f9b2e569` and `07fa2f51c44f926ba3396c224c8731a7d0772a2b`. | CS001.5 returned REVISE after 57/57 frozen predictions matched and archive readback of 912 reports across 922 producer invocations. The ten remaining invocations were recorded SIGKILL cancellations with no report. New F1 challenges showed false assumption witnesses under strict and caller-accepted PASS for the tested opt-in primitive approval, where the contract required INCONCLUSIVE. The fix yields typed `PRIMITIVE_UNKNOWN` and refusal for tested unsupported registrations, while the int63 controls still pass. Other findings involved stale consumer wording, a colliding build-directory name, help and report handling, and launcher resolution. Two fresh GPT-6.2 Astra high-effort rechecks gave scoped PASS for the implementation (15 scored cases and one supplementary run) and the four-file documentation follow-up. The original Claude Opus 5.5 reviewer wrote fresh checks and shared the host and prior evidence. Remediation used the same model and cleared session as that reviewer. The two fresh rechecks supplied role separation for D035. REVISE and F1 (`INDEPENDENT_REVIEW.md`) · Remediation (`CS001_5_REMEDIATION.md`) · Recheck archive and decision (`checkpoints/CS001-5-CP03.md`) |
| **Contribution.** SRES `06c695709c3b07336bdac71e2affc9a97a8b6bdd` then `9e16cd316e5787f20a079ddf8cfefdafe0e115d1`, `b4e7464881b9194e5266acb7dc05d89a362e629a` and `f61a367273c73b19e2091a931c94a1c0d482d4d5`. | Initial Astra REVISE found gaps in the public recipe. Targeted PASS at `0f003697b52ae1d3ce3d0e1b2f5f027c3473a341` used a fresh clone and draft files on the shared host/toolchain. Targeted PASS at `5328037dbcb5f762584c4180dde59399a9d34518` covered the README correction to the original Apache-2.0 license. The exact public Rocq Skills head `044531faabeb5af45de05436ab670cb0e2567dae` has the reviewed CP03 tree `bcd8c57df9b6dd544d1b12489ff0e510c8f9268c`. CP04 author replay on that exact head observed the axiom-only FAIL (producer/caller 1/2), approved-float INCONCLUSIVE (2/2), supported int63 PASS (0/0) and legacy refusal. The CP04 replay and independent scoped recipe checks apply to the specified local toolchain. D036 records owner acceptance and submission. Initial review (`upstream/cs001-6/review/INDEPENDENT_REVIEW_06c6957.md`) · Recipe recheck (`upstream/cs001-6/review/INDEPENDENT_RECHECK_9e16cd3.md`) · License recheck (`upstream/cs001-6/review/INDEPENDENT_LICENSE_RECHECK_b4e7464.md`) · CP04 replay (`VALIDATION.md`) · [Public head](https://github.com/Sidrlabs/rocq-skills/commit/044531faabeb5af45de05436ab670cb0e2567dae) |

The initial CP06 A15 qualification at SRES
`1a9c098ce6cd544e481f64684e8107b0a6ee7402` matched all eight semantic
verdicts and exited 1 on four producer and two direct score misses because
the expectation omitted a library column. The auxiliary section observer's
qualified lookup exited 129. The separately frozen replay exited 0 and
matched 8/8 producer checks, 2/2 edge removals and the corrected auxiliary
control. These were scoring and setup failures. The replay isolates
`Case.ci_ind` and `Proj.mind` on the paired fixtures. The primitive projection
array retains a competing constructor path.
CP06 failures and replay (`checkpoints/CS001-4-CP06.md`)

The qualification record retains the original 398/408 assertions and the separate
16/16 corrected-pin replay. The ten original assertion failures came from stale C03
object approvals. The remediation rerun anticipated those failures, and the
independent implementation recheck inspected the raw refusals and corrected-pin
outcomes. The earlier upstream candidate has a distinct initial 11/12 versus
corrected 12/12 recipe-internal result for the native name spelling. The managed
sandbox failures and operational refusal remain recorded. None of these counts
measures all possible inputs. Matrix and
archive (`VALIDATION.md`) · Remediation
recheck (`checkpoints/CS001-5-CP03.md`) · Upstream candidate
checks (`VALIDATION.md`)

## Conditional formal results and open obligations

At SRES `8c2d40363e8cbbeafdb130251a3ea609c9f2c61d`, FC-05 defines the verdict over
authenticated witnesses, completeness and nonempty operation scopes. PO-01a derives
PASS soundness if completeness establishes the exact intended units and their
denominator, with exhaustive, correct extraction and policy decisions. PO-01b derives that FAIL has a true scoped
violation if every accepted witness is sound, and preserves such a witness as sound
information grows under fixed bindings. PO-01c derives conditional completeness for
the aggregate status when evidence is exact and exhaustive, with explicit gap
outcomes for unresolved checks. PO-01d gives the exit/report projection assuming
sound transport, wrapper and caller. PO-03 also gives an abstract finite work-list
argument under correct keys, exhaustive successor enumeration and processing
until the pending work is exhausted. These are paper arguments. No mechanized
statements, verification command/output, admitted goals or added axioms are recorded. The correspondence from the real implementation to these premises
remains external.
FC-05 (`FORMAL_CONTRACT.md`) ·
Proof obligations and verification status (`PROOF_OBLIGATIONS.md`)

The trusted base includes pinned Rocq compiler, kernel, checker, loader and OCaml
interfaces, the adapter and caller, the manifest and policy authority, reviewed
admission decisions, filesystem and OS isolation, and hash integrity. The pinned
type renderer and schema define representation equality for policy fingerprints.
Validated report framing and current invocation bindings are premises when the
caller consumes those results.

PO-02 through PO-07 retain their implementation and qualification obligations for
discovery and ownership, stored dependency traversal, artifact and policy binding,
completeness and diagnostics, admission-class correspondence and profile
qualification. D031 settled the origin-agnostic FC-03 policy for future audits of
in-scope compiled `AX_OR_ADM`, including ordinary and generated admissions. The
separate historical literal C1 readings for C09 and C29 remain open.
D031 choices (`checkpoints/CS001-3-CP05.md`) ·
PO-06 (`PROOF_OBLIGATIONS.md`)

In particular, the accepted A15 metadata isolation leaves
array-exclusive reachability unexercised and FC-01 still requires all reached stored
projection types. Other unexercised boundaries include successful native queries on
an unpinned alternate, native name ambiguity, cancellation after nonempty partial
outer JSON and actual stored elimination `false`. The opaque alias evidence concerns
the checked full-object case with zero pending substitutions. Unsupported primitive
registrations stay incomplete.
FC-02 (`FORMAL_CONTRACT.md`) · D034
carry-forward (`checkpoints/CS001-4-CP07.md`) · D035 proof
status (`checkpoints/CS001-5-CP03.md`) · PR-head
limits (`VALIDATION.md`)

## Coverage, errors and costs

| Quantity | Supported scope |
| --- | --- |
| Static and runtime coverage | 44/44 pinned files were reviewed statically. The accepted synthetic set at SRES CP57 `2d046157a792fc163d87776d8e44ba6895ae72b7` contains 36/36 mandatory E3 variants with 24 fresh author replays and 10/11 E4 rows with nine fresh author replays and one optional deferral. The E5 dossier at `9009906248b62576c8c8aa70eabfb7eda3e227f8` records per-property and partial coverage. Package reviews include both read-only checks and selected independent runs. Population coverage, cross-version sensitivity and stochastic agent reliability are unknown. D021 excludes locked 9.1.1 runtime from the mandatory denominator. Static register (`FILE_REGISTER.tsv`) · CP57 (`checkpoints/CS001-2-CP57.md`) · Reproduction limits (`REPRODUCTION.md`) |
| False alarms and misses | The same E5 dossier records 100 primary E3 comparison dispositions: 55 FALSE_PASS, one FALSE_ALARM, ten ERROR_MASKED, 17 agree-clean, 16 agree-detect and one unclassified. Several comparisons project one variant under different frozen policies. C14 is an observed scanner false alarm under the frozen C1 policy. F1 gives a separate observed false witness and an inappropriate PASS in an intermediate repair. Case-wide false-alarm and missed-defect rates for either the tool or the audit method are unknown. The selected comparisons lack an independently labeled defect population and an exhaustive denominator. Comparison register index (`CLAIM_EVIDENCE_MAP.md`) · E5 counts (`REPRODUCTION.md`) · F1 review (`INDEPENDENT_REVIEW.md`) |
| Cost and causal attribution | As recorded in SRES `b74d5fe612b72cd26af5f9c6c74c28e36a8d8b1b`, the CS001.5 scored checks ran between 04:04:31Z and 04:05:28Z after preparation, including 30 producer calls and 194 native Rocq child commands. This interval excludes preparation and later archive readback. The final 203-scenario producer matrix had 408 invocations on its pinned revision. Total elapsed project effort, human labor, model tokens and cost per independently confirmed defect are unknown. Matched ordinary review was absent, so the relative cost and causal gain of contract extraction, reproduction, review or their combination are unknown. Independent check log (`INDEPENDENT_REVIEW.md`) · Matrix counts (`VALIDATION.md`) |

Public synthetic evidence under D023, the restricted E1 BLOCKED disposition, the
D024 exception for CP41, the optional import deferral, the separate historical C1
readings for C09 and C29, the exact locked CP30 9.1.1 runtime and D05b/D10 G5 carry
forward. Scope and method hypotheses for another domain are in the companion
proposal. Reproduction limits (`REPRODUCTION.md`) ·
Transfer hypotheses (`LESSONS_FOR_SRES.md`)

## Upstream record

D036 accepts SRES `f61a367273c73b19e2091a931c94a1c0d482d4d5` and the exact upstream
payload. SRES CP05 `b3e20dd54e538fc45af1dcd78086f24c0f389882` records that `sidrlab`
opened Rocq Skills PR #1 for SRES from
`Sidrlabs/rocq-skills:fix/compiled-rocq-assumption-audit` at
`044531faabeb5af45de05436ab670cb0e2567dae`, based on `LLM4Rocq/rocq-skills:main` at
`11cbe8807e6e572530bd56905e65b6861ec47dd3`. On **2026-12-12
23:21:21 UTC**, read-only GitHub checks found it open, ready for review, unmerged,
with zero conversation comments, zero inline review comments and zero submitted
reviews. Maintainer response was pending at that observation. D036 and submission
readback (`checkpoints/CS001-6-CP05.md`) · [PR
#1](https://github.com/LLM4Rocq/rocq-skills/pull/1) · CP01 status check and
reviewer questions (`checkpoints/CS001-7-CP01.md`)
