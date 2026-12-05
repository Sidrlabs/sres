# Independent technical review of the CS001 E2 Rocq oracle

**Reviewed SHA `4adf22f32f4441ef321bade7b19b7b3a93de2a0f` · Verdict `REVISE`**

The verdict applies to the public synthetic E2 candidate under D021 and D023, with Rocq 9.3.0 as primary and the reduced Rocq 9.1.1 control. The recorded calibration matches are reproducible within their stated cases. The 9.3.0 oracle nevertheless gives a false `P3_T PASS` for a compiled reference to a guard-bypassed definition and omits another assumption from the `P2` record set. The complete dependency claim in the specification requires revision or a demonstrable restriction before it can support E3. Inventory results for the calibrated constructs, the strict and classical identity controls, and the measured startup flags retain their bounded evidentiary value. The owner decides protocol freeze and E3 authorization.

The local branch was `research/cs001-rocq-skills-reproduction` at the requested SHA. A live ref check put both the remote branch and the draft PR head at `a02d989f579b01b75db5a0d7e0567a7830c20b42` on 2026-12-03. This review covers the requested SHA. The subject is the public Rocq Skills commit `11cbe8807e6e572530bd56905e65b6861ec47dd3`. A read-only fetch of its scanner bytes produced Git blob `4c698209e712b45d46e4e8e2fbc3d687151bb7e4`. The Rocq releases endpoint listed 9.3.0 as latest stable on the review date. [Reviewed commit](https://github.com/Sidrlabs/sres/commit/4adf22f32f4441ef321bade7b19b7b3a93de2a0f) · [Draft PR #5](https://github.com/Sidrlabs/sres/pull/5) · [Pinned scanner](https://github.com/LLM4Rocq/rocq-skills/blob/11cbe8807e6e572530bd56905e65b6861ec47dd3/plugins/rocq/lib/scripts/check_axioms.sh) · [Rocq 9.3.0 release](https://github.com/rocq-prover/rocq/releases/tag/V9.3.0)

## Oracle findings

### F1 · Major · The structured closure can omit compiled dependencies

The specification defines closure through stored types and bodies, including opaque bodies. The target probe delegates it to `Assumptions.assumptions`. The Rocq implementation takes a special branch for a non-dependent match with no constructors whose scrutinee is a bodyless constant. That branch records the scrutinee and stores the result type for printing, without visiting the result type for its own dependencies. Both E2 adapters delegate to the native engine. The same branch is visible in the 9.1.1 source. The counterexample was executed twice on 9.3.0. [Oracle specification §2](ORACLE_SPEC.md#2-formal-model) · [Target probe](e2/probe.ml#L100-L118) · [9.3 adapter](e2/api_93.ml#L8-L12) · [9.1 adapter](e2/api_91.ml#L5-L7) · [Rocq 9.3.0 traversal](https://github.com/rocq-prover/rocq/blob/V9.3.0/vernac/assumptions.ml#L227-L245) · [Rocq 9.1.1 traversal](https://github.com/rocq-prover/rocq/blob/V9.1.1/vernac/assumptions.ml#L233-L251)

```coq
Axiom stop : False.
Axiom omitted : Prop.
Unset Guard Checking.
Fixpoint loop (n : nat) : nat := loop n.
Set Guard Checking.
Definition forget (_ : Prop) (_ : nat) : Prop := True.
Definition t : True := match stop return forget omitted (loop O) with end.
Definition control : forget omitted (loop O) := I.
```

In both fresh builds, `Print t` showed `forget omitted (loop O)` in the stored match motive. The native printer reproduced that expression in the explanation attached to `stop`, while the structured closure for `t` emitted only `AX_OR_ADM stop`. `P3_T` returned `PASS` with complete examination, despite the reference to `loop`. `P2` returned `FAIL` for `stop` and omitted `omitted`. The paired target `control` puts the same expression in a declaration type and produced both `AX_OR_ADM omitted` and `GUARD loop`. The aggregate C3 for `t` remained `FAIL` because of `stop`. This is an observed false PASS for P3_T and an incomplete P2 witness set, with no observed false C3 PASS in this case. [Reviewer evidence, `r1.json.gz` and `r2.json.gz`](e2/evidence/review-4adf22f.tar.gz)

**Closure condition.** Either account for the omitted references, including in transitively reached bodies, or restrict and verify the admitted compiled dependency graph and report affected properties as incomplete when that restriction cannot be established. Recalibrate against the counterexample and paired target on each version that will score those properties. If the owner instead adopts the native printer's reported projection as the reference, revise the specification and the E3 claims to name that narrower property. The existing printer transcript is a useful cross-check on what the API reports, with a shared closure engine.

### F2 · Moderate · Artifact binding observes resolution under a fixed load path

The fixed runner stages exact source copies into a new directory and hashes them. It checks that each project `.vo` is absent before compile, checks the source hash again afterward, and records the emitted object's SHA-256. The recursive checker runs before inventory or target verdicts. The probe emits loaded logical names and paths obtained by a fresh `Loadpath.locate_absolute_library` lookup. Python checks each path and SHA-256 against the project or dependency pins and requires every staged library in the query. The recorded `loadpath` rows are parsed but never compared against an independent ordered map. Rocq also exposes `Library.library_full_filename`, which consults the filename registered when the object was interned. The existing evidence establishes the binding in the fixed and unchanged runner layout. It does not exercise a divergence between loaded filename and subsequent resolution. [Specification §§4–5](ORACLE_SPEC.md#4-policy-π-explicit-versioned-decided-before-running) · [Probe paths](e2/probe.ml#L48-L56) · [Binding](e2/oracle.py#L118-L132) · [Staging and object checks](e2/oracle.py#L223-L326) · [Rocq path lookup](https://github.com/rocq-prover/rocq/blob/V9.3.0/vernac/loadpath.ml#L224-L261) · [Rocq filename registry](https://github.com/rocq-prover/rocq/blob/V9.3.0/vernac/library.ml#L139-L147)

K09p and K14 used the exact same canonical name and normalized type, `forall P : Prop, P \/ ~ P`. K09p resolved to a fresh synthetic object under the shadow `Stdlib` root with digest `2ea8bc2394a3246aaa628391ff9cdbcc32e73031456bb35c032bd4db565e3f60`. K14 resolved to the workspace Stdlib object under the separately pinned root with digest `3da454c243a5ad09cb3b6015e8ac6337571c407571f51bf7a9ae748ee7dc1013`. The decisions were `PROVENANCE_MISMATCH` and `ALLOWED`. K09 returned `TYPE_MISMATCH` and K14-unpinned returned `PROVENANCE_UNKNOWN` with P2 inconclusive. Substituting a wrong expected hash for K02-import at the same path in a reviewer-only host check returned `ARTIFACT_STALE`. A short assumption name cannot match the allowlist, which compares the full canonical name. The additional target `Opaque.t` was rejected with `TARGET_NOT_FOUND` even though it used a qualified suffix. The exact target check uses Rocq's global path. Dependencies use canonical kernel names. [Policy and target checks](e2/oracle.py#L153-L207) · [Target resolution](e2/probe.ml#L90-L118) · [Reviewer evidence](e2/evidence/review-4adf22f.tar.gz)

**Closure condition.** Freeze an independent, ordered logical-to-physical map with source and object digests, unique resolutions, read-only dependency objects during the run, and the same compile/query/checker mappings. Verify the observed map and the registered loaded filenames as well as the resolved paths when stating object identity beyond the existing fixed layout. A discrepancy must preclude a clean verdict. K14's normalization and bindings are version-local.

### F3 · Moderate · P3_E measures snapshots

The separate startup query measures the effective supported flags even with empty scopes. K16 confirmed that the allowed experimental input `-impredicative-set` yields P3_E and C3 `FAIL` with empty P1, P2, P3_M and P3_T. The runner additionally accumulates nonstandard values from successfully parsed and bound evidence queries. A failed target query can coexist with a clean startup measurement, as in K12 and K15. Rocq source commands execute in other processes. In a reviewer-only `Mode.v`, `Set Indices Matter.` preceded a simple definition and `Unset Indices Matter.` followed it. The evaluator returned five PASS verdicts. A separate compile with inline `Test Indices Matter.` confirmed `on` then `off`. This reproduces the documented snapshot boundary. An initial `Print Typing Flags <name>.` diagnostic failed with exit 1 and is retained in the archive. The successful inline option test exited 0. [Validation limits](ORACLE_VALIDATION.md#implementation-and-claim-limits) · [Flag baseline](e2/oracle.py#L13-L18) · [Effective query flags](e2/oracle.py#L263-L288) · [P3_E reduction](e2/oracle.py#L350-L359) · [Rocq indices option](https://github.com/rocq-prover/rocq/blob/V9.3.0/vernac/vernacentries.ml#L2038-L2045) · [Reviewer flag evidence](e2/evidence/review-4adf22f.tar.gz)

**Closure condition.** Define P3_E as a startup and successful-query snapshot property for a source-restricted executor, with a reviewed rule for in-file theory changes. Any cell making a claim about build-time effective settings needs build-time evidence or an explicit scope adjustment. Preserve the K04–K06 treatment of stored local checking bypasses in P3_M and P3_T.

### F4 · Minor · Framing checks transport structure

The host requires exact framing, UTF-8, allowed tags, arity, and producer-declared row count. K15 tests an unknown line, truncated frame, dropped row with the original count, and corrupt encoding. All produced incomplete P2/P3_T. In a reviewer-only test I removed the K02-import dependency row and recomputed the footer. Parsing and binding then succeeded and P2 changed from `FAIL` to `PASS`. This host test used a deliberately altered transcript. The unchanged Rocq query produced the correct dependency. Framing assumes a trusted producer and capture path, and cannot establish that the producer emitted every semantic dependency. F1 illustrates semantic incompleteness without altering the frame. [Parser](e2/oracle.py#L57-L89) · [Built-in fault injection](e2/oracle.py#L210-L220) · [Reviewer parser check](e2/evidence/review-4adf22f.tar.gz)

**Closure condition.** Specify which malformed and missing-data cases the parser detects, retain the pinned probe and capture path in the trusted base, and align specification §6 with the actual structured protocol. Attribute semantic completeness to the validated enumeration or traversal and its scope.

## Property assessment

| Property | Evidence and applicability |
|---|---|
| P1 | The probe walks concrete full structures, inspecting each constant's body for `Undef` and each mutual inductive as one block. Nested concrete entries are included. A separate recursive `rocq check -o` supports reconciliation of local axiom and three bypass witness sets, rather than supplying an independent count of all declarations. K07's signature fields are outside global inventory. K08's unused nested axiom is inside inventory while absent from an unrelated target. K02-import and K13 show why the checker context's imported entries are filtered from P1. The reviewer `Include` control counted the original axiom once under `A.a` even when reached through `B.a`. This supports the tested case of canonical ownership, with deliberate limits on module forms. |
| P2 | K02-import traversed an imported axiom through an opaque proof, with P1 clean for the importing library. K03 recovered the admitted lemma as `AX_OR_ADM`. The kernel interface groups explicit axioms and admissions. K14 isolates authentication of a reported allowed assumption. F1 limits completeness of the reported closure and of witness lists used for partial-detection comparisons. Full `.vo` compilation and recursive checking support opaque evidence in the exercised environments. Rocq's traversal handles an inaccessible opaque body as absent, so this does not extend to partial objects or other compilation modes. |
| P3_M | K04–K06 independently produced local guard, positivity and universe violations. P3_M reads stored flags on declarations and reconciles those three categories with the checker. K17 and K17-witness demonstrate incomplete inventory across unsupported boundaries, with a known P1 witness preserved where available. Arbitrary theories and other local flags require dedicated validation. |
| P3_T | K04–K06 produced the corresponding target-closure violations without making P2 fail. This validates positive detection of those three witnesses on the tested routes. The F1 target demonstrates that absence of a native bypass record does not suffice for complete stored-term traversal. |
| P3_E | K10-empty and K16 validate an independent startup flag observation for the fixed runner. The version-specific set includes 9.3.0 elimination checking and a smaller 9.1.1 set. F3 gives the boundary for source-phase settings. |

The inventory deliberately reports incomplete evidence for functor bodies, sealed or abstract modules, algebraic module aliases and applications. The reviewer combined fixture yielded incomplete P1 and P3_M. Its instantiated target's reported closure was clean. That single target demonstrates availability of the native target query and leaves general functor or sealed-module closure unvalidated. K17-witness returned P1 `FAIL` with examination coverage zero for its one inventory unit and with unknown declaration count. Missing authenticated witnesses leave incomplete inventory inconclusive. [Inventory traversal](e2/probe.ml#L58-L88) · [Checker reconciliation](e2/oracle.py#L364-L403) · [Opaque access](https://github.com/rocq-prover/rocq/blob/V9.3.0/vernac/assumptions.ml#L202-L210) · [Reviewer module evidence](e2/evidence/review-4adf22f.tar.gz)

Treating K13's `INDICES` record as diagnostic is justified in the pinned ordinary 9.3.0 session. `Rtotal_order` reported the expected `sig_forall_dec` and `functional_extensionality_dep` plus `Corelib.Init.Logic.eq` relying on indices not mattering. The environment flag was `indices-matter=false`. Rocq records that dependence separately and suppresses it in the ordinary printer in that mode unless all assumptions are requested. The recursive checker also listed `sig_not_dec` in the wider loaded context. It did not occur in the target's reported closure. The preregistered violation categories were guard, positivity and universes. R1 counted the indices record as a bypass and R2 revised that interpretation after observing K13. The original mismatch remains evidence of that change. General theory changes are subject to F3 and the versioned flag policy. [CP19](checkpoints/CS001-2-CP19.md) · [9.3 adapter](e2/api_93.ml#L3-L17) · [Rocq 9.3.0 assumption collection](https://github.com/rocq-prover/rocq/blob/V9.3.0/vernac/assumptions.ml#L443-L454) · [Rocq 9.3.0 printer](https://github.com/rocq-prover/rocq/blob/V9.3.0/printing/printer.ml#L679-L693)

## Saved evidence and preregistration

All 44 entries of `e2/FREEZE_CANDIDATE.sha256` verified with exit 0 from the case directory. The reviewed Git SHA also anchors the scope and checkpoint documents. CP18, `6721d6ee59a405a477573ea0584dcb524d95204d`, precedes the retained runs in Git history. The fixture and `calibration.py` trees are byte-identical between CP18 and CP21. I recomputed the per-cell matches from the CP18 definitions and the raw JSON property vectors, required causes and witnesses, and K16's C3 assertion. I checked the selected case lists, ordered build-source hashes and final evidence input hashes. All 59 executed TSV rows match the final raw vectors, C3, match status and exit lists. Its extra row marks 9.1.1 K13 `OUT_OF_SCOPE`. The 9.1.1-tested SHA `f4bc01931cc310f56f28eb16bb62f30f518848a7` and the review SHA contain identical executable E2 inputs. [CP18](checkpoints/CS001-2-CP18.md) · [Freeze manifest](e2/FREEZE_CANDIDATE.sha256) · [CP21](checkpoints/CS001-2-CP21.md) · [Calibration matrix](e2/CALIBRATION_MATRIX.tsv)

| Record | Matched cases | Cell commands | Verdict counts in order PASS / FAIL / EMPTY / INCONCLUSIVE |
|---|---:|---:|---:|
| Local R1, 9.3.0 | 28/30 | 155 | 91 / 23 / 12 / 24 |
| Local R2, 9.3.0 | 30/30 | 155 | 92 / 22 / 12 / 24 |
| Local R3, 9.3.0 | 30/30 | 155 | 92 / 22 / 12 / 24 |
| Locked CI R2, 9.1.1 | 29/29 | 149 | 88 / 21 / 12 / 24 |

The two R1 mismatches are preserved. K12-dep's compile exited 1 with `Unable to locate library` and was classified `BUILD_FAILED` before the diagnostic mapping recognized that wording. K13's P3_T was `FAIL` in R1 because of the standard indices record. The final vectors include affirmative and adverse outcomes across five properties. `30/30` and `29/29` count agreement with predictions. [Local R1](e2/evidence/local-r1.json.gz) · [Local R2](e2/evidence/local-r2.json.gz) · [Local R3](e2/evidence/local-r3.json.gz)

I retrieved the original logs for CI job `143925041474` on run `47009990876`. The job checked out `5118f6b8c11ad72452e0e4eadb6158bb3b3b32e5` and failed compiling the probe at the unsupported `~ignore_kw` label before any K cell. CP20 moved registration to the version-specific adapters and enabled the thread switch. The failure is visible in the retained excerpt. [First 9.1.1 job](https://github.com/Sidrlabs/sres/actions/runs/47009990876/job/143925041474) · [CI R1 excerpt](e2/evidence/ci-r1-excerpt.log) · [CP20](checkpoints/CS001-2-CP20.md)

For run `47010300486`, I fetched job `143926106760` directly, decoded its 103 `SRES_E2_EVIDENCE` lines with `base64 -d`, ran `sha256sum`, and compared the recovered gzip with the repository copy using `cmp` (exit 0). Both hashes matched the job's printed `9afacea662c46abbde31134875cae4568985f9731f80ec2dbfbde463dfb205e1`. The log shows the locked image `rocq/rocq-prover@sha256:9a1e969649a3cc3c6f310d5be5a842e2187384560337c6c0807aba9f8565efba`, Rocq 9.1.1, OCaml 4.14.2+flambda and Stdlib 9.0.0. The decoded set equals CP18's `CONTROL`. K13 is explicitly primary-only under D021 and absent from the control result. The evidence supports this environment combination and sample. No new 9.1.1 job was required for this review. [Final 9.1.1 job](https://github.com/Sidrlabs/sres/actions/runs/47010300486/job/143926106760) · [Recovered CI evidence](e2/evidence/ci-9.1.1.json.gz) · [D021 version policy](VERSION_POLICY.md)

## Independent executions on Rocq 9.3.0

I used the current workspace Stdlib 9.2.0 build and the existing `lsm` switch. Rocq and OCaml reported 9.3.0 and 5.4.1 under UID 1000 on Arch Linux with Python 3.14.10. All 272 library path/digest pins matched the saved local R3 map and the change check was empty. All eight setup commands and the following driver exited 0. The driver recorded 110 per-cell commands and matched 22/22 predictions. There were no random inputs or seeds.

```bash
cd case-studies/CS001-rocq-skills/e2
python3 run_calibration.py reviewer-e2-primary --version 9.3.0 --switch lsm \
  --stdlib .work/stdlib-build/stdlib-9.2.0/theories --only \
  K02-import K03 K04 K05 K06 K09 K09p K10-empty K12 K12-build K12-dep K13 \
  K14 K14-strict K14-unpinned K15-unknown K15-truncated K15-missing-row \
  K15-corrupt K16 K17 K17-witness
python3 .work/reviewer-e2-challenges/challenge.py r1
python3 .work/reviewer-e2-challenges/challenge.py r2
python3 .work/reviewer-e2-challenges/check-mode.py flags
```

The per-cell exit lists are in command order. The compact vectors are ordered P1 / P2 / P3_M / P3_T / P3_E, with **P** for PASS, **F** for FAIL, **E** for EMPTY and **I** for INCONCLUSIVE.

| Local calibration cells | Vector | Rocq subprocess exits per cell | Evidence |
|---|---|---|---|
| K02-import | P F P P P | 0 0 0 0 0 0 0 | `Opaque.a` through `Qed`, outside inventory |
| K03 | F F P P P | 0 0 0 0 0 0 | `Admitted.l` recorded as AX_OR_ADM |
| K04, K05, K06 | P P F F P | 0 0 0 0 0 0 | GUARD, POSITIVITY, UNIVERSES, respectively |
| K09, K09p | P F P P P | 0 0 0 0 0 0 0 | Type and provenance mismatch, respectively |
| K10-empty | E E E E P | 0 | Environment remains applicable |
| K12 | P I P I P | 0 0 0 0 1 | QUERY_ERROR |
| K12-build, K12-dep | I I I I P | 0 1 | BUILD_FAILED, DEP_MISSING, respectively |
| K13 | P F P P P | 0 0 0 0 0 0 | Two axioms and the indices diagnostic |
| K14 | P P P P P | 0 0 0 0 0 0 | Authenticated Stdlib `classic` |
| K14-strict | P F P P P | 0 0 0 0 0 0 | Same object disallowed by strict policy |
| K14-unpinned | P I P P P | 0 0 0 0 0 0 | PROVENANCE_UNKNOWN |
| K15-unknown, K15-truncated, K15-missing-row, K15-corrupt | P I P I P | 0 0 0 0 0 | PARSE_INCOMPLETE after host-side injections |
| K16 | E E E E F | 0 | Impredicative Set, C3 FAIL |
| K17 | I P I P P | 0 0 0 0 0 0 | Unsupported inventory |
| K17-witness | F E I E P | 0 0 0 0 | Scoped axiom witness and incomplete inventory |

Both reviewer challenge drivers exited 0 and used fresh project directories. `Motive.t` returned **F F F P P**, with seven Rocq exits of 0 including the extra native print. `Motive.control` returned **F F F F P**, `Included.t` **F F P P P**, the combined sealed/alias/functor fixture **I P I P P**, and `Opaque.t` as a suffix target **F I P I P**. Each of those four cases had six Rocq exits of 0 per run. The flag and frame challenges are recorded in F3 and F4.

The [review evidence archive](e2/evidence/review-4adf22f.tar.gz) has SHA-256 `60a57835db61216f2d2de86b0344ee53439730277f22573352cfd8acde099deb`. It includes the synthetic sources, the replay scripts, and raw argv, cwd, source and object hashes, stdout, stderr, timings, and exit codes. The calibration uses `opam exec --switch=lsm -- rocq compile -q -boot` with the explicit Corelib/project mappings, adding the selected Stdlib mapping and theory option where applicable. Independent object checking uses `opam exec --switch=lsm -- rocq check -boot -silent -o` with the same declared mapping. The native print commands and environment inspection are in the same records.

## Conditions on the proposed E3 cells

**E3-1 · Gate condition · Exact scopes and bytes.** The table in the experiment protocol is a selection of variants. E2 executed K inputs. For every scored variant, freeze the source bytes, input paths and relevant permissions, ordered D, M, exact T, logical and physical path map, subject argv, policy, comparison reference and applicable properties. Capture discovery against a declared scope before handing it to the evaluator. The current runner accepts explicit lists, has no directory discovery input, and cannot infer the difference between an accidentally missing scope and an intentionally empty one from those lists. C19c and C23 need that distinction. [Experiment protocol §§1–2](EXPERIMENT_PROTOCOL.md#scope-and-measurements) · [Case matrix §3](CASE_MATRIX.md#3-script-cases) · [Explicit scope input](e2/oracle.py#L223-L254)

| Proposed cells | Calibrated basis and remaining condition |
|---|---|
| C01, C02, C03 including both argv | K01/K02/K14 support the clean, direct and classical identity controls. Freeze the exact simple targets and both C02 policies. Apply F1's closure condition to C3 including clean verdicts and complete witness comparisons. Record report-only exit independently of script semantics. |
| C04, C05a–c, C20, C21 | P1 for plain axioms and clean libraries and the empty-target distinction have K evidence. Freeze the exact C05b Instance, Fixpoint and Program variants and validate their resulting declarations and scopes. Confirm the deliberately prefixed C05c header. Freeze C20's nonempty file inventory and genuine empty T, and C21's complete two-file discovery and C2 manifest. The reduced control includes C04 and C21 only from this group. |
| C08, C08d, C09, C10 | K02-import, K03 and K04 provide the direct basis. Freeze the file-versus-project M values against the dependency-complete D for C08/C08d. Record the interpretation of admission before any C1 comparison for C09. Keep the P3_T guard witness and P3_E snapshot separate for C10. Apply F1 to the scored target scopes. |
| C06, C06c, C06b, C07 | K09/K09p/K14 and the concrete nesting controls support canonical-name and provenance decisions. Freeze the rename pair with identical surrounding fixture and scanner argv. Validate C07's concrete module ownership and compiled use of `M.classic`. The 9.1.1 selection includes C06, C06c and C07. |
| C11, C12, C13, C14, C15a/b, C16 | K07 gives direct evidence for the plain unused module-type signature in C14. The others need checked fixture syntax and the actual resulting owned declarations. For C15a/b pin the warning and its exact override per selected version. Verify C16's discharged binder and target from compiled evidence. The 9.1.1 selection includes C11, C14, C15a/b and C16 from this group. |
| C17, C18, C19a–d, C22, C23 | K12-build and K12-dep support the two compile error classes once exact C17/C18 inputs are fixed. C19a/b are CLI observations. C19c needs a declared nonempty manifest and an observed discovery mismatch. C19d requires observed successful empty discovery before applying the K10-empty semantics. C22 needs a preflight decision for the invalid extension. C23 needs observed non-root readability and error accounting. K15 exercises query response faults. The reduced group includes C17, C18, C19d and C22. |

**E3-2 · Gate condition · Per-cell policy bindings.** The current host accepts strict, classical and the deliberately unbound calibration mode. Each SKILL, formalize, axiom-eliminator, script, extended or reals comparison needs its own frozen interpretation and applicable canonical name, normalized rendered type, declaring path and digest for that environment. An independently supported restriction to the relevant members can suffice for an exact cell if the omitted entries are shown irrelevant. Otherwise leave the affected comparison BLOCKED. K13 identifies actual reals dependencies under strict policy. It does not supply broader approvals or a 9.1.1 characterization. Resolve the axiom-eliminator `Rdefinitions` interpretation before using it. In the proposed policy table, describe the empty projection for lemma names as their contribution to the allowlist. For example, Stdlib `NNPP` uses `classic` and `functional_extensionality` uses `functional_extensionality_dep`. Their transitive closure can contain assumptions. [Proposed policy bindings](EXPERIMENT_PROTOCOL.md#policy-projection) · [Policy dispatch](e2/oracle.py#L230-L233) · [Stdlib 9.2.0 classical proof](https://github.com/rocq-prover/stdlib/blob/V9.2.0/theories/Logic/Classical_Prop.v#L22-L28) · [Stdlib 9.2.0 extensionality proof](https://github.com/rocq-prover/stdlib/blob/V9.2.0/theories/Logic/FunctionalExtensionality.v#L26-L34)

## Independent role and remaining verification

I reviewed the pinned candidate in a separate Codex session after implementation, with access to the author's documents, expectations, and saved logs. The author is recorded as Codex GPT-6.2-sol. This is same-family AI review and the primary replay shares the existing toolchain and Stdlib build. The reviewer fixtures and counterexample were developed in this session. The retained original CI job provides a separate execution environment. The Rocq kernel, checker, closure implementation, OCaml compiler and loaded libraries remain part of the trusted base. This is an empirical and source-based assessment.

The 9.1.1 runtime result for the new counterexample remains unverified. I inspected its tagged traversal source and used the recovered CI bytes for the preregistered 9.1.1 cells. General module completeness, alternative load-path resolutions, behavior with partial objects or exotic theory extensions, and the extended policy bindings are outside the demonstrated scope. Exact C fixtures and E3 outcomes remain pending. E3 execution, changes to the subject or switch, and publication decisions are outside this review.
