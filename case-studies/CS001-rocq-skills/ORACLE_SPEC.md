# CS001.2 input proposal: oracle specification (revision RV1, responds to RV02)

**Status:**
- Design proposal written during CS001.1 revision. **Not run, not frozen, not accepted.**
- It becomes the CS001.2 frozen protocol only after (a) owner acceptance of CS001.1 and (b) the CS001.2 freeze step defined in tasks/02_REPRODUCTION.md.
- Disclosure classification of this design and of any future concrete reproduction record is an open owner question (OWNER_QUESTIONS.md, OQ-02).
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
- **Build** `B(M, E)`: a from-scratch build in a fresh container with no pre-existing `.vo`. Outcome: `ok` or `failed(file, diagnostic)`.
- **Constants of a library** `Const(f)`: the kernel names of constants and inductive types that library `f` adds to the global environment.
  - Signature fields of a `Module Type` are **not** global constants.
  - Constants inside functor bodies become global only when the functor is applied. `[CAL]`: whether enumeration and `Print Assumptions` treat functor-parameter fields as assumptions of applied constants.
- **Assumption records.** Each record has a kind `κ`, a kernel name `n` and a printed type `τ`. Kinds:
  - `AX`: global assumption declared with any assumption command (R2 L162–L175);
  - `ADM`: a constant closed with `Admitted`, which per R3 L235–L238 is declared as an axiom. `[CAL]`: whether `Print Assumptions` prints it distinguishably from `AX`;
  - `VAR`: a section variable; only possible while a section is open;
  - `BYP`: a constant or inductive accepted with a disabled check (guard, positivity, universes), reported per R1 L1107–L1139;
  - `OTHER`: anything printed that is not one of the above. Its presence makes the parse incomplete (§6).
- **Dependency closure.** For a constant `c`, `Deps*(c)` is the least fixed point of direct references through types and bodies, **including opaque (`Qed`) bodies**. Then `Assm(c)` is the set of records whose subject lies in `Deps*(c) ∪ {c}`.
  - The oracle **delegates** the computation of `Assm(c)` to Rocq's `Print Assumptions` (R1 L434–L440: "all the assumptions (axioms, parameters and variables) a theorem or definition depends on").
  - `[CAL]`: traversal of opaque bodies; whether `Print Assumptions a` on an assumption `a` itself lists `a`.

## 3. Three distinct properties (not equivalent)

| Property | Question | Scope | Denominator |
|---|---|---|---|
| **P1 Inventory** | Does any library in `M` itself declare an assumption record (`AX`, `ADM`, `BYP`) outside policy `Π`? | All of `M`, used or unused | `N1 = |M|` files, each with discovery status |
| **P2 Closure** | Does each explicitly selected target depend on an assumption outside `Π`? | Target manifest `T` = finite list of fully qualified constant names fixed **before** running | `N2 = |T|` targets |
| **P3 No bypass** | Is any proof-checking bypass involved? This means a `BYP` record in `Assm(t)` (P3_T) or in any library of `M` (P3_M), or a global flag in `F_env` outside the allowed flag set `Π_flags` | `T` and `M` (two sub-properties) | `N2`, `N1` |

**Non-equivalence**, with witness classes. The fixtures are in CASE_MATRIX.md.

- **P1 FAIL, P2 PASS.** An axiom is declared in `M` but no target uses it.
- **P1 PASS, P2 FAIL.** A target depends on an axiom declared *outside* `M` (a third-party library, or a sibling file excluded from `M`). Also: a file target that declares nothing but imports an axiomatised library (CASE_MATRIX C08).
- **P2 PASS for an allowed import, P1 PASS.** A target uses `Stdlib…classic`, `classic ∈ Π`, and `M` declares nothing.
- **P3 independent of P1/P2.** A `BYP` record is not an `AX` record, so an evaluator that only parses an "Axioms" block can report P2 PASS while P3 FAILs.
- **P2 with `T = ∅`** is vacuous. Its verdict is **EMPTY**, never PASS (§7).
- **Signature fields.** A `Parameter` inside a `Module Type` is not in `Const(f)`. It is neither a P1 record nor a P2 dependency. It tests the *script's* false-alarm behaviour, not a theorem dependency (RV02 note on old R8).

## 4. Policy `Π` (explicit, versioned, decided before running)

- `Π` is an explicit list of triples `(kernel name, expected printed type or its normalised digest, provenance)`. Provenance is a library in `L_trusted`, identified by logical name **and** `.vo` digest.
- **No automatic approval.** The set of axioms declared in the standard library is *not* approved by default.
- Proposed reference profiles, to be confirmed by the owner (OQ-03):
  - `Π_strict = ∅`;
  - `Π_classical = {Stdlib.Logic.Classical_Prop.classic}`;
  - `Π_ext = Π_classical ∪ {…FunctionalExtensionality.functional_extensionality_dep, …PropExtensionality.propositional_extensionality, …ProofIrrelevance.proof_irrelevance}`;
  - `Π_reals = Π_ext ∪ {…ClassicalDedekindReals.sig_forall_dec, …sig_not_dec}`, plus whatever further assumptions the calibration case for `R` shows. `[CAL]`
- **Documented policies of the target.** The target documents several "standard axiom" lists that conflict with each other (DEFECT_REGISTER D06). For comparison with the script, the oracle evaluates under **each** documented list separately (`Π_doc[SKILL L217]`, `Π_doc[formalize L86]`, `Π_doc[axiom-eliminator L78–L85]`, `Π_doc[script L38]`). Each short name is mapped to the stdlib kernel names. The mapping table is fixed at freeze. Names that are lemmas in the pinned stdlib (R5) map to the empty set and are reported as such.
- `Π_flags` is the allowed global theory-flag set. The proposed default is empty.

**Provenance rule.** A qualified name plus a type does **not** establish provenance: a project can map its own directory to a trusted-looking logical prefix through `-Q`/`-R`. A record `r` matches a `Π` entry only if all of the following hold:
1. the kernel name matches;
2. the printed type matches;
3. the library that declares `r`, as resolved in the query session (`Locate`, `Locate Library`, `Print LoadPath`), maps to the physical `.vo` path and digest recorded in `L_trusted`.

Any mismatch yields `PROVENANCE_MISMATCH`, which counts as FAIL for that record (§7).

## 5. Artefact binding

1. Record digests of all sources in `M` before the build.
2. Build from scratch in a fresh container. Record the exact command, flags and `LP`, plus stdout, stderr and exit code.
3. Record digests of produced `.vo`. Every file in `M` must have a `.vo` produced **in this run**.
   - A file with no `.vo` gives `ARTIFACT_MISSING`.
   - A `.vo` older than the build start, or with a digest not produced by this build, gives `ARTIFACT_STALE`.
4. Queries run in a session that loads exactly those `.vo` with the same `LP`, for example by compiling a generated query file with identical flags. The query session must confirm, via `Print LoadPath` / `Locate Library`, that every library in `M` resolves to the fresh build directory and every trusted library resolves to `L_trusted`.
5. Every query's stdout, stderr and exit status are recorded. Any error or failure diagnostic gives `QUERY_ERROR`.
6. Independent cross-check for P1/P3_M: run `coqchk` over the fresh `.vo`, with its context-summary output, if the `V` documentation confirms that option at freeze `[CAL]`. If the per-constant enumeration and `coqchk` disagree, the result is `INVENTORY_DISAGREE`.

## 6. Parsing `Print Assumptions` output

- **Total parser.** Every non-empty output line must be assigned to a known construct:
  - the closed-context sentence (R1 L439–L440);
  - a section header (axioms, section variables, each bypass category);
  - an entry header `name : type`;
  - a continuation line of an entry's type.
- The exact header and entry grammar for each `V` is learned from calibration cases and frozen before scoring `[CAL]`. Any unassigned line or unknown header gives `PARSE_INCOMPLETE`.
- **Name resolution.** Printed names may be short or partially qualified `[CAL]`. Each printed name is resolved to a unique kernel name in the same session. Several candidates give `NAME_AMBIGUOUS`; none gives `NAME_UNRESOLVED`.
- **Lexical diagnostics.** Occurrences of `Unset … Checking`, `bypass_check`, `Admit Obligations`, `Axiom`-family keywords and so on are recorded as diagnostics, to explain discrepancies. They are **never** a basis for an oracle verdict.

## 7. Verdict algebra

For each property `p ∈ {P1, P2, P3_T, P3_M}` and each unit `u` (a file for P1/P3_M, a target for P2/P3_T):

- **Preconditions** `Pre(u)`:
  - environment pinned;
  - build ok for `u` and its dependencies;
  - artefacts fresh;
  - discovery ok (the file was enumerated and read; the target exists);
  - all queries for `u` succeeded;
  - parse complete;
  - names resolved;
  - provenance determined for all records.
- **FAIL(u)** if at least one record `r` was parsed and resolved with `r ∉ Π` (or `r` is `BYP` and `p ∈ {P3_*}`), or provenance mismatches.
  - **FAIL is monotone.** Adding further records cannot remove a violation, so FAIL needs only that the witness record itself is completely parsed and resolved. Other preconditions may be unmet.
- **PASS(u)** only if `Pre(u)` holds in full and no record violates `Π` (and no `BYP` for P3).
- **INCONCLUSIVE(u, causes)** otherwise. `causes` ⊆ { `ENV_UNPINNED`, `BUILD_FAILED`, `DEP_MISSING`, `ARTIFACT_MISSING`, `ARTIFACT_STALE`, `DISCOVERY_FAILED`, `TARGET_NOT_FOUND`, `QUERY_ERROR`, `TIMEOUT`, `PARSE_INCOMPLETE`, `NAME_UNRESOLVED`, `NAME_AMBIGUOUS`, `INVENTORY_DISAGREE`, `CALIBRATION_FAILED` }.
- **Aggregate** over the declared denominator `N`:
  - FAIL if any unit FAILs;
  - else INCONCLUSIVE if any unit is INCONCLUSIVE;
  - else **EMPTY** if `N = 0` *and* `N = 0` was declared in the frozen manifest *and* discovery succeeded (a valid empty scope);
  - else PASS.
  - If discovery fails, or the frozen manifest disagrees with the units found, the result is INCONCLUSIVE(`DISCOVERY_FAILED`), never EMPTY.
- **Coverage** = |{u : verdict ∈ {PASS, FAIL}}| / N. An aggregate PASS requires coverage = 1.

## 8. Observing the script (kept separate from its exit status)

- **Semantic verdict** `v_S`, taken from stdout and stderr:
  - `S_GREEN`: stdout contains `Standard axioms only` and no `CUSTOM AXIOM:` line;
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
- **C3. Script vs P2 ∧ P3_T.** This tests the *workflow* use of the script as an alternative to `Print Assumptions` (checkpoint L35–L39, formalize L88, review L71) and the SKILL L14 premise. A C3 discrepancy supports D10. On its own it does not show a script bug.

## 9. Oracle calibration (must pass before scoring, per version)

Calibration cases are listed in CASE_MATRIX §2. They cover:
- a closed theorem (closed-context sentence);
- an axiom used only inside an opaque proof (reported);
- an `Admitted` dependency (reported; kind recorded);
- each bypass category (reported);
- a `Module Type` parameter (not reported);
- an unused axiom (in P1, not in P2);
- a shadowed trusted prefix (`PROVENANCE_MISMATCH`, never PASS);
- an empty target set (EMPTY);
- a non-existent target (`TARGET_NOT_FOUND`);
- a deliberately unparseable query (`QUERY_ERROR`).

If a calibration case fails on version `V`, the affected property is INCONCLUSIVE(`CALIBRATION_FAILED`) for every case on `V`. The failure is recorded; no substitute is made.

## 10. Versions

As required by tasks/02_REPRODUCTION.md: Rocq **9.1.0**, **9.1.1**, and the **latest stable release, verified from official release sources on the execution date**, with exact versions recorded.
- An unavailable version is recorded as BLOCKED, never substituted.
- The script is version-independent text processing, but fixtures, build outcomes and oracle output are version-specific. Every case is therefore run per version.
- The existence and exact identity of 9.1.1 and of the latest stable release were **not** verified in CS001.1.
