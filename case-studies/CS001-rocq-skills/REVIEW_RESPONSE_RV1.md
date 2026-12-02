# CS001.1: response to supervisory review RV1

- **Review:** https://github.com/sidrlab/sres/pull/4#pullrequestreview-6142467010 (sidrlab, 2026-12-02T00:07:39Z, verdict **REVISE**, not owner acceptance)
- **Reviewed head:** `1334ef592e25c9cc431439f86e66f79300eb50ce`
- **Base:** `16da44cc0aac1971ab7a648a32fab05fd8026093`
- **Target:** `11cbe8807e6e572530bd56905e65b6861ec47dd3`
- **Response scope:** researcher authority only. No code patch, no experiment, no gate advancement, no merge, no CS001.2 work, no upstream contact. Questions that need the owner are in [OWNER_QUESTIONS.md](OWNER_QUESTIONS.md).
- **Preservation:**
  - v1 documents remain retrievable at `1334ef5`, and v1 permalinks are given in each revised document.
  - CP01 is unchanged (append-only).
  - All v1 observations and locators are carried into DEFECT_REGISTER v2 (§1 OBS table, §9 mapping).

**Disposition legend:**
- **Resolved**: addressed within researcher authority.
- **Partly**: addressed as far as possible, with a residual owner or CS001.2 item.
- **Owner**: needs an owner decision.

## 1. Blocking points

| RV | Review requirement (condensed) | Response / change | Where | Disposition |
|---|---|---|---|---|
| **RV01** | Predecessor designated but ASA0 acceptance not recorded; obtain owner decision; never self-approve | Recorded as **OQ-01**. CS001.1 is explicitly marked not acceptable until the owner decides. No self-approval. PR #3 state rechecked on 2026-12-02: open, no reviews | OWNER_QUESTIONS OQ-01; STATUS.md; CP02 | **Owner** |
| RV01 | Owner must classify disclosure before additional publication, especially concrete reproduction records | Recorded as **OQ-02**. Conservative default applied: the revised case design uses sentence-kind notation, not ready-to-run `.v` files; no run records exist; no upstream contact. v1 R1–R15 snippets were already public and are preserved, not expanded | OWNER_QUESTIONS OQ-02; CASE_MATRIX header | **Owner** (default applied) |
| **RV02** | Distinguish declaration inventory, dependency closure of selected compiled targets, and absence of proof-checking bypasses | Three properties P1 / P2 / P3 (P3_T, P3_M) defined formally, with witness classes showing they are not equivalent | ORACLE_SPEC §2–§3 | Resolved |
| RV02 | R1/R11 may have no selected theorem; R8 tests an unused interface | P2 with `T = ∅` gives **EMPTY**, never PASS. The axiom-only case is scored against P1 (C04). The Module Type case is scored as FALSE_ALARM against P1/P2 PASS (C14). Calibration K07, K08, K10 | ORACLE_SPEC §3, §7; CASE_MATRIX C04, C14, C20 | Resolved |
| RV02 | Expected oracle per property, target manifest and exact denominator fixed before running; valid empty scope vs failed discovery | Frozen manifest `M` and target manifest `T`; denominators `N1 = |M|`, `N2 = |T|`; coverage defined; EMPTY only if `N = 0` was declared and discovery succeeded, otherwise INCONCLUSIVE(`DISCOVERY_FAILED`) | ORACLE_SPEC §3, §7 | Resolved (as design) |
| RV02 | Bind to fresh compiled artefacts and the project load path; check compile/query failures, missing/stale artefacts, parser completeness, unchecked-typing diagnostics | From-scratch build; source and `.vo` digests; freshness rule; same `LP` for build and query, verified by `Print LoadPath` / `Locate Library`; total parser with `PARSE_INCOMPLETE`; name resolution; BYP records; optional `coqchk` cross-check `[CAL]` | ORACLE_SPEC §5, §6 | Resolved (as design) |
| RV02 | Name plus type is not provenance; pin trusted library artefacts | Provenance rule: kernel name + type + resolved physical `.vo` digest in `L_trusted`. Shadowed prefix gives `PROVENANCE_MISMATCH` (calibration K09) | ORACLE_SPEC §4; CASE_MATRIX K09, K14 | Resolved (as design) |
| RV02 | Allowed axioms are an explicit policy, not all stdlib axioms | `Π` is an explicit versioned list. Profiles are proposed, not adopted (OQ-03). Documented target lists are evaluated separately; lemma names map to ∅ | ORACLE_SPEC §4; OQ-03 | Resolved / **Owner** (profile choice) |
| RV02 | Define PASS/FAIL/INCONCLUSIVE and error causes; semantic verdict separate from exit status; report-only 0 is intentional for findings | Verdict algebra with monotone FAIL, full-precondition PASS, cause enumeration and aggregate rule. Script semantic verdict `v_S` is separate from `e_S`; report-only `S_FIND` with exit 0 is labelled intended. Comparison references C1, C2, C3 prevent scoring a weaker claim against a stronger property | ORACLE_SPEC §7, §8 | Resolved |
| **RV03** | R7 uses `x` before declaring it | Corrected order in **C05a** (declaration precedes use). All fixtures must be validated per version in CS001.2 | CASE_MATRIX C05a, §6 | Resolved |
| RV03 | For D05a, distinguish the name-filter failure from the declaration gate; each case isolates one cause | Gate model G_decl / G_scan / G_name. **C06** (header present, so only G_name decides) with paired control **C06c** (rename gives detection); also C06b (lemma name) and C07 (module) | CASE_MATRIX §1, C06–C07 | Resolved |
| RV03 | Add clean closed and explicitly allowed controls, genuine disallowed detection, compile/dependency errors, empty/no-target, partial coverage, query/parsing errors, version-specific outcomes | Clean: C01, C16. Allowed import: C02 (policy-dependent). Genuine detection: C03 (+ report-only). Compile error: C17. Missing dependency: C18. No target / non-existent / empty: C19a–c. Valid empty scope: C20. Partial coverage: C21. Query/parse error: K11, K12. Version-specific: C15a/b plus per-version execution | CASE_MATRIX §2–§3 | Resolved (as design) |
| RV03 | R14 must separate lexical detection from invalid encoding / compile failure | C27b scores the analyzer's lexical outcome separately from the compile outcome; positive control C27a | CASE_MATRIX C27a–b | Resolved |
| RV03 | R12 must specify the multi-target contract (documented CLI accepts one target) | Multi-target reclassified as outside the contract: **D07c, not a defect**, record-only case C26c. Unknown-flag handling kept as D07a (C26a–b) | DEFECT_REGISTER D07a–c; CASE_MATRIX C26 | Resolved |
| RV03 | R13 requires a non-privileged environment | C23/C24 require uid ≠ 0, recorded; all script cases run non-root | CASE_MATRIX header, C23, C24 | Resolved |
| RV03 | D05b/D10 cannot be closed by deterministic tests; predeclare a bounded behavioural experiment or defer/waive | Predeclared outline (units, prompt, pre-registered outcome, fixed n, CIs), **deferred**. Decision is OQ-04; gate reading is OQ-08 | CASE_MATRIX §5; OQ-04, OQ-08 | **Owner** (outline provided) |
| RV03 | Case-to-claim matrix including D06–D16; no silent omission | Disposition table covers every v2 register row, including static-only and "not a defect" items | CASE_MATRIX §4 | Resolved |
| RV03 | Mandatory versions 9.1.0, 9.1.1, latest stable verified at execution date | Required in ORACLE_SPEC §10 and the CASE_MATRIX header. BLOCKED if unavailable; no substitution. Existence of 9.1.1 / latest **not verified** in CS001.1 | ORACLE_SPEC §10 | Resolved (as requirement) |
| **RV04** | Distinguish conditional kernel soundness, statement fidelity, instruction obligations, implementation coverage and host behaviour | Guarantee layers **G1–G5** defined and applied to every register entry | DEFECT_REGISTER §0, §2 (G-layer column); ARCHITECTURE_AUDIT §12 | Resolved |
| RV04 | SKILL L20, L181, L206–L217 prescribe constraints; checkpoint's silence is not proof that agents ignore exits; autoprove L71 includes verify; L84 is a stop condition | D10 rewritten. An explicit "not claimed" list covers each of these points. The claim is narrowed to four specific G3/G4 gaps (non-equivalent alternatives; unspecified failure handling; regression asymmetry; no deterministic enforcement in the repo) | DEFECT_REGISTER §4 D10; ARCHITECTURE_AUDIT §4 rows | Resolved |
| RV04 | Reclassify as missing enforced assurance / ambiguous failure handling, not demonstrated non-blocking behaviour | Title and layer changed accordingly. No G5 claim. Composite system-level gap (CONS-2), not an independent mechanism | DEFECT_REGISTER D10, §3 | Resolved |
| RV04 | Distinguish authorised `axiomatic`/`sketch` rigor and progress checkpoints with remaining Admitted from a final verified proof | Stated explicitly. Severity is conditional: High only for final claims at `checked` rigor in R-S-only contexts | DEFECT_REGISTER D10, §8 | Resolved |
| **RV05** | "16 entries / 18 rows" is register structure, not 16 independent mechanisms | "16 root causes" withdrawn. Code locations are called **fix loci** (CH-1), with no independence claim; origin is CH-2. Counts are reported as register structure (§2) | DEFECT_REGISTER §2, §3, §9 | Resolved |
| RV05 | RC15/RC16 aggregate distinct issues | Split into D15a–d and D16a–f. D16e reclassified as not a defect. D15d newly registered (it was only a v1 FILE_REGISTER note) | DEFECT_REGISTER §2 | Resolved |
| RV05 | RC10 is system-level; RC12 mixes dated availability with an unused tool; D14 is a documented limitation | D10 → composite (CONS-2). D12 → D12a (dated META), D12b (Weak, conditional on inferred identity), D12c (OPEN). D14 → **DL** | DEFECT_REGISTER §2, §4 | Resolved |
| RV05 | Separate observations, candidate defects, causal hypotheses, documented limitations, consequences, open sub-claims, with conditional severity and route | Layer vocabulary (OBS / CD / DL / CH / CONS / OPEN); 41-row OBS table; route and G-layer columns; conditional severity | DEFECT_REGISTER §0–§3 | Resolved |
| RV05 | D05a bare axiom-only example is skipped by D02 | Example now includes a theorem header. The isolation argument is given explicitly | DEFECT_REGISTER §2 D05a, §3 CONS-1, §4 | Resolved |
| RV05 | Remove the "by construction user redeclaration" overstatement | Removed and corrected (vendored library sources can be scanned; R5 Classical_Prop.v L22 example) | DEFECT_REGISTER §4 D05a | Resolved |
| RV05 | D05b depends on more than short vs qualified printing | Five additional factors listed | DEFECT_REGISTER §4 D05b | Resolved |
| RV05 | D06 list differences are not automatically inconsistent | Rescoped into material conflict / immaterial for R-A / accuracy / possibly scoped | DEFECT_REGISTER §4 D06; ARCHITECTURE_AUDIT §7 | Resolved |
| RV05 | D12 snapshot is not universal unresolvability; server identity conditional | Dated wording; identity marked as inference; raw evidence E1 | DEFECT_REGISTER D12a/b; SOURCE_REGISTER S8 | Resolved |
| RV05 | D07 multi-target not a defect outside the one-target CLI | D07c, observation only, not a defect | DEFECT_REGISTER D07c | Resolved |

## 2. Non-blocking points

| Point | Response | Where | Disposition |
|---|---|---|---|
| Architecture §1: 3 Python + 3 Bash, not 2 + 4 | Corrected | ARCHITECTURE_AUDIT §1, §11 | Resolved |
| Script determinism is conditional on environment; host-enforced capability claims are not host observations | Stated | ARCHITECTURE_AUDIT §2.1, §2.2, §3 B6 | Resolved |
| D13: unscoped stash supported by official Git docs; prose-only engine not inherently a defect | Git docs cited (G1: v2.56.0 git-stash.adoc L55–L60, L283–L289). D13 split into D13a (wording vs asserted enforcement) and D13b (static+SEM) | DEFECT_REGISTER D13a/b; SOURCE_REGISTER G1 | Resolved |
| check_axioms.sh L44 discovery errors (process substitution) as a static hypothesis | Registered as **H-44** (OPEN), test case C24 | DEFECT_REGISTER; CASE_MATRIX C24 | Resolved (as hypothesis) |
| D15: smart_search performs a local search | Corrected (D15c, ARCHITECTURE §2.2, FILE_REGISTER note) | — | Resolved |
| D14: the bypass token only conditionally bypasses collaboration checks | Corrected, with locators L78–L80, L86–L91, L119–L149. H-14a added for L103 | DEFECT_REGISTER D14, H-14a; ARCHITECTURE §2.3 | Resolved |
| Absence of references does not prove non-use in all hosts | Qualified in D12b, D15b, ARCHITECTURE §2.2, §2.4 and FILE_REGISTER notes | — | Resolved |
| Reproducibility of external search/metadata: full refs, URLs, exit/HTTP status, pagination, raw evidence or digest | New capture **evidence/CS001-1-RV1/**: exact requests, gh exit codes, HTTP status lines, pagination notes, raw JSON bodies (headers stripped), triage of the tokenised issue search, SHA256SUMS | evidence/CS001-1-RV1/MANIFEST.md | Resolved |
| Preserve the generator or document equivalent deterministic validation | Generator committed (`tools/gen_file_register.py`). New validator (`tools/validate_file_register.py`), run 2026-12-02: 44/44 paths, blob, mode, bytes and lines match, 174,221 bytes, 0 errors | tools/; SOURCE_REGISTER E2 | Resolved |
| D12 metadata not independently rechecked by the reviewer; no claim of historical PyPI absence | Re-captured with raw evidence. Dated wording; explicit "no historical claim" | E1; D12a | Resolved |

## 3. Additional corrections found by the researcher during revision (disclosed)

1. **FILE_REGISTER `defects` column (v1).** It used IDs D17–D22, left over from a pre-final numbering, that do not exist in the v1 DEFECT_REGISTER. Several mappings were therefore unverifiable. The column was regenerated with v2 IDs. The v1 TSV is preserved at `1334ef5`.
2. **v1 ARCHITECTURE §2.4** said the API reference documents only `rocq_query`. It documents 8 tools. Corrected.
3. **v1 README locator** for "safety guardrails" was L17. It is **L4**. Corrected.
4. **v1 D06** cited axiom-eliminator L84 for reals. It is **L85**. Corrected in v2.
5. **D15d** (find_usages comment filter) existed only as a v1 FILE_REGISTER note. It is now registered.

## 4. Unchanged by design

- **Static evidence for D01, D02, D03a, D03b, D04 and D05a** (independently supported by the reviewer) is retained. Its wording changed from "Confirmed (static)" to "Supported (static)", to avoid implying runtime confirmation.
- **No new claims of novelty, priority, security impact or agent behaviour.**
