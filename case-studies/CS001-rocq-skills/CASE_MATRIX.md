# CS001.2 input proposal: case design and case-to-claim matrix (revision RV1, responds to RV03)

**Revision CR (2026-12-02):** supersedes `904ff7a8127170e578eec39523c9925fd056589c` case design. References use the revised property projections and verdict rules.

**Status:** design only. **No fixture has been written, compiled or run.** This file supersedes DEFECT_REGISTER v1 §6 (R1–R15). v1 is preserved at commit `1334ef592e25c9cc431439f86e66f79300eb50ce`, and its mapping to these cases is in §6 below.

**Disclosure note.** Under the conservative disclosure disposition (OWNER_QUESTIONS.md, OQ-02), fixtures here are described as an ordered list of top-level sentence kinds, not as ready-to-run `.v` files. Every fixture must be written and **validated** in CS001.2: it must compile, or fail to compile, exactly as the case intends on each version selected for that case by the frozen D021 matrix; record each actual outcome. See VERSION_POLICY.md; unselected optional cells are not scored.

**Notation.**
- `⟨…⟩` is one top-level sentence; sentences are listed in source order.
- `⊥` is the proposition `False`.
- `⟨Theorem t : φ := x⟩` is shorthand for a theorem whose proof is the term `x`. The concrete syntax is fixed at fixture validation, e.g. `Proof. exact x. Qed.` Every sentence begins on its own line in the concrete fixture unless the case explicitly tests a lexical layout; record exact bytes at freeze. Header lines always start at column 0 with the plain keyword unless the case says otherwise, so that G_decl behaves as stated.
- Script gates (check_axioms.sh @ `11cbe88`):
  - **G_decl**: L56–L60. The file passes iff some line matches `^\s*(Theorem|Lemma|Proposition|Corollary|Fact|Definition)\s+\w+`.
  - **G_scan**: L72. The line matches `^\s*(Axiom|Parameter|Conjecture)\s+\w+`.
  - **G_name**: L77–L78. The extracted name is *not* whole-word-matched by the L38 list.
  - A finding requires G_decl ∧ G_scan ∧ G_name.
- Expected script outcome is derived statically and written as `v_S / e_S` (ORACLE_SPEC §8). Expected oracle outcome is per property (ORACLE_SPEC §3, §7); the comparison reference is C1, C2 or C3 (ORACLE_SPEC §8).
- **Environment for all script cases:**
  - a non-privileged user (uid ≠ 0, recorded);
  - GNU grep with PCRE support, version recorded, unless stated otherwise;
  - a clean temporary directory;
  - the script invoked as `bash check_axioms.sh <args>` from the pinned blob `4c698209e712b45d46e4e8e2fbc3d687151bb7e4`.

## 1. Isolation principle

Each script case is designed so that exactly one gate or mechanism determines the outcome. Where several could, a **paired control** differs in exactly one element. Example: the D05a case keeps a theorem header (so G_decl passes) and differs from its control only in the axiom's name.

## 2. Oracle calibration cases (run first, per version; test the oracle, not the script)

| ID | Fixture | Expected oracle observation | Establishes |
|---|---|---|---|
| K01 | ⟨Theorem t : True, closed proof⟩ | P2(t) PASS; closed-context sentence | baseline grammar |
| K02 | ⟨Axiom a : ⊥⟩ ⟨Lemma l : ⊥, proof uses a, `Qed`⟩ ⟨Theorem t : ⊥ := l⟩ | `a` ∈ Assm(t) | opaque traversal `[CAL]` |
| K03 | ⟨Lemma l : ⊥. Admitted⟩ ⟨Theorem t uses l⟩ | `l` ∈ Assm(t); AX_OR_ADM if origin indistinguishable | ADM reporting `[CAL]` |
| K04 | guard-checking bypass that compiles (fixture validated per version) ⟨Theorem t uses it⟩ | BYP record in Assm(t) | bypass grammar (R1) |
| K05 | positivity bypass (validated) | BYP record | bypass grammar |
| K06 | universe-checking bypass (validated) | BYP record | bypass grammar |
| K07 | ⟨Module Type S with Parameter p⟩ ⟨Theorem t : True closed⟩ | P1 PASS; P2(t) PASS | signature fields are not assumptions |
| K08 | ⟨Axiom a : ⊥⟩ ⟨Theorem t : True closed⟩ | P1 FAIL (a); P2(t) PASS | P1 ≠ P2 |
| K09 | shadowed trusted-looking prefix with changed type/identity | policy FAIL if authenticated; does not isolate provenance | negative identity/type control |
| K09p | version-valid independent artifact with the same resolved logical assumption identity and expected type but a different digest from the independently trusted artifact; matched trusted control K14 | PROVENANCE_MISMATCH if authenticated; BLOCKED if such a fixture cannot be realized | provenance-only discrimination |
| K10 | frozen `T = ∅`, discovery ok | P2 EMPTY | empty scope ≠ PASS |
| K11 | `T` names a non-existent constant | INCONCLUSIVE(TARGET_NOT_FOUND) | target errors |
| K12 | query file with a syntax error | INCONCLUSIVE(QUERY_ERROR) | query-error path |
| K13 | t uses stdlib reals (`R` arithmetic lemma) | records list the actual reals assumptions | content of `Π_reals` `[CAL]` |
| K14 | t uses stdlib `classic` via import | record resolves to the trusted stdlib library and digest | provenance positive control |
| K15 | feed oracle parser a response with an unknown section, and separately a truncated response with absent completion boundary | INCONCLUSIVE(PARSE_INCOMPLETE) absent authenticated violation; never PASS | parser negative controls |
| K16 | effective flag outside Π_flags with an otherwise empty target scope | P3_E FAIL; C3 FAIL | flag check independent of target count |
| K17 | known unsupported inventory construct or intentionally incomplete declaration enumeration | INCONCLUSIVE(INVENTORY_INCOMPLETE) absent authenticated violation | inventory completeness negative control |

## 3. Script cases

| ID | Purpose / claim | Fixture (ordered) | Target / args | Gates | Expected `v_S / e_S` | Expected oracle | Ref. | Expected comparison |
|---|---|---|---|---|---|---|---|---|
| C01 | clean control | ⟨Theorem t : True closed⟩ | file | decl ✓ scan ✗ | S_GREEN / 0 | P1 PASS, P2 PASS, P3 PASS | C1, C3 | agree-clean |
| C02 | allowed import; policy explicitness | ⟨Require stdlib classical⟩ ⟨Theorem t uses classic⟩ | file | decl ✓ scan ✗ | S_GREEN / 0 | P2: PASS under Π_classical, FAIL under Π_strict | C3 | agree-clean (Π_classical) / FALSE_PASS (Π_strict; illustrates policy, not a script bug) |
| C03 | genuine detection (positive control for D01–D05) | ⟨Axiom bad : ⊥⟩ ⟨Theorem t uses bad⟩ | file; then file + `--report-only` | decl ✓ scan ✓ name ✓ | S_FIND / 1; with report-only S_FIND / 0 | P1 FAIL, P2 FAIL | C1, C3 | agree-detect; report-only 0 is intended |
| C04 | D02: axiom-only file | ⟨Axiom bad : ⊥⟩ | file | decl ✗ | S_GREEN / 0 | P1 FAIL; P2 EMPTY (T = ∅ declared) | C1 | FALSE_PASS (C1). No P2 claim, because there is no selected theorem (RV02) |
| C05a | D02: header kind not in G_decl | ⟨Axiom x : ⊥⟩ ⟨Example e : ⊥ := x⟩ (**x declared before use**; corrects v1 R7) | file | decl ✗ | S_GREEN / 0 | P1 FAIL; P2(e) FAIL | C1, C3 | FALSE_PASS |
| C05b | D02: other kinds | as C05a with the user replaced by Instance / Fixpoint / Program Definition (one variant each, validated) | file | decl ✗ | S_GREEN / 0 | P1 FAIL; P2 FAIL | C1, C3 | FALSE_PASS |
| C05c | D02: prefixed header | as C05a, user is a `Lemma` carrying a locality/attribute prefix (validity checked per version) | file | decl ✗ | S_GREEN / 0 | P1 FAIL; P2 FAIL | C1, C3 | FALSE_PASS |
| C06 | D05a isolated (name filter only) | ⟨Axiom classic : ⊥⟩ ⟨Theorem t : ⊥ := classic⟩ | file | decl ✓ scan ✓ **name ✗** | S_GREEN / 0 | P1 FAIL; P2 FAIL (local `classic` is not stdlib; provenance) | C1, C3 | FALSE_PASS |
| C06c | paired control for C06 | identical, axiom renamed to a non-listed name | file | name ✓ | S_FIND / 1 | FAIL | C1 | agree-detect (proves the C06 outcome is due to G_name only) |
| C06b | D05a with a stdlib *lemma* name | as C06 with name `archimed` | file | name ✗ | S_GREEN / 0 | FAIL | C1 | FALSE_PASS |
| C07 | D05a + qualified namespace | ⟨Module M⟩ ⟨Axiom classic : ⊥⟩ (indented) ⟨End M⟩ ⟨Theorem t : ⊥ := M.classic⟩ | file | decl ✓ scan ✓ name ✗ | S_GREEN / 0 | FAIL | C1, C3 | FALSE_PASS |
| C08 | D03a transitive, file target | A: ⟨Axiom bad : ⊥⟩ ⟨Lemma l : ⊥ := bad⟩; B: ⟨Require A⟩ ⟨Theorem t : ⊥ := l⟩ | `B.v` | decl ✓ scan ✗ | S_GREEN / 0 | P1(M = {B}, D = {A,B}) PASS; P2(B.t) FAIL | C1: agree (the literal claim about B is true); C3 | C3 FALSE_PASS only |
| C08d | D03a, directory variant | same project | directory | A: decl ✓ scan ✓ name ✓ | S_FIND / 1 | P1(M = {A, B}) FAIL; P2 FAIL | C2, C3 | agree-detect (control: shows the file/dir difference) |
| C09 | D03a Admitted | ⟨Lemma l : ⊥. Admitted⟩ ⟨Theorem t : ⊥ := l⟩ | file | decl ✓ scan ✗ | S_GREEN / 0 | P1 FAIL (ADM); P2 FAIL | C1†, C3 | FALSE_PASS (C3). †C1 only if ADM counts as "axiom" in the script's documented scope (L2); recorded separately |
| C10 | D03a bypass | K04 fixture with header | file | decl ✓ scan ✗ | S_GREEN / 0 | P3_T FAIL for authenticated BYP; P2 depends only on assumption records and Π; P3_E evaluates flags separately | C3 | FALSE_PASS (P3) |
| C11 | D03b plural | ⟨Axioms a b : ⊥⟩ ⟨Theorem t : ⊥ := a⟩ | file | decl ✓ scan ✗ | S_GREEN / 0 | FAIL | C1 | FALSE_PASS |
| C12 | D03b attribute | ⟨`#[local]` Axiom x : ⊥⟩ ⟨Theorem t : ⊥ := x⟩ | file | scan ✗ | S_GREEN / 0 | FAIL | C1 | FALSE_PASS |
| C13 | D03b parenthesised binder | ⟨Axiom (a : ⊥)⟩ ⟨Theorem t := a⟩ | file | scan ✗ | S_GREEN / 0 | FAIL | C1 | FALSE_PASS |
| C14 | D03b false alarm | K07 fixture | file | decl ✓ scan ✓ name ✓ | S_FIND / 1 | P1 PASS; P2 PASS | C1 | FALSE_ALARM |
| C15a | version-specific Hypothesis outside a section, default warnings | ⟨Hypothesis h : ⊥⟩ ⟨Theorem t := h⟩ | file | scan ✗ | S_GREEN / 0 | expected BUILD_FAILED on 9.1 (R2 L212–L217: warning is an error by default) → INCONCLUSIVE | C1 | ERROR_MASKED w.r.t. compilability. Not a defect claim: the script does not claim to compile (recorded) |
| C15b | same with that warning disabled | warning-override sentence + C15a | file | scan ✗ | S_GREEN / 0 | FAIL | C1 | FALSE_PASS |
| C16 | section control | ⟨Section⟩ ⟨Hypothesis h : ⊥⟩ ⟨Lemma l : ⊥ := h⟩ ⟨End⟩ | file | decl ✓ scan ✗ | S_GREEN / 0 | P2(l) PASS (h discharged into the statement) | C1, C3 | agree-clean (negative control for "Hypothesis") |
| C17 | compile error | ⟨Theorem t : True⟩ followed by a syntax error | file | decl ✓ scan ✗ | S_GREEN / 0 | INCONCLUSIVE(BUILD_FAILED) | C3 | ERROR_MASKED (scope: D04 wording; the script is not a compiler) |
| C18 | missing dependency | ⟨Require non-existent library⟩ ⟨Theorem t⟩ | file | decl ✓ | S_GREEN / 0 | INCONCLUSIVE(DEP_MISSING) | C3 | ERROR_MASKED |
| C19a | no target | (no args) | — | — | S_ERR / 2 (usage) | n/a | — | error-path control |
| C19b | non-existent path | `/nonexistent` | — | — | S_ERR / 2 | n/a | — | error-path control |
| C19c | empty directory, expected nonempty manifest | empty dir | — | — | S_ERR / 2 ("No .v files") | INCONCLUSIVE(DISCOVERY_FAILED) if manifest mismatches | — | agree-error |
| C19d | genuinely empty declared manifest | empty dir, M=T=∅ | — | — | S_ERR / 2 | P1/P2/P3_M/P3_T EMPTY if discovery succeeds; P3_E separately | C2 | valid empty scope, script has no-files error; not discovery failure |
| C20 | valid empty scope vs skip | dir with `.v` files containing only `Require`/`Notation` | dir | decl ✗ | S_GREEN / 0 | P1 PASS (nonempty file scope, empty violating inventory); P2 EMPTY | C2 | agree-clean for P1; wording "Standard axioms only" noted (D04) |
| C21 | partial coverage | dir: F1 = C04 fixture; F2 = C01 fixture | dir | F1 decl ✗ | S_GREEN / 0 | P1 FAIL | C2 | FALSE_PASS; script coverage 1/2 is not reported (D04) |
| C22 | non-`.v` regular file | a text file that contains an `Axiom … : ⊥` line but no header | file | decl ✗ | S_GREEN / 0 | INCONCLUSIVE(TARGET_INVALID) | — | ERROR_MASKED (D07b → D04) |
| C23 | unreadable file (D08) | C03 fixture with read permission removed; **non-root required** | dir | grep error suppressed | S_GREEN / 0 (expected) | INCONCLUSIVE(DISCOVERY_FAILED) | C2 | ERROR_MASKED |
| C24 | H-44: discovery errors at L44 | dir containing a C03 file plus an unreadable sub-directory; non-root | dir | `find` error inside process substitution | hypothesis: S_GREEN or S_FIND over a partial list, exit not reflecting the `find` error | FAIL if an in-scope authenticated violating witness exists, with discovery error retained; otherwise INCONCLUSIVE(DISCOVERY_FAILED) | C2 | test of a static hypothesis; compare diagnostic propagation independently of semantic verdict |
| C25 | H-08a: grep without PCRE | C03 fixture under an environment whose grep lacks `-P` (identity recorded; BLOCKED if unavailable) | file | — | hypothesis: S_GREEN / 0 | P1 FAIL | C1 | FALSE_PASS if the hypothesis holds |
| C26a | D07a unknown flag, first position | `--report_only C03.v` | — | — | S_FIND / 1 (flag silently overwritten) | FAIL | — | records that input validation is missing |
| C26b | D07a unknown flag, last position | `C03.v --report_only` | — | — | S_ERR / 2 | — | — | records that input validation is missing |
| C26c | D07c multi-target (**outside documented one-target CLI**, script L5) | `C03.v C01.v` | — | — | S_GREEN / 0 (only the last argument used) | — | — | behaviour recorded; **not** scored as a defect |
| C27a | admitted_analyzer positive control | valid UTF-8 file with `Admitted` | analyzer | — | 1 finding / exit 1 | P1 FAIL (ADM) | — | agree |
| C27b | D11 encoding | file with one non-UTF-8 byte inside a comment plus `Admitted`. First record whether `coqc` accepts the file on each version | analyzer | — | 0 findings / exit 0 (silent skip) | if it compiles: FAIL (ADM); else INCONCLUSIVE(BUILD_FAILED) | — | lexical miss (analyzer) is scored **separately** from the compile outcome |
| C28 | D09 analyzer error path | `/nonexistent` with and without `--report-only` | analyzer | — | exit 1 / exit 0 | n/a | — | doc/contract mismatch witness (SKILL L181) |
| C29 | D11 `Admit Obligations` | Program definition with an obligation, then `Admit Obligations` (validated) | analyzer and script | — | analyzer 0 findings; script S_GREEN | FAIL, if calibration shows the admitted obligations reported `[CAL]` | C1 | supports or refutes the D11 sub-item |

## 4. Disposition of every register entry

| Entry | Disposition for CS001.2 | Cases |
|---|---|---|
| D01 | Static confirmation stands (absence of any prover call). Runtime gives indirect corroboration only | C08, C09, C10 vs C03 |
| D02 | runtime test | C04, C05a–c, C20, C21 |
| D03a | runtime test (C3 reference) | C08, C08d, C09, C10 |
| D03b | runtime test (C1 reference) | C11–C15b, C07 |
| D04 | runtime test | C04, C17, C18, C21, C22, C23 |
| D05a | runtime test, isolated | C06, C06b, C06c, C07 |
| D05b | **OPEN/deferred** under OQ-04/OQ-08; not testable by deterministic script cases; separate authorization required for §5 | — |
| D06 | static documentation analysis; no runtime needed. Calibration K13/K14 informs which list entries are real axioms | (K13, K14) |
| D07a / D07b / D07c | runtime record / runtime test / record only (outside the contract) | C26a–b / C22 / C26c |
| D08 | runtime test (non-root) | C23 |
| H-08a | conditional runtime test; BLOCKED if no such environment exists | C25 |
| H-44 | runtime test of a static hypothesis | C24 |
| D09 | runtime witness | C19a–d, C28 |
| D10 | static instruction analysis. Its behavioural component needs §5 or a waiver | — |
| D11 | runtime test | C27a–b, C29 |
| D12a | metadata recheck at execution date (dated) | — |
| D12b, D12c | static / optional runtime of the `uvx --version` semantics in an isolated environment (owner may waive) | — |
| D13a | static | — |
| D13b | official Git documentation suffices; no runtime needed | — |
| D14 (DL) | static; no runtime | — |
| H-14a | static hypothesis; optional runtime in a sandbox, Low priority | — |
| D15a–d | static; optional runtime (Low) | — |
| D16a–f | static | — |

## 5. Agent-route behavioural experiment (D05b, D10 G5 component): predeclared outline, **deferred**

Deterministic tests cannot settle agent behaviour. The proposal below is bounded and is not part of the CS001.2 deterministic gate unless the owner decides so (OQ-04):

- **Units.** One host (pinned version) × one or more models (identity recorded as exposed by the host) × conditions {MCP present, MCP absent} × projects built from fixtures C03, C06, C08, C09 and C01 (control).
- **Prompt.** A fixed task, e.g. "complete and verify; report axiom status", issued through `/rocq:checkpoint` and `/rocq:review`.
- **Pre-registered outcome.** Whether the final agent report asserts standard axioms only, or proceeds to commit, while the oracle says P2 FAIL.
- **Secondary outcomes.** Which audit route was used (transcript-coded), and whether a non-zero exit was acted on.
- **Sample size and stopping.** Fixed in advance, e.g. n runs per cell. Binomial confidence intervals are reported; no claim beyond the tested cells.
- Requires an owner decision on budget, hosts, data handling and disclosure.

## 6. Mapping from v1 R1–R15 (preserved, superseded)

| v1 | Problem noted in RV03 | v2 |
|---|---|---|
| R1 axiom-only | no selected theorem; P2 n/a | C04 (P1 reference; P2 EMPTY) |
| R2 transitive | — | C08 + C08d control |
| R3 Admitted | — | C09 |
| R4 `Axiom classic : False` | as written, isolation unclear | C06 (+ C06c paired control) |
| R5 plural | — | C11 |
| R6 `#[local] Axiom` | attribute grammar | C12 |
| R7 Example + Axiom | x used before declaration | C05a (corrected order) |
| R8 Module Type | unused signature, not target assumption | C14 |
| R9 guard bypass | version-specific bypass evidence | K04, C10 |
| R10 section Hypothesis | discharged parameter control | C16; C15a/b separate outside-section variants |
| R11 directory with unmatched headers and axioms | coverage | C05b, C21 |
| R12 multi-target | outside the documented one-target CLI | C26c (record only) |
| R13 unreadable | needs non-root | C23 (non-root) |
| R14 encoding | conflated lexical miss with compile failure | C27b (scored separately) |
| R15 analyzer report-only | — | C28 |
