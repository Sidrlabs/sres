# E2 repair candidate for independent review

Reviewed candidate `4adf22f32f4441ef321bade7b19b7b3a93de2a0f`.
Revised candidate `23bd17b305b3e7853a7018d3583a37cbd42740eb`
(CP27). Its evaluator and version adapters are unchanged from the
CP26 implementation `b6486394d95b3301560130b3acbcb19f4b377405`.
The dossier is the subsequent CP28 commit in the existing
[draft PR #5](https://github.com/Sidrlabs/sres/pull/5). The revision
preserves the intervening CP22 review at
`a02d989f579b01b75db5a0d7e0567a7830c20b42` and the later
[independent REVISE report](E2_INDEPENDENT_REVIEW_4adf22f.md).
This is author evidence for a fresh independent disposition.

## Findings, changes and limits

| Finding | Repair and confirming control | Remaining limit |
|---|---|---|
| F1 · Incorrect stored-term closure | The probe walks each reachable canonical kernel declaration's stored type and available body via `Constr.iter`. It follows `Case` and `Proj` inductive metadata in addition to term children. The case walk includes the return predicate even for empty matches. Opaque bodies are forced using Rocq's opaque access; concrete definitions behind nonfunctor sealed signatures are read from their implementation. R-F1-motive and R-F1-type check exact witness sets. R-F1-import traverses an import and two `Qed` bodies. R-F1-unused checks exclusion of unreachable axioms and bypasses. R-F1-partial checks that an authenticated axiom remains FAIL with incomplete examination. | The property remains closure of compiled stored terms. When a reached field cannot be located in a supported concrete structure, an opaque body cannot be recovered, or the theory is unsupported, the relevant property is incomplete. The probe does not infer erased source dependencies. The checker summary is only a cross-check for object/inventory findings. |
| F2 · Artifact binding used fresh resolution alone | Queries start with `-noinit`, subscribe to Rocq's successful `FileLoaded` event and load the Prelude explicitly. The probe joins the event filenames to the loaded canonical library list and re-resolves the exact names. The host checks those paths and SHA-256 against planned trusted or fresh project pins and verifies the complete observed ordered map. K09/K09p/K14/K14-unpinned distinguish type mismatch, provenance mismatch, allowed provenance and unknown provenance. R-F2-map/file/stale deliberately alter the host-side map row, loaded filename row or expected digest. | The fixed, nonconcurrent workspace and locked CI files are trusted to remain stable through capture and hashing. The negative controls are injected evidence mismatches. They do not simulate concurrent file replacement. |
| F3 · Environment flag coverage | P3_E measures startup and authenticated successful query snapshots under fixed CLI flags. Source admission is an exact reviewed digest check. The bracketed guard, positivity and universe controls remain admissible and are checked in P3_M/P3_T. R-F3-transient tests indices mode on and off on 9.3.0. The 9.1.1 variant R-F3-transient-91 uses Guard Checking and restores it before the declaration. Both sources are outside the admission manifest. The expected clean-scope result is `INCONCLUSIVE(SOURCE_FLAGS_UNREVIEWED)` for P3_E while the other four properties pass. K10-empty and K16 retain independent environment semantics. | The snapshots do not observe arbitrary source phase state. A scored claim about other build-time flags needs corresponding evidence and an approved admission rule. |
| F4 · Framing and semantic completeness | ORACLE_SPEC §6 specifies the `SRES2` encoding, mode/unit framing, record arities, row count and binding checks. K15 negative controls exercise an extraneous line, truncation, missing row with original count and corrupted encoding. F1 regressions test semantic coverage independently of valid framing. | The pinned query producer and process capture are trusted. Correct framing alone cannot prove completeness of a declaration or term walk. |

R-F1-motive must yield `FAIL / FAIL / FAIL / FAIL / PASS`. P2 must
contain exactly `SresFixture.Motive.stop` and
`SresFixture.Motive.omitted` as `AX_OR_ADM`. P3_T must contain exactly
`GUARD SresFixture.Motive.loop`. The paired `control` keeps just
`omitted` and `loop`. The independent witness can be checked against
the old native output and stored input in the supplied review archive.
The current native printer remains a separate transcript: agreement
or disagreement with its projection cannot authenticate the revised
stored-term closure.

The two module paths are deliberately separate. Inventory still
counts only supported owned declarations. Target examination follows
references from T, including through imports outside M, so unrelated
records in an imported checker context cannot fail P2 or P3_T. A
reached `Declare Module` field in R-F1-partial leaves P3_T incomplete.
Its separate `w` witness still establishes P2 FAIL with no claim of
complete examination.

Primary source anchors, inspected 2026-12-03: Rocq
`kernel/constr.ml` (`iter` and case fields),
`vernac/vernacinterp.ml` (`fs_intern` and `FileLoaded`),
`vernac/library.ml` (compiled library registry), and
`vernac/assumptions.ml` (original evidence path and empty-match
shortcut). The installed source and interface files correspond to the
toolchains recorded in the logs.
[Rocq V9.3.0 source](https://github.com/rocq-prover/rocq/tree/V9.3.0) ·
[Rocq V9.1.1 source](https://github.com/rocq-prover/rocq/tree/V9.1.1)

## Test chronology

CP24 `a42adbf629f7cf79eec2baabccaafd41c973585a` matched 39/39 local
predictions and 1/1 separate fresh-object replay. The initial 9.1.1
[CI run](https://github.com/Sidrlabs/sres/actions/runs/47022096221)
verified the existing environment lock and stopped before running
cells because `DirPath.Map` was unavailable. The
[raw local run](e2/evidence/revise-primary-r1.json.gz),
[fresh replay](e2/evidence/revise-motive-r1.json.gz) and
[CI failure excerpt](e2/evidence/revise-ci-r1.log) are retained. The
same commands below with run IDs without the `-r3` suffix produced
the CP24 local evidence. CP25 switched to OCaml collections common
to both APIs. Its [local full](e2/evidence/revise-primary-r2.json.gz)
and [motive replay](e2/evidence/revise-motive-r2.json.gz) passed; the
[second locked CI attempt](https://github.com/Sidrlabs/sres/actions/runs/47022389672)
again stopped before executing cells, this time on the different
`Struct` payload representation in 9.1.1.
[Second failure excerpt](e2/evidence/revise-ci-r2.log).
CP26 puts the representation difference in the version-specific
accessors. The compile-only 9.1.1 interface check is recorded in
CP26; only the locked CI provides the control runtime evidence.

The [first 9.1.1 runtime run](https://github.com/Sidrlabs/sres/actions/runs/47022660347)
matched 37/38 predictions, including all 29 original controls and all
F1/F2 regressions. The recorded mismatch is F3: the 9.1.1 build
warned about `Set Indices Matter` and exited 1 on
`Test Indices Matter`. The [raw runtime record](e2/evidence/revise-ci-r3.json.gz)
preserves it. CP27 predeclared a transient guard checking control
specific to 9.1.1 and retains the original 9.3.0 indices case. All 39
primary input manifests and registered expectations are unchanged.
The published engine and adapters are identical to CP26.

## Replay commands

Run from `case-studies/CS001-rocq-skills/e2`. Select fresh run IDs when
replaying. No toolchain, Stdlib package or Rocq Skills source was changed.

```sh
python3 run_calibration.py e2-revise-primary-r3 --version 9.3.0 --switch lsm \
  --stdlib .work/stdlib-build/stdlib-9.2.0/theories
python3 run_calibration.py e2-revise-motive-repeat-r3 --version 9.3.0 --switch lsm \
  --stdlib .work/stdlib-build/stdlib-9.2.0/theories --only R-F1-motive
# CP27 spot replay after selecting the 9.1.1 fixture separately
python3 run_calibration.py e2-revise-cp27-smoke --version 9.3.0 --switch lsm \
  --stdlib .work/stdlib-build/stdlib-9.2.0/theories --only R-F1-motive R-F3-transient
```

The driver uses `opam exec --switch=lsm -- rocq compile -q -boot`
and `opam exec --switch=lsm -- rocq check -boot -silent -o` with the
recorded mappings, applies `-noinit` to probe queries, and logs the
literal argv, cwd, generated inputs, timings, output and exit status.
The existing workflow ran `bash infrastructure/rocq/preflight.sh 9.1.1`
with `E2_CONTROL=1`. The locked job staged the recorded corpus and
invoked `python3 run_calibration.py ci-control --version 9.1.1`.
K13 is absent from that control by D021. None of these commands runs E3.

## Final observed results

| Run | Tested SHA and environment | Matches | Cell commands | Driver exit |
|---|---|---:|---:|---:|
| [Primary](e2/evidence/revise-primary-r3.json.gz) | CP26, Rocq 9.3.0, OCaml 5.4.1, workspace Stdlib 9.2.0 | 39/39 | 207 | 0 |
| [Fresh motive replay](e2/evidence/revise-motive-r3.json.gz) | CP26, same toolchain, independent process and new objects | 1/1 | 6 | 0 |
| [CP27 primary spot replay](e2/evidence/revise-cp27-smoke.json.gz) | CP27, same local toolchain | 2/2 | 12 | 0 |
| [Locked control](e2/evidence/revise-ci-r4.json.gz) | CP27, Rocq 9.1.1, OCaml 4.14.2+flambda, Stdlib 9.0.0 | 38/38 | 201 | 0 |

[CI run 47023079097](https://github.com/Sidrlabs/sres/actions/runs/47023079097)
used the existing locked image and verified the environment lock and
effective confinement. The extracted evidence matched the emitted
SHA-256 `32560f16f2b3c9d72da281862392fbdff029bf3bef9174d7d03640f857841782`.
The revised [case matrix](e2/REVISED_CALIBRATION_MATRIX.tsv) records
each vector and subprocess exit sequence. The
[revised digest manifest](e2/REVISED_CANDIDATE.sha256) anchors the raw
logs and code. Inputs in the final runs were compared by SHA-256 to
each tested commit. The recorded library/tool pin change lists were
empty. The original CP18 fixtures, expectations and calibration logs
are preserved.

Both versions and the fresh primary replay produced the required
motive vector and exact P2/P3_T witness sets. Each of its six Rocq
commands exited 0. The partial graph retained the known P2 witness
while P3_T was inconclusive. The unrelated target retained P2 and
P3_T PASS despite P3_M FAIL. The 9.1.1 F3 variant's actual compile
output was `Guard Checking is off` then `Guard Checking is on`, with
a zero exit and P3_E inconclusive as preregistered. The 9.3.0 indices
variant likewise observed the on/off transition and P3_E inconclusive.
The 9.1.1 K13 cell remains out of scope. The matched vectors include
expected adverse outcomes.

## Gates for E3

- Freeze the exact scored source and subject bytes, paths and relevant
  permissions, ordered D, inventory M, targets T, complete discovery,
  logical-to-physical map, toolchain and dependency pins, argv,
  expected witnesses, comparison reference, version and property for
  each cell. A valid empty scope requires evidence of discovery.
- Establish source admission and applicable startup/query flags. If a
  claim concerns source-phase settings, add suitable evidence in its
  cell protocol. Carry unsupported or unavailable graph, inventory,
  toolchain and discovery cases as incomplete or BLOCKED.
- Freeze every relevant policy binding by canonical name, rendered
  type, declaring path and digest. Strict and classical have direct
  calibration. Each broader documented list and each alternate reals
  or extensionality policy needs its own version-specific interpretation
  and evidence. Resolve the `Rdefinitions` interpretation. Restrict a
  cell's policy only with independent justification that omitted
  members are irrelevant, or leave the comparison BLOCKED.
- Independently review the repaired SHA and exact scored manifest and
  obtain the owner's freeze and execution decision. There are no
  scored E3 results or upstream changes.
