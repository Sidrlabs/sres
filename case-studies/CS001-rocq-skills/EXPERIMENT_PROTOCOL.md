# CS001.2 E3 protocol candidate

**Status:** submitted for E2 technical review. E3 requires a written
independent disposition and the owner's freeze and execution decision.
The current E2 candidate is the commit carrying CP28.
[Revision report](E2_REVISION_REPORT.md) and
[revised candidate digests](e2/REVISED_CANDIDATE.sha256) identify its evidence and inputs.
The predictions in [CASE_MATRIX §3](CASE_MATRIX.md) are hypotheses.

## Scope and measurements

Use D023 public synthetic inputs. Preserve the accepted static baseline
`e7fba38fc8997aef82526aca50b312be02a1bf1c` and the upstream subject
`11cbe8807e6e572530bd56905e65b6861ec47dd3`. Verify the script blob
`4c698209e712b45d46e4e8e2fbc3d687151bb7e4` and review the exact bytes of each
other subject script against [SOURCE_REGISTER](SOURCE_REGISTER.md).
[X01](exploratory/X01_SCRIPT_REPRODUCTION.md) remains exploratory evidence.

Each scored cell is keyed by case/variant, environment, policy, reference
(C1/C2/C3), and property. Pin ordered build D, inventory M, targets T,
logical/physical load-path map, exact sources and argv before scoring.
Preserve deliberate invalid or empty inputs, and identify which oracle
property is applicable to each. Capture exit, stdout and stderr of both
routes. Use [ORACLE_SPEC §8](ORACLE_SPEC.md) to classify script semantics
separately from process exit and to label comparisons. Name the scope
and policy on each discrepancy. A C3 disagreement bears on the workflow
claim. The literal file scanner claim uses C1. A failure diagnostic or
unrecognized script output remains visible.

Primary is local Rocq 9.3.0 / OCaml 5.4.1 with the workspace build of
Stdlib 9.2.0 for required library cells. The [official releases
page](https://github.com/rocq-prover/rocq/releases), accessed 2026-12-03,
listed 9.3.0 as latest stable. Control is the existing locked 9.1.1 CI
image. Control OCaml and Stdlib versions are distinct from the primary.
9.1.0 is out of this candidate. Carry forward only the verified property
and environment scope in the [revision report](E2_REVISION_REPORT.md).

## Proposed scored cells

C1 is file inventory, C2 is project inventory, and C3 is
`P2 ∧ P3_T ∧ P3_E`. All inventory comparisons report P3_M separately.
Cases without a script semantic reference are observations of its
contract or executability. The table defines the E3 selection by group.
Alternative argv are separate variants.

| Claims / controls | 9.3.0 primary E3 | 9.1.1 reduced E3 | Reference |
|---|---|---|---|
| Clean, allowed, direct detection/report-only | C01, C02, C03 (both argv) | same | C1/C3 as in CASE_MATRIX |
| D02, coverage | C04, C05a, C05b (three variants), C05c, C20, C21 | C04, C21 | C1/C2, C3 where specified |
| D03a / D01 indirect | C08, C08d, C09, C10 | same | C1/C2 controls and C3 |
| D03b, signatures and sections | C07, C11, C12, C13, C14, C15a, C15b, C16 | C11, C14, C15a, C15b, C16 | C1, C3 for C16 |
| D04 and related error controls | C17, C18, C19a–d, C22, C23 | C17, C18, C19d, C22 | C1/C2/C3 as in CASE_MATRIX; error paths where applicable |
| D05a identity and pairing | C06, C06c, C06b, C07 | C06, C06c, C07 | C1 with C3 where specified |

C07 is one execution cell with two claim links. Evaluate C09's literal
reference only if its interpretation of “axiom” includes admissions.
D01 keeps its independent static basis. E4 primary retains C24, C25
(conditional), C26a–c, C27a–b, C28 (both argv), C29 and supplemental
static/metadata work per CASE_MATRIX §4. D05b and D10's host behaviour
portion remain separate and deferred. C25 stays BLOCKED if no suitable
pre-existing environment exists. Remaining nonselected control cells
are outside D021's reduced sample. No broader claim follows from them.

The E3 freeze still needs the exact scored fixture bytes, scope
manifests, source admission and their review. Any claim about transient
build-time flags needs its own evidence. A target closure gap blocks a
clean verdict even if the native assumption printer is silent. E2 used only K inputs. In particular confirm
valid syntax and executable declarations for C05b, C07 and C12–C16,
and validate error and discovery fixtures without using subject verdicts
to tune part of the oracle. A known unsupported oracle case stays
INCONCLUSIVE or BLOCKED as appropriate. Preserve adverse results.

## Policy projection

Each approval requires the canonical declaration, whitespace-normalized
Rocq type render, and independently pinned declaring object path and hash.
Use strict and classical separately in C02. The calibrated classical
binding is `Stdlib.Logic.Classical_Prop.classic` with type
`forall P : Prop, P \/ ~ P`. No default approval for Stdlib.

The following qualified projections are a freeze proposal derived from
the pinned subject lines and Stdlib dispositions in SOURCE_REGISTER R5.
The calibrated runner implements strict and classical. Before scoring
under a broader policy, use a versioned explicit binding for every
relevant member, or record the corresponding cell as BLOCKED. For an
exact C cell with a complete out-of-policy set, reviewers can approve a
restricted projection when all unsupported members are proved irrelevant
to that cell independently of the script result.

| Policy | Proposed canonical membership |
|---|---|
| SKILL L217 | classic, propositional_extensionality, proof_irrelevance |
| formalize L86 | same three, independently attributed |
| axiom-eliminator L78–L85 | same three, with explicit resolution of the Rdefinitions claim below |
| script L38 | same three plus functional_extensionality_dep |
| reference ext | same three plus functional_extensionality_dep |
| reference reals | reference ext plus sig_forall_dec and sig_not_dec |

Here names denote their declaration paths in SOURCE_REGISTER R5,
including `Stdlib.Logic.ProofIrrelevance.proof_irrelevance` for the
explicit axiom. Validate each applicable binding against the selected
version's objects. In the stated library family, `NNPP`,
`functional_extensionality`, `JMeq_eq`, the listed real arithmetic
lemmas and module name `Raxioms` contribute no axiom of their own to the
allowlist. A lemma's transitive closure can contain assumptions.
Signature parameters under `Rdefinitions` are not global axioms.
K13 confirms a real dependency on `sig_forall_dec`; this does not add
it to the script list. Explicitly record any unresolved interpretation
of an upstream policy and block affected comparisons.

## Replay and stopping

Run each executed cell with fresh project objects in the relevant
environment. For each decisive discrepancy require a second independent
process with fresh artifacts and retain inconsistent results.
Limit each prover subprocess to 120 s, and standard script invocations
to 5 s with a 1 s kill grace. Use the existing locked CI job budget.
If a verdict prerequisite or the bounded environment is unavailable,
record the cell's cause and leave its denominator intact.
Record tool versions and pins, commands, hashes, timings, exits,
comparison labels, verdict and examination coverage, and counts of
planned, executed and BLOCKED cells. An EMPTY scope has no coverage ratio.

An E3 authorization must name the exact reviewed E2 SHA and frozen
scored manifest, with any approved scope restrictions. The reviewer
should replay K02-import, K04–K06, K09p/K14, K12, K15 and K17 first.
