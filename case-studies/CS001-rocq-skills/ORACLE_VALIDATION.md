# CS001.2 E2 oracle validation

**Historical CP21 record.** The independent review at
`4adf22f32f4441ef321bade7b19b7b3a93de2a0f` found a false P3_T PASS
in the former native closure. See the [REVISE findings](E2_INDEPENDENT_REVIEW_4adf22f.md)
and the [current E2 revision](E2_REVISION_REPORT.md) for that finding,
the repaired method, and the revised runtime evidence. The original
manifest verifies at CP21.

**Disposition:** author validation for independent technical review.
Evidence is calibrated only for the listed environments and fixture
constructs. Score patterns in this document are oracle outcomes on
synthetic inputs, with no scored Rocq Skills comparisons.

## Implementation and claim limits

A fresh build binds each declared source to the emitted object. A
separate Rocq checker process (`rocq check -o`, recursive checking without `-admit`
or `-norec`) independently checks the compiled objects and emits a
context summary. Queries load all declared objects under the same
explicit `-boot` load path and confirm the resolution of each loaded
library. Every loaded object is matched against a pinned path and
SHA-256. The initial trusted library map is prepared independently
of the project build and query. Authenticated provenance includes the
actual declaring library of a canonical kernel name.

| Property | Mechanism and validating controls | Applicability limit |
|---|---|---|
| P1 | Exhaustive traversal of each loaded kernel library's full structure. Inspect each constant body for `Undef`. Recurse into plain concrete nested structures. Cross-check against the checker context summary. K01–K03, K07, K08, K17 | Scope is named libraries and their compiled declarations. Skip signature-only fields. Functor bodies, sealed structures, abstract modules, aliases/applications and other algebraic structures trigger INCONCLUSIVE unless a separate witness is authenticated. |
| P2 | Rocq `Assumptions.assumptions` with the same opaque access and conversion state as `Print Assumptions`. Check qualified declaration, type, and artifact provenance. K01–K03, K08-self, K09/K09p, K13/K14 | Named closed globals resolved exactly through Rocq; AX_OR_ADM groups explicit axioms and admissions. Trust Rocq's reported closure for the covered logic and pinned environments. No normalization of arbitrary equivalent statements or support for open proof contexts. |
| P3_M | Per-constant and per-inductive-block stored guard/positivity/universe flags. Reconcile local records with checker output. K04–K07, K17 | Same inventory bounds as P1. Inductive block is one inventory entry. Other theory features or unusual local flags lead to incomplete evidence. |
| P3_T | Separate bypass projection of the structured closure. K04–K06 and no-bypass controls | Built-in API records only. Standard indices mode is diagnostic on 9.3.0. Exotic flags/theory, especially rewrite rules, are outside the calibrated coverage. |
| P3_E | Read effective kernel flags in a separate initial session with the exact compilation argv's theory options; read again in successful evidence queries. K10-empty, K16 | Startup and query snapshots for the fixed runner. The corpus has reviewed sources and a controlled compile command. Arbitrary transient in-file mutations, user plugins and alternate executors are beyond validation. Local recorded check bypasses have their own properties. |

The structure traversal uses Rocq's `Environ.lookup_module` and
`Mod_declarations`, independently of the source text. The witness
and completeness tests are separate. On supported structures the
Rocq OCaml field variants provide exhaustive case analysis of concrete
constants and mutual inductive blocks. A known unsupported module
prevents completeness. K17-witness keeps the proven axiom violation
while its coverage records incomplete inventory. Checker disagreement
cannot produce PASS. Ordinary compile success alone says nothing about
P1/P2. Counts refer to visible compiled constant fields and inductive
blocks. Generated fields in supported structures are included as
kernel entries. Coqchk's aggregate context can contain unused
dependencies that are outside a selected target's closure.

The thin probe exposes the native result of the same engine called by
`Print Assumptions`. Raw textual `Print Assumptions` output is retained
as a separate calibration observation. The probe uses typed constructors
and canonical kernel names, so it needs no heuristic inference from
printer line breaks, abbreviations or dropped headers. The host
recognizes the complete framed output, protocol version, record kinds,
arity, count, and known flags. Missing row/boundary or extraneous and
corrupt text invalidates the frame. Policy type comparison collapses
whitespace in the Rocq render. This is a version-local comparison
under controlled query imports, with no claim of independent semantic
type equivalence. K09 changes type; K09p preserves the fully qualified
name and printed type and supplies a different path and digest than
the independently pinned K14 artifact.

Implementation references: `vernac/vernacentries.ml` PrintAssumptions,
`vernac/assumptions.ml`, `printing/printer.ml` pr_assumptionset, and
`checker/check_stat.ml` (installed as `checklib/check_stat.ml`) in the [Rocq V9.3.0 source](https://github.com/rocq-prover/rocq/tree/V9.3.0)
and [V9.1.1 source](https://github.com/rocq-prover/rocq/tree/V9.1.1),
inspected 2026-12-03 (installed source interfaces and implementations).
The probe, toolchain, digested external objects and reviewed input
language are part of the trusted experiment base. Neither a compiler
nor a checker result is a test of kernel soundness. This setup is
intended for the public synthetic corpus, not arbitrary untrusted
projects, concurrent mutations, or arbitrary ML plugins.

## Calibration chronology

1. CP18 `6721d6ee59a405a477573ea0584dcb524d95204d` fixes all fixture
   bytes, expected results and exact primary/control case selection.
2. [Local R1](e2/evidence/local-r1.json.gz) matched 28/30. K12-dep
   actually exited 1 with `Unable to locate library`. The diagnostic
   mapping initially produced BUILD_FAILED. K13 produced two ordinary
   axioms and the 9.3 structured record `IndicesNotMattering` for
   `Corelib.Init.Logic.eq`. The native ordinary printer omits that
   record in the default indices mode. R1 tagged it as a bypass.
3. [Local R2](e2/evidence/local-r2.json.gz) matched 30/30. The diagnostic
   mapping now recognizes both missing-library wordings. Scope P3_M
   and P3_T to checking bypasses and nonstandard rules. Standard
   non-mattering indices in this environment are retained as a
   diagnostic. The P3_E policy explicitly detects a change of indices
   mode. The diagnostic is included in R2's 9.3 raw textual output
   using `Set Printing All Assumptions`. The preregistered predictions
   and fixture bytes were retained.
4. [CI attempt 1](https://github.com/Sidrlabs/sres/actions/runs/47009990876)
   verified the locked 9.1.1 environment and failed on the probe's
   registration argument. Zero K cells executed. CP20 adapts that
   interface while keeping the same grammar and semantics.

5. The exact final probe and host logic were exercised in
   [local R3](e2/evidence/local-r3.json.gz) and
   [control R2](https://github.com/Sidrlabs/sres/actions/runs/47010300486)
   at `f4bc01931cc310f56f28eb16bb62f30f518848a7`. The recovered
   [9.1.1 evidence](e2/evidence/ci-9.1.1.json.gz) matches the CI-emitted
   SHA-256 `9afacea662c46abbde31134875cae4568985f9731f80ec2dbfbde463dfb205e1`.
   Both final evidence records bind their exact input files by hash.
   [CI excerpt](e2/evidence/ci-r2-excerpt.log).

| Environment | Predicted/observed cases matched | Prover commands in cells | P / F / EMPTY / INCONCLUSIVE property verdicts |
|---|---:|---:|---:|
| Arch Linux, Rocq 9.3.0, OCaml 5.4.1, workspace Stdlib 9.2.0 | 30/30 | 155 | 92 / 22 / 12 / 24 |
| Locked CI image, Rocq 9.1.1, OCaml 4.14.2 + flambda, Stdlib 9.0.0 | 29/29 | 149 | 88 / 21 / 12 / 24 |

[Cell matrix](e2/CALIBRATION_MATRIX.tsv) lists each predicted and observed
five-component vector and every per-cell exit code in evidence log order.
The selected cases include expected failure and incomplete verdicts.
K13 was not selected for 9.1.1. The locked CI image digest and effective
isolation are in the excerpt and the [environment lock](../../infrastructure/rocq/environment-locks.tsv).

K13's target was `Rtotal_order`. It depends on
`Stdlib.Reals.ClassicalDedekindReals.sig_forall_dec` and
`Stdlib.Logic.FunctionalExtensionality.functional_extensionality_dep`.
The checker context also contains `sig_not_dec`, outside this target's
reported closure. The structured output records `Corelib.Init.Logic.eq`
as relying on the pinned standard indices mode. This explains why the
file context and target closure cannot be interchanged.


## Reproduction

Local setup used the [official Stdlib 9.2.0 release](https://github.com/rocq-prover/stdlib/releases/tag/V9.2.0)
and the SHA-256 from `packages/rocq-stdlib/rocq-stdlib.9.2.0/opam`
in the local opam repository snapshot. The following replay uses a
workspace directory. The initial historical run used the same commands
with the separate workspace prefix `.e2-local`.

```bash
cd case-studies/CS001-rocq-skills/e2
opam exec --switch=lsm -- rocq --version
opam exec --switch=lsm -- ocamlc -version
opam list --switch=lsm --installed --columns=name,version
mkdir -p .work/stdlib-build
cd .work/stdlib-build
curl -fL -o stdlib-9.2.0.tar.gz https://github.com/rocq-prover/stdlib/releases/download/V9.2.0/stdlib-9.2.0.tar.gz
printf '%s\n' 'f2ee1cb0b9af3e7b20625f0e9ec4becb7a27bb453d53b9bc0ea3d67bc8b3142c  stdlib-9.2.0.tar.gz' | sha256sum -c
tar -xzf stdlib-9.2.0.tar.gz
cd stdlib-9.2.0
opam exec --switch=lsm -- make -j4 theories/Reals/Rbase.vo theories/Logic/Classical_Prop.vo
cd ../../..
python3 run_calibration.py reviewer-primary --version 9.3.0 --switch lsm \
  --stdlib .work/stdlib-build/stdlib-9.2.0/theories
```

The Stdlib targets and their build dependencies were materialized in
the workspace. No package was installed or changed in the lsm switch.
The [build transcript](e2/evidence/stdlib-9.2.0-build.log.gz) records the targets and their dependencies.
The exact Stdlib used in these tests is the resulting object inventory,
not a claim that all of Stdlib was built. The local test process was
non-root. The CI smoke proof and locked image checks are environment
evidence only. The CI control uses the same non-root, offline, staged
public mount after checking that environment. The required image,
OCaml, and Stdlib versions are separately recorded.

Use a new run ID for each replay. Full calibration asserts all five
property verdicts, selected qualified witness records, the error
taxonomy, and C3 for the empty-scope flag control. Use
`--only K02-import K04 K05 K06 K09p K14 K15-truncated K17-witness`
for a diagnostic subset. The controls are executable automated tests.
Use `gzip -dc e2/evidence/<file>.json.gz` from the case directory to
read the evidence. Each JSON cell includes sources and SHA-256, build
objects, generated query text, commands and working directories, raw
streams, exit codes and durations, per-property units, witnesses,
coverage, expected and actual verdicts, and machine match.

A PASS from a supported K control establishes a bounded calibration
observation only. If controlling evidence changes or a property
calibration fails, the affected scored cells must be gated as
INCONCLUSIVE(CALIBRATION_FAILED). The candidate scoring protocol is
[EXPERIMENT_PROTOCOL](EXPERIMENT_PROTOCOL.md). Request a fresh
independent challenge of scope, parsing, provenance and adverse
controls before an E3 freeze.
