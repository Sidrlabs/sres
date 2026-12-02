# CS001.1 Source Register

All sources were accessed on **2026-12-01 (UTC)**. External content is treated as untrusted data. Tiers:
- **P**: primary (pinned source code or official reference).
- **M**: upstream metadata (API state at access time).
- **S**: secondary (third-party report, analog).
- **C**: prior SRES candidate claim. A claim to verify, not evidence.

## S1. Target

| ID | Tier | Source | Pin / locator | Use |
|---|---|---|---|---|
| T1 | P | `LLM4Rocq/rocq-skills` git repository | commit `11cbe8807e6e572530bd56905e65b6861ec47dd3`, tree `93a0ea64afd2828c8b8fbbc90c95aca118a89706`; per-file blobs in [FILE_REGISTER.tsv](FILE_REGISTER.tsv) | Object of audit; all 44 files read |
| T2 | P | Target history (5 commits, all authored by Marc Lelarge) | `d41e773` 2026-04-01T16:01:48+02:00 "initial rocq-skills plugin — translated from lean4-skills" (message carries a Claude Opus 4.6 co-author trailer); `264a3f8` 17:20:58 add rocq_goal + doctor version check; `e9c79b8` 17:21:51 Apache License 2.0; `0226a5c` 2026-04-02T09:28:46 revert of `264a3f8`; `11cbe88` 09:29:15 doctor rocq-mcp version check | Provenance. `check_axioms.sh` was touched only by `d41e773` |
| T3 | M | `gh api repos/LLM4Rocq/rocq-skills` | default `main` = `11cbe88`; created 2026-04-01T14:03:26Z; pushed 2026-04-02T07:30:26Z; 14 stars; 1 fork (`jimmysitu/rocq-skills`, also at `11cbe88`); license Apache-2.0 | Upstream recheck: no newer commits |
| T4 | M | issues / pulls / releases / tags / security-advisories / community profile | 0 issues (open or closed), 0 PRs, 0 releases, 0 tags, 0 advisories; community health 25%; no CONTRIBUTING, SECURITY, CODE_OF_CONDUCT | No in-repo reports; no disclosure policy file |

## S2. Parent project (translation source)

| ID | Tier | Source | Pin / locator | Use |
|---|---|---|---|---|
| L1 | P | `cameronfreer/lean4-skills`, MIT (`LICENSE` "Copyright (c) 2025 Lean 4 Theorem Proving Skill Contributors") | contemporaneous commit `562b67d059b6cd8e3ede2b94400454c3151c884c` (2026-03-31T02:04:11+02:00, last commit before `d41e773`); HEAD at access `3f913c66251b8712bb58e6ce83a453fa96e3f94f` (2026-11-07) | Comparison baseline |
| L2 | P | `plugins/lean4/lib/scripts/check_axioms_inline.sh` @ `562b67d` | blob `0e3d7ed07292c2be6bbd7246e44b3aa5200861c2`; L15–18 limitations, L47–56 appends `#print axioms` and runs `lake env lean`, L70 standard-axiom regex | Parent performs a **semantic** query. The Rocq translation has no equivalent call (D01) |
| L3 | P | `plugins/lean4/skills/lean4/SKILL.md` @ `562b67d` | L14 "if it compiles with no sorries and standard axioms only, the proof is sound"; L223 standard axioms | Origin of the SKILL.md L14 soundness sentence |
| L4 | S | lean4-skills issue #35 | https://github.com/cameronfreer/lean4-skills/issues/35 (closed 2026-03-09): directory inputs and marker-grep bug | Analog |
| L5 | S | lean4-skills issue #92 / PR #99 | https://github.com/cameronfreer/lean4-skills/issues/92 ("documentation overclaims coverage; script mutates source files"), PR https://github.com/cameronfreer/lean4-skills/pull/99 "relabel axiom checker as best-effort", both closed 2026-04-01T19:54Z, about 4 h **after** `d41e773` | Analog of D10. The fix post-dates the translation point |
| L6 | S | lean4-skills issue #132 / PR #145 | https://github.com/cameronfreer/lean4-skills/issues/132 "green verdict after checking zero declarations"; PR https://github.com/cameronfreer/lean4-skills/pull/145 "refuse zero-coverage green verdict", closed 2026-07-04 | Analog of D02/D04 in the parent. No priority claim either way |

## S3. Inferred MCP dependency

| ID | Tier | Source | Pin / locator | Use |
|---|---|---|---|---|
| M1 | M | Documented link `https://github.com/rocq-mcp/rocq-mcp` (README.md L52 of T1) | `gh api repos/rocq-mcp/rocq-mcp` → 404; `git clone` fails | D12 |
| M2 | M | PyPI `rocq-mcp`, `rocq_mcp`, `rocqmcp`, `coq-mcp` | `https://pypi.org/pypi/<name>/json` and `/simple/<name>/` → 404 | D12: `uvx rocq-mcp` (README L67, L70) and doctor's PyPI comparison have no resolvable package at access time |
| M3 | P | `LLM4Rocq/rocq-mcp`, Apache-2.0, created 2025-08-22 | contemporaneous `fc95e58e135e7260635c1ba41834bbc1e0f5521e` (2026-04-02T09:18:05+02:00, v0.2.0); HEAD `dc92feed7eb1bcecf073040d11030f8d56d2b7bf` (2026-12-01T16:57:26+01:00); tags 0.1.0, 0.2.0, 0.3.1, 0.4.0 | **Inferred** actual dependency. Basis: same org, package name, `mcp__rocq-mcp__*` tool names. Not documented by T1 |
| M4 | P | rocq-mcp README @ `fc95e58` | blob `66cee6f84cb019717ec31d4c3036d871088aea61`; install `uv pip install -e .` from clone (L21), `[interactive]` extra needs pytanque from git and `pet` (L24–30). HEAD README still installs from source (L32) | D12 |
| M5 | P | rocq-mcp `server.py` @ `fc95e58` | blob `bbf8d069cf1588ef587eb12e94556fe4711a6986`; tools: rocq_compile, rocq_compile_file, rocq_verify, rocq_query, rocq_assumptions, rocq_toc, rocq_notations, rocq_start, rocq_step_multi, rocq_check | `rocq_assumptions` (Print Assumptions + classification closed / standard_only / suspicious) exists but is never referenced by T1 |
| M6 | P | rocq-mcp `verify.py` @ `fc95e58` L576–745 | blob `e1d6185446cde98581b23b3a259ae5fd350161d2`; `_KNOWN_SAFE_AXIOMS`; qualified-prefix rule; `Module M.` sandbox; phase-3 fallback blocks Axiom/Parameter/Conjecture | A third standard-axiom list (D06). Shows the MCP route is materially stronger than the script route. Residual MCP-side identity questions are out of target scope |
| M7 | M | rocq-mcp `pyproject.toml` @ `fc95e58` | blob `f71fc69c23b0c08c877181bdd512ce02ca3333ec`; version 0.2.0 | Version at translation time |
| M8 | M | rocq-mcp closed issues #37–#41 (HEAD era) | e.g. #39 "Compile with `rocq c` by default; replace coqc", #40 "Replace pytanque/coq-lsp with pyrocq" | Later API/toolchain drift relative to T1's `coqc`/pet assumptions. Hypothesis input for CS001.2 only |

## S4. Rocq language semantics (official)

| ID | Tier | Source | Pin / locator | Use |
|---|---|---|---|---|
| R1 | P | Rocq refman `doc/sphinx/proof-engine/vernacular-commands.rst`, tag `V9.1.0` (tag object `93c066ca…`) | blob `89de43622854d2fbf3e8552dd6fda9b013b20a3d`; L434–440 `Print Assumptions`: "Displays all the assumptions (axioms, parameters and variables) a theorem or definition depends on"; L1107–1139: unchecked fixpoints / (co)inductives / type-in-type are printed by Print Assumptions | Oracle semantics. Unchecked typing flags are invisible to a textual scan (D03) |
| R2 | P | Rocq refman `doc/sphinx/language/core/assumptions.rst`, `V9.1.0` | blob `ff017a2ee05e416f697c94d1a17e320f04693eed`; L162–175 assumption tokens Axiom(s), Conjecture(s), Parameter(s), Hypothesis/Hypotheses, Variable(s); L182–185 `local` attribute; L212–217 Variable/Hypothesis outside sections "behaves as #[local] Parameter / #[local] Axiom"; the warning "is an error by default" | D03 grammar coverage. Lowers the severity of the Hypothesis vector on 9.1 |
| R3 | P | Rocq refman `doc/sphinx/proofs/writing-proofs/proof-mode.rst`, `V9.1.0` | blob `3d287509818a62170d74a885fc05a13207c56cad`; L235–238 `Admitted` "declare[s] the initial goal as an axiom" | Admitted lemmas are assumptions (D03) |
| R4 | P | Rendered refman pages, rocq-prover.org/doc/V9.1.0/refman | vernacular-commands.html and proof-mode.html (fetched) | Cross-check of R1/R3 rendering |
| R5 | P | `rocq-prover/stdlib` tag `V9.1.0` = `b383e2c015ef3ac0c6c6550975ec52fc6a405355` | `theories/Logic/Classical_Prop.v` (blob `2a0df5d7…`) L22 `Axiom classic`, L24 `Lemma NNPP`, L99 `Lemma proof_irrelevance`; `FunctionalExtensionality.v` (`bddd622c…`) L26 `Axiom functional_extensionality_dep`, L30 `Lemma functional_extensionality`; `PropExtensionality.v` (`e2239365…`) L14 `Axiom propositional_extensionality`; `ProofIrrelevance.v` (`bde37356…`) L15 `Axiom proof_irrelevance`; `JMeq.v` (`28e4255b…`) L61 `Theorem JMeq_eq`; `Eqdep.v` (`8ead37e8…`) L28 `Axiom eq_rect_eq`; `Reals/Raxioms.v` (`590c63a7…`) L125–453 `Lemma` Rplus_comm, Rplus_assoc, Rplus_0_l, Rmult_comm, Rmult_assoc, Rmult_1_l, R1_neq_R0, archimed, completeness; `Reals/Rdefinitions.v` (`800e03c0…`) L38–63 Parameters only inside `Module Type RbaseSymbolsSig` (implemented by `RbaseSymbolsImpl`), L166 `Lemma total_order_T`; `Reals/ClassicalDedekindReals.v` (`afc80ff1…`) L110/L115 `Axiom sig_forall_dec`, `Axiom sig_not_dec` | D05/D06: several names on the "standard axiom" lists are **lemmas** in Stdlib 9.1, and the actual Reals axioms are absent from most lists |

## S5. Related public reports (secondary)

| ID | Tier | Source | Finding | Use |
|---|---|---|---|---|
| X1 | S | `gh search issues "rocq-skills"`, `"check_axioms.sh rocq"`, `"LLM4Rocq"` | No report about rocq-skills found | Absence of evidence only. **Not** a novelty claim |
| X2 | S | Ethan826/durable-effect#36 https://github.com/Ethan826/durable-effect/issues/36 (created 2026-11-22, closed) "The Coq axioms gate passes with a module-level proof of False" | A *different* project's Coq axiom gate missed module-level `Hypothesis … : False` and unchecked definitions. Body read only as far as its summary paragraphs | Independent analog for the D03 class; not about rocq-skills |
| X3 | S | rocq-community/rocq-lsp#1088 https://github.com/rocq-community/rocq-lsp/issues/1088 (closed 2026-05-01) "petanque/get_state_at_pos returns proof_finished=true inside Admitted proof bodies" | Upstream tool behaviour that can mislead agent-mediated proof-state checks | Context for agent-mediated route reliability. Not a target defect |

## S6. Prior SRES candidate claims (to verify, not evidence)

| ID | Tier | Source | Pin | Status after CS001.1 |
|---|---|---|---|---|
| C1 | C | R0 candidate K08 (`research/r0-landscape`, research/R0/SOURCE_REGISTER.md L18) | `1f6dc50` | K08 links SKILL.md#L8 as "Rocq skill". At the target SHA, L8 is the skill overview ("scripted primitives for Admitted analysis, axiom checking, and error parsing"), so the locator is consistent. K08 does not cite the soundness sentence, which is at **L14**. K08 links check_axioms.sh#L54-L88; re-read in full here |
| C2 | C | R0 COMPARISON.md L14 | `1f6dc50` | Independently re-derived: empty declaration set skips the file (D02); no assumption query (D01); textual scan (D03); imported assumptions escape (D03a) |
| C3 | C | R0 F01 (Rocq 9.1.0 refman, "Unverified") | `1f6dc50` | Now verified for Print Assumptions / Admitted / assumption forms against V9.1.0 sources R1–R3 |
| C4 | C | CS001 PLAN.md D01–D05 | `16da44c` | Examined independently. See DEFECT_REGISTER |

## S7. Not obtained / limitations

- No Rocq/coqc run, so no observed `Print Assumptions` output format. It is open whether Rocq 9.1 prints short or qualified names (relevant to agent-side D05b).
- No access to any private channel of the author. No contact was made, by constraint.
- rocq-mcp was read partially (M4–M7), not audited.
- Ethan826/durable-effect#36 and rocq-lsp#1088 were not studied beyond their summaries.

## S8. Added in revision RV1 (accessed 2026-12-02 UTC)

| ID | Tier | Source | Pin / locator | Use |
|---|---|---|---|---|
| G1 | P | Git documentation source `Documentation/git-stash.adoc`, `git/git` tag `v2.56.0` (tag object `2478544319491bbd2a42cc57a83e3d2f4730a280`) | blob `fc6a9a008cf207ce773cd191634278656075a30c`. L32–L35: "saves your local modifications away and reverts the working directory to match the HEAD commit". L55–L60: `push` "Save[s] your local modifications … and roll[s] them back to HEAD (in the working tree and in the index)". L283–L289: with `<pathspec>`, "records the modified states only for the files that match the pathspec … leaving files that do not match the pathspec intact" | D13b (official semantics). Rendered page https://git-scm.com/docs/git-stash also fetched |
| E1 | M | SRES evidence capture [evidence/CS001-1-RV1/](evidence/CS001-1-RV1/MANIFEST.md) | raw API/PyPI responses, HTTP status lines, exact requests, pagination, `SHA256SUMS`; access time 2026-12-02T00:16:55Z | Replayable re-capture of T3, T4, M1, M2, M3 tags and X1. Refines X1 (below) |
| E2 | — | SRES-authored tools [tools/gen_file_register.py](tools/gen_file_register.py), [tools/validate_file_register.py](tools/validate_file_register.py) | validator run 2026-12-02: `sha=11cbe88… tree_entries=44 register_rows=44 total_bytes=174221 errors=0` (exit 0) | Deterministic validation of FILE_REGISTER.tsv against the pinned tree. Reads git objects only; executes no upstream code |

**Refinements to earlier rows (earlier text preserved above):**

- **X1.** The 2026-12-02 recheck (E1) found the following.
  - `gh search issues "rocq-skills"` returns 75 hits because GitHub tokenises the hyphenated term. 0 of them contain the literal `rocq-skills`, and 0 contain `LLM4Rocq/rocq-skills`, in title or body.
  - `"check_axioms.sh rocq"` returns 0 hits.
  - `"LLM4Rocq"` returns 7 hits. Judged by title only, none is about rocq-skills.
  - This remains absence of evidence only.
- **M1/M2.** These are dated observations (2026-12-01 and 2026-12-02). They make no claim about other dates or channels, and no claim of historical PyPI absence.
- **M3.** Server identity remains an inference.
- **R1–R5.** These citations were made by the SRES researcher from the stated blobs. The supervisory review did not independently replay every external reference.
