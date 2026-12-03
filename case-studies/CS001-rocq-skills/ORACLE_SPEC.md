# CS001.2 input proposal: oracle specification (revision RV1, responds to RV02)

**E2 repair candidate (2026-12-03).** Sections 2–7 describe the revised
public synthetic oracle after the independent REVISE verdict at
`4adf22f32f4441ef321bade7b19b7b3a93de2a0f`. CP18 expectations and prior
observations remain immutable. The repair preserves the stored-term
dependency property. Independent review and owner freeze are pending.

**Historical revision CR (2026-12-02).** Supersedes the RV1 proposal at `904ff7a8127170e578eec39523c9925fd056589c`; addresses CR01–CR03 of review 6142769409. Design only; no calibration or execution. All earlier evidence remains immutable at its original commit.

**Status:**
- Candidate specification. See the revision report for executed calibration. **Not frozen or accepted.**
- It becomes the CS001.2 frozen protocol only after (a) owner acceptance of CS001.1 and (b) the CS001.2 freeze step defined in tasks/02_REPRODUCTION.md.
- Disclosure handling is governed by the operational disposition in OWNER_QUESTIONS.md, OQ-02; concrete reproduction records require separate review before publication.
- This document supersedes the "Oracle" paragraph of DEFECT_REGISTER v1 §6. v1 is preserved at commit `1334ef592e25c9cc431439f86e66f79300eb50ce`.

**Calibration items (`[CAL]`).** Statements about Rocq behaviour that the reference-manual sources do not settle (SOURCE_REGISTER R1–R3) are marked `[CAL]`. Each must be established by an oracle calibration case on every tested version **before** any script comparison is scored. Until then they are assumptions of the design, not facts.

## 1. What the oracle decides, and what it does not

The oracle evaluates **kernel-level assumption properties of a compiled development** relative to a pinned environment and an explicit policy. It does **not** decide:

| Not decided | Why |
|---|---|
| G2: statement fidelity (whether the formal statement means what the user intended) | Not a kernel property. Out of scope for CS001.2 |
| G5: agent/host behaviour | Requires a separate behavioural experiment (CASE_MATRIX §5, OQ-04) |
| Soundness of the trusted base itself (kernel, `vm_compute`/`native_compute` conversion, OCaml plugins loaded with `Declare ML Module`, the OCaml toolchain) | Trusted by assumption. Recorded in the environment manifest; not tested |
| Whether an allowed axiom is *mathematically acceptable* | A policy decision (§4), made before running, not an oracle output |

## 2. Formal model

- **Environment** `E = (V, Σ, L_trusted, LP, F_env)`:
  - `V`: the exact Rocq version string;
  - `Σ`: the toolchain/opam switch identity and digests;
  - `L_trusted`: trusted library set, each library identified by logical name, physical path and `.vo` SHA-256;
  - `LP`: the load-path map (logical prefix → physical directory) used for building **and** querying;
  - `F_env`: global theory flags in effect (for example `-type-in-type`, `-impredicative-set`, rewrite-rule enabling flags; the exact list is fixed at freeze from the `V` documentation).
- **Project manifest** `M`: a finite, explicitly listed set of source files, each with its logical library name, as derived from the project's `_CoqProject`/dune configuration. `M` is frozen before the run, and its digest is recorded.
- **Build manifest** `D`: the frozen dependency-complete set of project libraries needed to build `M` and `T`, with `M ⊆ D`. Dependencies outside the project must come from separately pinned dependency artifacts. `B(D,E)` is a from-scratch build with no pre-existing project `.vo`; record per-library status. `M` is the inventory scope, not necessarily the build scope (e.g. C08).
- **Constants of a library** `Const(f)`: the kernel names of constants and inductive types that library `f` adds to the global environment.
  - Signature fields of a `Module Type` are **not** global constants.
  - Module signatures, functor bodies, applications, aliases, generated constants and inductive declarations require version-specific inventory and ownership rules validated at freeze. Do not assume functor bodies are absent or that printed names alone establish declaration ownership. If a construct cannot be accounted for, the affected inventory is INCONCLUSIVE.
- **Assumption records.** Each record has a kind `κ`, a kernel name `n` and a printed type `τ`. Kinds:
  - `AX`: global assumption declared with any assumption command (R2 L162–L175);
  - `ADM`: a constant closed with `Admitted`, which per R3 L235–L238 is declared as an axiom. `[CAL]`: whether `Print Assumptions` prints it distinguishably from `AX`;
  - `VAR`: a section variable; only possible while a section is open;
  - `BYP`: a constant or inductive accepted with a disabled check (guard, positivity, universes), reported per R1 L1107–L1139;
  - `AX_OR_ADM`: a kernel assumption whose origin as explicit axiom or admission is not distinguishable in the verified interface. Treat as an assumption for policy membership; do not claim origin-specific classification. `OTHER`: unclassified output; parse incomplete.
- **Dependency closure.** For a constant `c`, `Deps*(c)` is the least fixed point of direct references through types and bodies, **including opaque (`Qed`) bodies**. Then `Assm(c)` is the set of records whose subject lies in `Deps*(c) ∪ {c}`.
  - Start at the exactly resolved target. Visit each reached canonical declaration once. Visit its stored type and transparent or forced opaque body. For a mutual inductive block, visit all member arities, binder contexts, constructor types and stored primitive projection types.
  - Rocq's `Constr.iter` visits immediate stored subterms. The probe additionally follows the inductive references carried as metadata by `Case` and `Proj`. In particular it visits the stored `Case` return predicate, parameters, inversion indices, scrutinee and branches. This covers empty nondependent matches as well.
  - Look up the canonical field in the concrete kernel module implementation, including a nonfunctor sealed structure when its implementation is available. A signature field cannot stand in for a missing implementation. If a reached declaration or required opaque body is unavailable, or if an unsupported theory or term is reached, record a property-specific gap. Known authenticated records in the traversed graph remain eligible witnesses. A gap cannot certify a complete negative result.
  - `Print Assumptions` is a separate diagnostic observation. Its closure implementation omits the motive edge in F1. The checker context summary is used for inventory reconciliation and object checking.

## 3. Property-specific projections (not asserted statistically independent)

Let A be records of kind AX, ADM or AX_OR_ADM, and U records of kind BYP. Any unresolved kind that could affect the property prevents PASS. Closed compiled libraries must not contain unresolved VAR records. For file f, I(f) is the complete inventory of declarations *owned* by f, not the dependency closure of its declarations. For target t use Assm(t).

| Property | Violation set / condition | Scope |
|---|---|---|
| P1 Inventory | A ∩ I(f) contains a record not authorized by Π | f ∈ M; N1 = |M| |
| P2 Closure | A ∩ Assm(t) contains a record not authorized by Π | t ∈ T; N2 = |T| |
| P3_M Local bypass | U ∩ I(f) is nonempty | f ∈ M |
| P3_T Dependency bypass | U ∩ Assm(t) is nonempty | t ∈ T |
| P3_E Environment | a supported effective flag in an authenticated startup or successful evidence query snapshot is outside Π_flags | one environment unit, even when M or T is empty |

P3_M and P3_T refer only to bypass records; ordinary disallowed assumptions do not fail them. The case default prohibits all BYP and non-approved theory flags. P3 for the selected targets is the conjunction of P3_T and P3_E; P3 for inventory is the conjunction of P3_M and P3_E. Unused assumptions can violate P1 without violating P2; imported assumptions outside M can violate P2 without violating P1. These properties test different scopes and record classes; no general logical independence is asserted without explicit witnesses. An assumption-free target can still fail the bypass property. A valid empty target scope yields EMPTY, not PASS. Signature-only fields are not counted as owned global assumptions unless version-specific calibration establishes otherwise.

**Environment evidence and source admission.** The startup measurement
uses the same fixed CLI theory options and explicitly loads the standard
Prelude. Evidence query snapshots require successful execution, valid
framing and artifact binding. These snapshots do not measure transient
flag settings during source elaboration. An environment PASS also
requires each staged source digest to match an explicitly reviewed entry
in `e2/reviewed_sources.json`. The review admits ordinary sources
without in-file theory changes and the bracketed guard, positivity or
universe changes in the calibration fixtures. Their stored declaration
and target effects are measured by P3_M and P3_T. Unapproved bytes
yield `SOURCE_FLAGS_UNREVIEWED` for P3_E unless an authenticated flag
violation already gives FAIL. Claims about other build-time settings
require build-time evidence and a reviewed rule before E3.

**Inventory completeness obligation.** For each file, the freeze must specify a version-supported enumeration interface with evidence that it covers all owned declarations relevant to A and U, including otherwise unused declarations. Establish the logical library and declaration ownership against fresh artifacts and module resolution; distinguish imported references from owned declarations. Query every necessary declaration, separating a declaration's own kind from the dependency assumptions it imports. Cross-check against an independent kernel/library inventory when available. Reading source files, a lexical count, querying a few known constants, or successful compilation is not evidence of exhaustive enumeration. Document the completeness justification and exact count per file; if the interface cannot justify coverage (including modules, functors, inductives, generated declarations or unclassifiable records), report INCONCLUSIVE(INVENTORY_INCOMPLETE) for that property unless a valid violating witness is already established. A known unsupported construct is not a clean result.

## 4. Policy `Π` (explicit, versioned, decided before running)

- `Π` is an explicit list of triples `(kernel name, expected printed type or its normalised digest, provenance)`. Provenance is a library in `L_trusted`, identified by logical name **and** `.vo` digest.
- **No automatic approval.** The set of axioms declared in the standard library is *not* approved by default.
- Reference policy families authorized for freeze preparation under OQ-03; exact versioned membership remains to be frozen:
  - `Π_strict = ∅`;
  - `Π_classical = {Stdlib.Logic.Classical_Prop.classic}`;
  - `Π_ext = Π_classical ∪ {…FunctionalExtensionality.functional_extensionality_dep, …PropExtensionality.propositional_extensionality, …ProofIrrelevance.proof_irrelevance}`;
  - `Π_reals = Π_ext ∪ {…ClassicalDedekindReals.sig_forall_dec, …sig_not_dec}`, with any additional entries requiring an explicit source-backed policy decision and a new frozen policy version before scoring. Calibration observations alone do not authorize an axiom. `[CAL]`
- **Documented policies of the target.** The target documents several "standard axiom" lists that conflict with each other (DEFECT_REGISTER D06). For comparison with the script, the oracle evaluates under **each** documented list separately (`Π_doc[SKILL L217]`, `Π_doc[formalize L86]`, `Π_doc[axiom-eliminator L78–L85]`, `Π_doc[script L38]`). Each short name is mapped to the stdlib kernel names. The mapping table is fixed at freeze. Names that are lemmas in the pinned stdlib (R5) map to the empty set and are reported as such.
- `Π_flags` is the allowed set of non-default theory flags; the case default is empty. Ordinary standard settings are part of the pinned environment, not violations.

**Provenance rule.** A qualified name plus a type does **not** establish provenance: a project can map its own directory to a trusted-looking logical prefix through `-Q`/`-R`. A record `r` matches a `Π` entry only if all of the following hold:
1. the kernel name matches;
2. the printed type matches;
3. the loaded file for the canonical declaring library, its exact-name resolution under the planned map, and its SHA-256 agree with `L_trusted`.

A proven mismatch against independently pinned identity/type/provenance yields a policy violation (PROVENANCE_MISMATCH for provenance). Unknown or ambiguous provenance yields INCONCLUSIVE(PROVENANCE_UNKNOWN), not FAIL. Record the expected trusted-library manifest independently of project/query outputs; verify paths and digests before and after query. A printed type match is only a policy test under a frozen version-specific normalization rule, not an independent proof of type identity.

## 5. Artefact binding

1. Record digests of all sources in `D` before the build; record the separate inventory and target scopes.
2. Build from scratch in a fresh run directory. Use the existing locked CI environment for the control. Record the exact command, flags and `LP`, plus stdout, stderr and exit code.
3. Record digests of produced `.vo`. Every required project library in `D` must have a `.vo` produced **in this run**.
   - A file with no `.vo` gives `ARTIFACT_MISSING`.
   - A `.vo` older than the build start, or with a digest not produced by this build, gives `ARTIFACT_STALE`.
4. Compute the ordered recursive map from the fixed `-boot` roots and
   directory layout before querying. Require distinct physical directories
   and logical prefixes. Compile, check and query with those explicit
   roots. Compare the complete observed query map in order.
5. Launch the probe with `-noinit`. Subscribe to Rocq's successful
   `FileLoaded` feedback before requiring the Prelude and project. Join
   these filenames to Rocq's loaded logical library set. Require a
   unique event filename, consistent fresh exact-name resolution, and
   a host SHA-256 match to the independent pin or this run's emitted
   project object. A map, filename, or hash mismatch invalidates the
   frame's evidence. The layout and artifact bytes must remain stable
   throughout the run. End-of-run digest checks supplement per-query
   binding, without establishing isolation against concurrent writes.
6. Record stdout, stderr, exit status and generated query input. The
   structured probe's error/failure yields QUERY_ERROR. Run recursive
   `rocq check -o` to check fresh objects and reconcile scoped axiom
   and bypass inventories. Report INVENTORY_DISAGREE when those sets
   disagree. Native printer output is supplemental and recorded separately.

## 6. Structured probe protocol

A response is a newline-terminated frame on stdout. Each line starts
with `SRES2 ` followed by colon-separated, lower-case hexadecimal
encodings of UTF-8 fields. An empty field has an empty encoding.
The first row is `begin, mode, unit`. The last row is
`end, mode, unit, decimal body-row count`. Modes are `environment`,
`inventory` and `target`. Common rows report flag values, ordered
load paths, and libraries (logical name, loaded filename, resolved
filename) or unavailable bindings. Inventory rows enumerate owned
declarations, local records and unsupported forms or flags. Target
rows report exact resolution, dependency records and closure gaps
(reason, subject). Local/dependency records give kind, canonical
name, declaring library and rendered type (empty for checking flags).
The host checks known row tags, arity, relevant field domains, mode
and unit, exact row count and termination. It also checks unique
binding and flag records and validates artifact identity separately.

Invalid encoding, unknown records, dropped rows with an unchanged
count, truncation and mismatched framing give PARSE_INCOMPLETE.
The pinned probe and captured process stream are trusted. The
format and producer-declared count validate transport structure.
Semantic completeness depends on the supported kernel traversal and
inventory interfaces and their explicit gap records. A coherent
alteration of rows and footer is outside this transport guarantee.

## 7. Verdict algebra

For each property p and declared unit u, evaluate its property-specific violation condition (§3). For P3_E, evaluate the snapshots and source admission rule in §3 independently of target/file presence.

- **Authenticated witness W(p,u):** a violation in scope whose record (or effective flag), ownership/dependency relation, policy membership decision, environment and fresh artifact identity are established. A parsed string alone, a stale/unpinned artifact, unresolved name, or unknown provenance is not W.
- **Complete evidence C(p,u):** pinned environment and policy; valid declared scope; successful relevant build and dependencies; fresh resolved artifacts; complete discovery; exhaustive property-specific inventory or closure query as applicable; complete framing/parser; resolved names and provenance; verified flags for P3_E. Completeness of inventory has the additional obligation in §3.
- **FAIL** iff W exists, even if other checks are incomplete. Monotonicity is relative to a fixed authenticated environment, scope and policy, and addition of valid evidence; invalidating witness authentication reopens the result.
- **PASS** iff C holds and no W exists.
- **INCONCLUSIVE** otherwise, with causes. Canonical causes: ENV_UNPINNED, POLICY_UNPINNED, BUILD_FAILED, DEP_MISSING, ARTIFACT_MISSING, ARTIFACT_STALE, DISCOVERY_FAILED, TARGET_INVALID, TARGET_NOT_FOUND, QUERY_ERROR, TIMEOUT, PARSE_INCOMPLETE, NAME_UNRESOLVED, NAME_AMBIGUOUS, PROVENANCE_UNKNOWN, INVENTORY_INCOMPLETE, INVENTORY_DISAGREE, FLAGS_UNKNOWN, CALIBRATION_FAILED. A proven violation is separately tagged (e.g. PROVENANCE_MISMATCH).
- **Aggregate:** if a valid scoped FAIL exists, report FAIL and retain any discovery/completeness errors. Otherwise failed discovery, invalid manifest, or any INCONCLUSIVE yields INCONCLUSIVE. Otherwise N=0 with a valid declared empty scope and successful discovery yields EMPTY; N>0 with every declared unit PASS yields PASS. Missing units without a witness are INCONCLUSIVE, not dropped. An invalid scope that prevents authenticating membership cannot establish a scoped FAIL.
- Report separately verdict coverage |PASS ∪ FAIL|/N and complete examination coverage |C|/N. A FAIL unit need not have complete examination. For N=0 both ratios are N/A. For unresolved inventory cardinality report unknown, not zero.

For conjunction of component verdicts: FAIL dominates if any authenticated violation exists; otherwise INCONCLUSIVE dominates; otherwise EMPTY if any required non-environment scope is EMPTY; otherwise PASS. In particular, C3 combines P2, P3_T and P3_E, and cannot label an empty target scope clean. Global flag violation remains FAIL even for empty target scope.

## 8. Observing the script (kept separate from its exit status)

- **Semantic verdict** `v_S`, taken from stdout and stderr:
  - `S_GREEN`: stdout contains `Standard axioms only` and no `CUSTOM AXIOM:` line; record any simultaneous diagnostic independently (ambiguous output is S_UNKNOWN, never silently clean);
  - `S_FIND`: at least one `CUSTOM AXIOM:` line;
  - `S_ERR`: usage or "No .v files" message on stderr, or any other error text;
  - `S_UNKNOWN`: anything else.
- **Exit status** `e_S` is recorded separately. With `--report-only`, `e_S = 0` together with `S_FIND` is the **documented, intended** behaviour (script L17, L92–L93). It is not a clean result.
- **Comparison outcomes** (oracle verdict × `v_S`):

| | `S_GREEN` | `S_FIND` | `S_ERR` |
|---|---|---|---|
| oracle PASS | agree-clean | FALSE_ALARM | spurious error |
| oracle FAIL | **FALSE_PASS** | agree-detect* | error (no verdict) |
| oracle INCONCLUSIVE (input/build/discovery cause) | **ERROR_MASKED** | — | agree-error |
| oracle EMPTY | agree-empty (wording noted, D04) | FALSE_ALARM | — |

\* For agree-detect, the oracle's records and the script's reported names are also compared. Partial detection, where some violating records are missed, is reported as `PARTIAL_DETECT`.

**Which property is the reference.** Using a stronger property to "refute" a weaker claim would be invalid, so each comparison names its reference:

- **C1. Script vs P1 restricted to the script's target files, under `Π_doc[script L38]`.** This tests the script's literal claim (L2 "Check for non-standard axioms in Rocq .v files").
- **C2. Script vs P1 over `M`.** Applies when the script is run on the project root, as in checkpoint L37.
- **C3. Script vs P2 ∧ P3_T ∧ P3_E** (using §7 conjunction). This tests the *workflow* use of the script as an alternative to `Print Assumptions` (checkpoint L35–L39, formalize L88, review L71) and the SKILL L14 premise. A C3 discrepancy supports D10. On its own it does not show a script bug.

## 9. Oracle calibration (must pass before scoring, per version)

CP18 calibration cases are listed in CASE_MATRIX §2. The separate
`e2/regression.py` set adds the independent review cases for stored
motives, opaque imports, unused violations, incomplete traversal
with a witness, binding mismatches and source flag admission.
The original cases cover:
- a closed theorem (closed-context sentence);
- an axiom used only inside an opaque proof (reported);
- an `Admitted` dependency (reported; kind recorded);
- each bypass category (reported);
- a `Module Type` parameter (not reported);
- an unused axiom (in P1, not in P2);
- a shadowed trusted prefix with nonmatching identity/type (policy FAIL if authenticated); provenance-only mismatch is tested separately;
- an empty target set (EMPTY);
- a non-existent target (`TARGET_NOT_FOUND`);
- a deliberately invalid query (`QUERY_ERROR`), an unknown/truncated output injected into the parser (`PARSE_INCOMPLETE`), and a provenance-only discrimination control with independently pinned expected identity/type but a different artifact (or explicitly BLOCKED if the control cannot be realized).

If a calibration case fails on version `V`, the affected property is INCONCLUSIVE(`CALIBRATION_FAILED`) for every case on `V`. The failure is recorded; no substitute is made.

## 10. Versions (D021)

Follow [VERSION_POLICY.md](VERSION_POLICY.md). Primary Rocq 9.3.0; control 9.1.1 with predeclared reduced matrix; 9.1.0 optional historical extension. Calibrate every property scored on each selected version. Unavailable required cells are BLOCKED, not substituted. Optional unselected cells are out of scope, not PASS. The script itself is version-independent text processing, but fixture validity, dependencies and oracle output are version-specific. Record the actual toolchain and standard library and recheck latest stable before freeze. See the revision report for the exact tested case and environment manifests.
