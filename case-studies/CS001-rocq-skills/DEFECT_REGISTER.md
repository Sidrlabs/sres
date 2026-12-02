# CS001.1 Defect Register, v2 (revision RV1): LLM4Rocq/rocq-skills @ `11cbe8807e6e572530bd56905e65b6861ec47dd3`

**Status:** researcher revision after supervisory review (PR #4 review 6142467010, verdict REVISE). **Not accepted.** Nothing was executed.

**v1 is preserved unchanged** at https://github.com/sidrlab/sres/blob/1334ef592e25c9cc431439f86e66f79300eb50ce/case-studies/CS001-rocq-skills/DEFECT_REGISTER.md. Every v1 observation and locator is carried forward. The v1 → v2 mapping is in §9, and the response to each review point is in [REVIEW_RESPONSE_RV1.md](REVIEW_RESPONSE_RV1.md).

Paths are relative to `plugins/rocq/` at the target SHA unless stated otherwise. Source IDs refer to [SOURCE_REGISTER.md](SOURCE_REGISTER.md).

## 0. Vocabulary (responds to RV04, RV05)

**Layers of a claim.** Each entry carries exactly one layer:

| Layer | Meaning |
|---|---|
| **OBS** | Source observation: a located fact in a pinned source. No judgement |
| **CD** | Candidate defect: OBS + the reference it conflicts with (the artefact's own comment, documentation or CLI contract, or official Rocq/Git semantics) + affected route. "Candidate" because no runtime witness exists and author intent is unknown |
| **DL** | Documented limitation: the artefact itself states the limitation. Recorded, not counted as a defect |
| **CH** | Causal hypothesis: a claim about *why* or *how independent* something is. Not established |
| **CONS** | Consequence chain: an outcome that follows if several CDs hold together (§3). Not a separate defect |
| **OPEN** | Open sub-claim: evidence is insufficient either way |

**Evidence type.**
- `S`: static source, plus documented bash/grep/Python semantics.
- `SEM`: official Rocq or Git documentation, or Rocq stdlib source.
- `META`: dated upstream metadata. True only for the access date.
- `BEH`: observed agent/host behaviour. **No BEH evidence exists in CS001.1.**

**Status of a CD.**
- `Supported (static)`: the source text shows the mechanism, given the cited semantics. This replaces v1's "Confirmed (static)": the reviewer independently supported D01, D02, D03a, D04 and the D05a mechanism, but no runtime confirmation exists.
- `Supported (static+SEM)`: the same, with official documentation for the semantics.
- `Weak`: plausible, but depends on an interpretation of intent or contract.

**Guarantee layers (RV04).**

| Layer | Content | Who/what provides it |
|---|---|---|
| G1 | Conditional kernel soundness: a kernel-checked term inhabits the statement *relative to* its assumptions and the trusted base | Rocq kernel |
| G2 | Statement fidelity: the formal statement is the intended one | Humans / instructions (header fence); out of oracle scope |
| G3 | Instruction-level obligations: what the agent is told to do | SKILL/commands/agents prose |
| G4 | Implementation coverage: what deterministic code in the repo actually checks | scripts, hooks |
| G5 | Actual host/agent behaviour | not observed |

**Routes.**
- **R-S**: script route, `check_axioms.sh` / `admitted_analyzer.py`.
- **R-A**: agent route. The agent issues `rocq_query("Print Assumptions …")` through the MCP and interprets the output.
- **R-V**: external `rocq_verify` (MCP).
- **R-W**: workflow and instruction text.
- **R-H**: host integration (install, hooks, environment).

**Severity is conditional** (SRES-internal; *not* a security rating):
- **High**: in the stated context, a final verification claim at full rigor could rest on this route alone, and the CD can turn a non-standard assumption into a "standard axioms only" verdict.
- **Medium**: coverage is weakened or users are misled, but another route in the same context would plausibly catch the problem.
- **Low**: no direct effect on an assumption verdict.

No exploitability, security impact, priority or novelty is claimed.

## 1. Source observations (OBS)

Each line is a located fact. CDs in §2 cite these IDs.

| ID | Observation | Locator | Ev. |
|---|---|---|---|
| O01 | `check_axioms.sh` loop over declarations has body `:`; the comment says "For each declaration, check Print Assumptions … fall back to searching for explicit Axiom/Parameter declarations" | L62–L69 | S |
| O02 | No file in `lib/scripts/` invokes `coqc`, `rocq`, `make`, `coqchk` or any MCP tool | all 6 scripts (3 Python, 3 Bash) | S |
| O03 | Script header: "Check for non-standard axioms in Rocq .v files"; SKILL table: "Check for non-standard axioms"; axiom-eliminator: "for file-wide audit" | L2; SKILL L171; axiom-eliminator L18 | S |
| O04 | Declaration extraction is restricted to line-initial `Theorem|Lemma|Proposition|Corollary|Fact|Definition`; an empty result skips the file before the axiom scan | L56, L58–L60, L72 | S |
| O05 | Axiom scan regex `^\s*(Axiom|Parameter|Conjecture)\s+\w+`, per file, text only | L72 | S |
| O06 | Name filter: bare identifier, whole-word match against an 18-name BRE list that includes `Raxioms` and several stdlib lemma names | L38, L77–L78 | S |
| O07 | Verdict: if no finding, prints `Standard axioms only` and exits 0. No count of files, skips, errors or declarations | L86–L88 | S |
| O08 | grep stderr is discarded and failures are coerced to empty output (`2>/dev/null || true`) | L56, L72 | S |
| O09 | Arguments: anything except `--report-only` overwrites `TARGET`. A regular-file target is not suffix-checked. Usage line documents one target | L5, L25–L30, L41–L42 | S |
| O10 | File discovery uses `mapfile -t FILES < <(find … | sort)`. The status of `find`/`sort` inside the process substitution is not checked | L44 | S |
| O11 | Exit codes: 0 clean, 1 findings (0 with `--report-only`), 2 error | L15–L18, L34, L49, L92–L96 | S |
| O12 | Lean parent `check_axioms_inline.sh` @ `562b67d` runs `#print axioms` via `lake env lean` | L2 L47–L56 | S |
| O13 | `Print Assumptions` "displays all the assumptions (axioms, parameters and variables) a theorem or definition depends on"; unchecked fixpoints, (co)inductives and type-in-type constants are printed by it | R1 L434–L440, L1107–L1139 | SEM |
| O14 | `Admitted` declares the initial goal as an axiom | R3 L235–L238 | SEM |
| O15 | Assumption commands include plural forms and Hypothesis/Variable. `local` attribute applies. Variable/Hypothesis outside a section behaves as `#[local]` Parameter/Axiom, and that warning is an error by default | R2 L162–L185, L212–L217 | SEM |
| O16 | Stdlib V9.1.0: `classic`, `functional_extensionality_dep`, `propositional_extensionality`, `proof_irrelevance` (ProofIrrelevance.v), `eq_rect_eq`, `sig_forall_dec`, `sig_not_dec` are `Axiom`s. `NNPP`, `functional_extensionality`, `JMeq_eq`, `Rplus_comm`, `Rplus_assoc`, `Rplus_0_l`, `Rmult_comm`, `Rmult_assoc`, `Rmult_1_l`, `R1_neq_R0`, `archimed`, `completeness`, `total_order_T` are lemmas/theorems. Rdefinitions `Parameter`s appear only inside `Module Type RbaseSymbolsSig` | R5 | SEM |
| O17 | Six "standard axiom" lists, three of which assert exhaustiveness ("All others reported/flagged as non-standard") | SKILL L217; formalize L84–L86; axiom-eliminator L78–L87; references/axiom-elimination L11–L23; script L7–L13 and L38 | S |
| O18 | SKILL soundness sentence; "never … add axioms without explicit permission"; report-only contract "real errors still exit 1"; "Keep stderr visible"; Quality Gate (compile, zero Admitted, Print Assumptions, rocq_verify) | SKILL L14, L20, L181, L182, L206–L215 | S |
| O19 | MCP marked not required; `scripts_only` profile limitations list proof sessions, tactic testing, diagnostics and search, but not the axiom audit | SKILL L122, L138–L146 | S |
| O20 | Workflows give script and Print Assumptions as alternatives | checkpoint L35–L39; review L71; formalize L88; references/axiom-elimination L25–L35; axiom-eliminator L16–L23 | S |
| O21 | checkpoint: "Will NOT create checkpoint if build fails". No stated action for axiom findings. Admitted is counted, not gated | checkpoint L40–L43, L62, L69–L74 | S |
| O22 | autoprove: Work phase validates with `rocq_compile` and runs `rocq_verify` (L71). "Completion — all Admitted in scope are filled" is a stop condition (L82–L84). Default `--commit=auto` (L42, L74) | autoprove | S |
| O23 | Cycle-engine regression = new Admitted, build fails, header modified, budget exceeded (no axiom criterion) | cycle-engine L115 | S |
| O24 | formalize rigor table: `axiomatic` allows non-standard axioms "if in ledger"; `sketch` allows Admitted and axioms; "Silent global axiom" FAILs at all rigors; `ledger` and "silent global axiom" are not defined anywhere | formalize L57–L63 | S |
| O25 | `admitted_analyzer.py` returns `[]` on `OSError`/`UnicodeDecodeError`; per-line regexes `\bAdmitted\s*\.` and `\badmit\s*\.`; "no files" → exit 1, or 0 with `--report-only` | L34–L36, L57, L72, L151–L153 | S |
| O26 | README links `https://github.com/rocq-mcp/rocq-mcp` and installs `uvx rocq-mcp`. doctor compares against PyPI with `uvx --version rocq-mcp` | README L52, L67, L70; doctor L46, L51, L116–L117 | S |
| O27 | The documented repo returned 404. PyPI `rocq-mcp`/`rocq_mcp`/`rocqmcp`/`coq-mcp` returned 404 (JSON and simple index) | evidence/CS001-1-RV1 (2026-12-02T00:16:55Z); v1 check 2026-12-01 | META |
| O28 | `LLM4Rocq/rocq-mcp` @ `fc95e58` exposes `rocq_assumptions` and `rocq_compile_file`. No file of the target mentions either name. The target's API reference documents 8 tools (`rocq_start`, `rocq_check`, `rocq_step_multi`, `rocq_compile`, `rocq_query` incl. a `Print Assumptions` example, `rocq_toc`, `rocq_notations`, `rocq_verify`) | M5; references/rocq-mcp-tools-api.md L9–L16, L112 | S |
| O29 | admitted-filler-deep: "Engine creates path-scoped snapshot … rolls back", "Engine enforces `--deep-scope` …". No engine code exists in the repo | admitted-filler-deep L73–L75; tree inventory | S |
| O30 | Snapshot is `git stash push -m "pre-deep: file:line"` with no pathspec | cycle-engine L111 | S |
| O31 | Git: `stash push` "Save[s] your local modifications … and roll[s] them back to HEAD (in the working tree and in the index)". With a pathspec, only matching files are recorded and rolled back | git v2.56.0 Documentation/git-stash.adoc L55–L60, L283–L289 (G1) | SEM |
| O32 | Hook matcher is `Bash` only. guardrails exits 0 early when disabled (L5), when the command is empty or unparsable (L45), or when the cwd is not a Rocq project and not forced (L64–L67). The bypass token only affects collaboration ops under `ask` policy (L78–L80, L91); `block` ignores it (L86–L88); destructive ops are "never bypassable" (L119–L149). The push check is skipped when the command also matches `\bstash\b.*\bpush\b` (L103) | hooks.json; guardrails.sh | S |
| O33 | plugin README documents the guardrail scope (git ops only) and the override variables | plugin README L77–L93 | S |
| O34 | `find_golfable.py`: `filter_fp` is accepted (L17, L132) and never used | find_golfable.py | S |
| O35 | `parse_rocq_errors.py` categories differ from the proof-repair `errorType` schema. No file references the script | parse_rocq_errors.py L54–L77; proof-repair L13; grep | S |
| O36 | `smart_search.sh` header promises "Coq standard library (coqc + Search)" and `--dir=`. The code performs a **local grep search** with a positional directory, then prints suggestions for stdlib search | L2–L12, L14–L32 | S |
| O37 | README "MIT licensed"; LICENSE is Apache-2.0; parent is MIT | README L91; LICENSE; L1 | S |
| O38 | Lean residue: `--deep-sorry-budget`, `--scope=sorry`, "Files are restored after analysis"; review template pre-filled "Standard axioms only" | prove L31, autoprove L31, autoformalize L32, cycle-engine L107/L122; review L11, L27/L36/L45, L89–L90 | S |
| O39 | bootstrap writes env only if `CLAUDE_ENV_FILE` is set, yet always prints "Rocq v1 ready" | bootstrap L4, L11, L27 | S |
| O40 | README: MCP "Required for full functionality" and "works standalone with coqc". Non-Claude hosts: "Documented*, not CI-verified" | README L50–L52, L73–L81 | S |
| O41 | `find_usages.sh` pipes `grep -rn` output (lines start with `path:line:`) into `grep -v "^\s*(\*"` | find_usages.sh L18 | S |

## 2. Candidate defects (CD), documented limitations (DL) and open items

| ID | Layer | Statement | Based on | Conflicts with | Route | G-layer | Status | Conditional severity |
|---|---|---|---|---|---|---|---|---|
| D01 | CD | The axiom checker performs no assumption query; its per-declaration step is a no-op | O01–O03, O12 | own comment L62–L64; label "Check for non-standard axioms" | R-S | G4 | Supported (static) | High where R-S is the only audit behind a full-rigor final claim (scripts_only, no-MCP subagent fallback, checkpoint without MCP). Low if relabelled lexical and R-A/R-V also used (not the case at target) |
| D02 | CD | Files without a matched header line are skipped entirely, including their axiom lines | O04 | own purpose (L2); the scan at L72 does not depend on declarations | R-S | G4 | Supported (static) | Medium alone; High with D03a (axioms kept in a separate file) |
| D03a | CD | Per-file text cannot reveal assumptions from imported libraries, `Admitted` constants (O14) or disabled-check bypasses (O13) | O05, O13, O14 | own comment (Print Assumptions intent); the SKILL L14 premise | R-S | G4 | Supported (static+SEM) | High under C3 use (workflow alternative to Print Assumptions); n/a under C1 for files that declare nothing |
| D03b | CD | Lexical grammar misses valid assumption forms (plural, `#[local]`/`Local`/attribute prefixes, parenthesised binders, non-line-initial) and false-alarms on `Module Type` parameters and comment lines | O05, O15 | Rocq assumption syntax (R2) | R-S | G4 | Supported (static+SEM) | Medium |
| D04 | CD | Emits the positive claim "Standard axioms only" with exit 0 without coverage accounting; skips, unreadable files and non-`.v` targets all yield it | O07, O04, O08, O09 | the meaning of the printed claim | R-S | G4 | Supported (static) | High (it is the only verdict string, and the review template reproduces it, O38) |
| D05a | CD | Allowlist identity is the bare short name: a user declaration such as `Axiom classic : False.` placed in a file **that passes the header gate** is not reported | O06 | the policy intent "standard axioms" = specific stdlib constants (O16, O17) | R-S | G4 | Supported (static) | High |
| D05b | OPEN | Agent-route identity: whether an agent comparing `Print Assumptions` output with the short-name lists misidentifies assumptions | O17, O18 | — | R-A | G5 | Open | — |
| D06 | CD | Of the standard-axiom lists, three claim exhaustiveness yet differ, with material conflicts on real-number axioms; some entries name lemmas as axioms | O16, O17 | each other; stdlib facts | R-W, R-A | G3 | Supported (static+SEM), scoped (see §4) | Medium |
| D07a | CD | Unknown options are silently treated as the target, or silently overwritten | O09 | the usual CLI expectation of input validation; documented flags L5 | R-S | G4 | Supported (static) | Low |
| D07b | CD | A non-`.v` regular-file target is scanned and can yield the green verdict | O09, O04 | usage "Rocq .v files" (L2, L5) | R-S | G4 | Supported (static) | Low (feeds D04) |
| D07c | OBS-only | Multiple targets: only the last is used | O09 | — (outside the documented one-target CLI) | R-S | — | **not a defect** | — |
| D08 | CD | grep failures are suppressed and indistinguishable from "no match", so they turn into skips or a green verdict | O08 | the error-visibility principle (SKILL L182) and the exit-2 error contract (O11) | R-S | G4 | Supported (static) | Medium |
| H-08a | OPEN (CH) | On hosts whose grep lacks `-P`, every file could be skipped | O04, O08 | — | R-S, R-H | G4 | Open | High if true |
| H-44 | OPEN (CH) | Discovery errors at L44 (process substitution) are not propagated; a partial file list could be audited silently | O10 | — | R-S | G4 | Open | Medium if true |
| D09 | CD | Documented exit contract ("real errors still exit 1") contradicts the scripts (2 on errors; analyzer 0 on errors under `--report-only`) | O11, O18, O25 | SKILL L181 | R-S, R-W | G3/G4 | Supported (static) | Low |
| D10 | CD | **Missing enforced assurance and ambiguous failure handling for the assumption condition** (rewritten per RV04; §5) | O18–O24 | the stated Quality Gate and full-rigor completion criteria | R-W | G3/G4 (no G5 claim) | Supported (static) for the four specific gaps in §5 | High for final claims at `checked` rigor in R-S-only contexts; Low/n.a. for `sketch`/`axiomatic` rigor and progress checkpoints |
| D11 | CD | admitted_analyzer silently skips unreadable/non-UTF-8 files and matches line-locally (comments count; split `Admitted`/`.` missed). `Admit Obligations` is not matched (sub-item Supported) | O25 | Quality Gate "Zero Admitted" (SKILL L210) | R-S | G4 | Supported (static); sub-item Weak until CAL | Medium |
| D12a | CD (dated) | On 2026-12-01/02 the documented MCP repo link and PyPI install name were not resolvable | O26, O27 | README install instructions | R-H | — | Supported (META, dated) | Medium (for users following the docs at that date). Not a claim of universal or historical unresolvability |
| D12b | OBS + Weak CD | The target does not route to `rocq_assumptions`, a structured classifier in the *inferred* server; raw Print Assumptions output is left to the agent | O28 | — (no contract violated; design observation) | R-A | G3 | Weak; conditional on server identity | Low |
| D12c | OPEN | doctor's `uvx --version rocq-mcp` may print uv's version rather than the package's | O26 | — | R-H | — | Open (H-12a) | Low |
| D13a | CD | Instruction text asserts that an "Engine creates … snapshot", "rolls back" and "enforces" budgets; no engine implementation exists. Prose-only orchestration is **not** itself a defect; the mismatch is with the asserted enforcement | O29 | its own wording | R-W | G3/G4 | Supported (static) | Medium |
| D13b | CD | The "path-scoped snapshot" is unscoped. `git stash push` without a pathspec rolls back all local tracked modifications to HEAD | O30, O31 | "path-scoped" (cycle-engine L111; admitted-filler-deep L73) | R-W | G3 | Supported (static+SEM) | Medium where deep mode runs with unrelated uncommitted edits |
| D14 | **DL** | Guardrails are git-only, Bash-only, regex-based, with fail-open early exits. This is documented (O33). The generic phrase "safety guardrails" (README L4, marketplace description L7) is broader than the documented scope | O32, O33 | — | R-H | G4 | Documented limitation + wording note | Low |
| H-14a | OPEN (CH) | A single command containing both a `stash … push` and a `git push` skips the push check (L103) | O32 | — | R-H | G4 | Open (static hypothesis; not a security claim) | Low |
| D15a | CD | `--filter-false-positives` has no effect | O34 | its help text (L123–L124) | R-S | — | Supported (static) | Low |
| D15b | CD | Error-parser categories do not match the subagent schema; the parser is unreferenced. (Absence of references in the repo does not show that no host or user calls it) | O35 | proof-repair schema | R-S | — | Supported (static) | Low |
| D15c | CD | `smart_search.sh` performs a local grep search but its header promises a coqc stdlib search and a `--dir=` option it does not implement | O36 | its header | R-S | — | Supported (static) | Low |
| D15d | CD | `find_usages.sh` comment filter `grep -v "^\s*(\*"` runs on `path:line:text` output, so it never matches and comment lines are not excluded | O41 | its own evident intent (filter comments) | R-S | — | Supported (static) | Low |
| D16a | CD | Licence statement conflict: README "MIT" vs Apache-2.0 LICENSE | O37 | LICENSE | R-W | — | Supported (static) | Low (attribution question → OQ-06, not a claim) |
| D16b | CD | Lean residue in flag names and in "Files are restored" | O38 | Rocq context | R-W | G3 | Supported (static) | Low |
| D16c | CD | Review output template pre-fills "Standard axioms only" | O38 | the template's role as a report | R-W | G3 | Supported (static); effect on agents is G5, not observed | Low |
| D16d | CD | Undefined instruction terms: `ledger`, "Silent global axiom", `--presentation` | O24 | — | R-W | G3 | Supported (static) | Low (Medium for `axiomatic` rigor, which depends on the ledger) |
| D16e | OBS-only | MCP "Required for full functionality" vs "Required: no" can both hold | O40, O19 | — | — | — | **not a defect** (wording tension) | — |
| D16f | CD | bootstrap prints "ready" while silently not exporting `ROCQ_*` when `CLAUDE_ENV_FILE` is unset | O39 | its message | R-H | — | Supported (static) | Low |

**Register structure.** This counts register rows, not independent causes. The table has **34 rows**:
- **26 candidate defects (CD):** 25 Supported and 1 Weak (D12b);
- **1 documented limitation (DL):** D14;
- **2 observation-only, not defects:** D07c, D16e;
- **5 open items:** D05b, H-08a, H-44, D12c, H-14a. A sixth open sub-item sits inside D11.

The 26 CDs come from the 16 v1 entries after splitting, plus D15d, which was recorded only as a FILE_REGISTER note in v1 (§9). They are **not** claimed to be 26, or 16, independent causal mechanisms (see §3 CH-1).

## 3. Causal structure and consequences (CH / CONS)

- **CH-1 (fix loci in `check_axioms.sh`).** The script contains seven code locations, each of which can on its own suppress a finding or turn an error into "no finding":
  - L62–L69 (D01);
  - L56–L60 (D02);
  - L72 (D03b);
  - L78 (D05a);
  - L56/L72 stderr handling (D08);
  - L25–L30 (D07a);
  - L86–L88 (D04: the verdict is formed without coverage).

  They are **fix loci**, not proven independent causal mechanisms. Whether they share a single origin (for example the translation from the Lean checker, O12) is a hypothesis: see CH-2.
- **CH-2 (origin).** D01, D02, D04 and D16b are consistent with a partial translation of the Lean parent: per-declaration skeleton kept, semantic `#print axioms` call dropped (O12, T2).
  - Alternative 1: a deliberate lightweight fallback (comment L63–L64).
  - Alternative 2: an omission during LLM-assisted translation (commit co-author trailer).
  - Author intent is not determinable without contact, which is excluded by constraint.
- **CONS-1 (false green on the script route).** For a given input, the green verdict (O07) follows whenever every non-standard assumption is outside the conjunction G_decl ∧ G_scan ∧ G_name, or is hidden by D08. One outcome can involve several fix loci, and each locus is counted once in §2.
  - *Example (isolated):* a file with a theorem header and `Axiom classic : False.` is missed **only** by the name filter (D05a).
  - The same declaration in a file *without* a header is missed earlier by the declaration gate (D02). That case does not test D05a (RV05).
- **CONS-2 (system level, D10).** The SKILL L14 premise ("standard axioms only") is checked either by R-A (agent-mediated), by R-V (external, optional), or by R-S (lexical, subject to CONS-1). D10 is therefore a **composite system-level gap** that depends on D01–D05/D08 and on the instructions' failure handling. It is not an additional independent mechanism.
- **CONS-3.** The D12a dated unavailability *may* push users toward the scripts-only profile, which amplifies CONS-2. This is conditional and unobserved (G5).

## 4. Notes on specific entries

### D01–D05 (PLAN.md hypotheses)

- **D01, Supported (static).** Two readings exist: an intentional fallback, or a translation omission (CH-2). Under either, the observable mechanism is the same. Under the "intentional fallback" reading the conflict is with the unqualified labels (O03): nothing marks the script as lexical-only. The parent relabelled its own checker "best-effort" after the translation point (L5).
- **D02, Supported (static).** Affected files are those whose proof-like declarations all use other keywords (Example, Remark, Fixpoint, Instance, Program Definition, …), carry prefixes (`Local`, `#[…]`, …), or have none at all.
- **D03a, Supported (static+SEM).** The reference is C3 in ORACLE_SPEC §8.
  - For a **file** target that declares nothing itself, the script's literal C1 claim about that file is *true*. The discrepancy only arises when the result is used as a substitute for Print Assumptions (workflow use, O20).
  - For a **directory** target covering all project files, project-internal declarations are lexically visible (subject to D02/D03b). External libraries never are.
- **D03b, Supported (static+SEM).** On 9.1, `Hypothesis`/`Variable` outside a section needs a warning override to compile at all (O15). Severity for that vector is low on 9.1, and it is version-specific.
- **D04, Supported (static).** This parallels the parent's #132/#145 (L6). No priority claim is made either way.
- **D05a, Supported (static).**
  - *Correction from v1:* v1 said every whitelisted name the script encounters is "by construction a user re-declaration". That holds only when the scanned path contains only the user's project sources. An arbitrary path can include vendored library sources: for example, a vendored copy of Classical_Prop.v contains `Axiom classic` (R5 L22). There the filter suppresses a genuine library axiom's declaration, which may or may not be intended.
  - The list also contains a module name (`Raxioms`) and stdlib **lemma** names (O16). These can never match a genuine stdlib axiom declaration, so they can only suppress findings.
- **D05b, Open.** Identity errors on the agent route can arise from several factors besides short-vs-qualified printing:
  - (i) which of the conflicting lists is in the agent's context (D06);
  - (ii) multi-line types and the parsing of bypass sections;
  - (iii) `Admitted` constants printed with lemma-like names;
  - (iv) module aliasing and functor instances;
  - (v) the agent stopping at partial output.

  The MCP-side `rocq_verify` whitelist (M6) is outside the target. Resolving D05b needs calibration (ORACLE_SPEC `[CAL]`) plus a behavioural experiment (CASE_MATRIX §5).

### D06 (rescoped per RV05)

Differences between lists are **not** automatically inconsistencies: formalize's list could be intended for its own rigor context. The table below separates the kinds of difference.

| Kind | Instances | Assessment |
|---|---|---|
| **Material conflict** (exhaustive claims, same purpose, different sets, and the difference changes an R-A verdict) | Real-number axioms: included in axiom-eliminator L85 ("Rdefinitions axioms"), references L18 and script header L13; absent from SKILL L217 and formalize L86. Both of those say "All others reported as non-standard". `JMeq_eq` differs similarly (references L19, script) | Conflict. The *actual* reals axioms (O16: `sig_forall_dec`, `sig_not_dec`) are named in **no** list, and "Rdefinitions axioms" do not exist as global axioms in 9.1 (Module Type parameters). What a reals development really depends on is `[CAL]` K13 |
| **Immaterial for R-A** | `NNPP` (SKILL, script) vs absent (formalize); `functional_extensionality`, `JMeq_eq`, `Raxioms` lemma names | These are lemmas/theorems in 9.1 (O16), so they never appear in `Print Assumptions` output. Presence or absence changes no R-A verdict. On R-S they only widen D05a |
| **Accuracy** | Lists call lemmas "axioms"; `functional_extensionality_dep`, the actual axiom, appears only in the script list | Documentation inaccuracy (Low) |
| **Possibly scoped** | formalize's list (L84–L86) sits under the formalize command | May be intentional. No scoping statement found |

Rocq versions before 9.x were not checked.

### D10 (rewritten per RV04)

**Not claimed:**
- that any agent ignores a non-zero exit or global instructions (no G5 evidence);
- that the SKILL L14 sentence is false as a *conditional* G1 statement. Relative to the trusted base and to the listed assumptions it is the standard meaning of kernel checking, though it says nothing about G2 statement fidelity;
- that the autoprove stop condition L84 is a certification claim. It is a stop rule, and autoprove's Work phase includes `rocq_verify` (O22);
- that non-standard axioms or Admitted at `axiomatic`/`sketch` rigor (O24), or remaining Admitted at a progress checkpoint (O21), are defects. These are authorised states, distinct from a final verified proof at `checked` rigor.

**Claimed (Supported, static):** four specific gaps between G3 (prescribed) and G4 (enforced), plus one ambiguity in failure handling.

1. **Non-equivalent alternatives.** Five workflow locations offer R-S and R-A as interchangeable (O20), without stating that R-S is lexical and per-file. In `scripts_only` and in no-MCP subagent fallbacks, R-S is the only assumption audit available, and the profile's limitation list does not mention this (O19).
2. **Unspecified failure handling.** checkpoint lists an axiom check but specifies an action only for build failure (O21). SKILL L181 implies non-zero exits matter in gates, but no gate text states what to do on axiom findings. This is ambiguous, not demonstrated non-blocking behaviour.
3. **Regression asymmetry.** The deep-mode regression set includes "new Admitted" but not "new non-standard assumption" (O23), although SKILL L20 forbids adding axioms.
4. **No deterministic enforcement in the repo for the assumption condition.** The G4 coverage is only R-S (D01–D05). R-V and R-A are external or agent-mediated.

**Conditional severity:** High for a final claim at `checked` rigor made in an R-S-only context; Medium where R-V runs (autoprove with MCP); Low/n.a. for `sketch`/`axiomatic` and for progress checkpoints.

### D12 (split per RV05)

- **D12a** is a dated observation (O27). It is not a claim about other dates or other installation channels.
- The server identity (`LLM4Rocq/rocq-mcp`) remains an **inference** (same organisation, package name and tool prefix), so D12b is conditional on it.
- The absence of `rocq_assumptions` from the target's text does not show that agents never call it: hosts expose MCP tool lists dynamically.

### D13

- **D13a** concerns the wording "Engine … enforces" (O29). Prose-only orchestration is a legitimate design.
- **D13b** is supported by official Git documentation (O31). Untracked files are not stashed by default, which further limits "rollback" semantics.

### D14 (reclassified to DL)

v1 said guardrails exit 0 in "four cases" including the bypass token. **Corrected:** the bypass token affects only collaboration ops under `ask` policy. Under `block` it is ignored, and destructive-op checks are never bypassable (O32). The early-exit cases are: disabled, unparsable/empty command, and not a Rocq project unless forced.

## 5. Negative findings (preserved from v1, corrected)

- No network calls, credential handling or `eval` of untrusted input in any script. guardrails.sh blocks destructive git operations rather than performing them.
- check_axioms.sh does **not** mutate files. The parent's file-mutation issue (L5) is absent, though its documentation residue remains (D16b).
- No generated, vendored or binary content. All 44 files are text.
- No upstream issue, PR, advisory or public report about rocq-skills was found. In the RV1 recheck, issue search for "rocq-skills" returned 75 tokenised hits, **0** of which contain the literal string or `LLM4Rocq/rocq-skills` (evidence/CS001-1-RV1). This is not evidence of novelty.
- The skill does instruct the semantically appropriate query (`Print Assumptions`) in its Quality Gate and references (O18, O28).

## 6. Proposed reproduction design

Superseded by [ORACLE_SPEC.md](ORACLE_SPEC.md) and [CASE_MATRIX.md](CASE_MATRIX.md). v1 §6 (R1–R15) is preserved at the v1 permalink above and mapped in CASE_MATRIX §6. Nothing was run.

## 7. Unresolved questions (researcher-level)

Owner-level questions are in [OWNER_QUESTIONS.md](OWNER_QUESTIONS.md).

1. Author intent behind D01 (CH-2). Not resolvable without contact, which is excluded.
2. `[CAL]` items in ORACLE_SPEC:
   - name printing;
   - ADM vs AX display;
   - opaque traversal;
   - functor parameters;
   - bypass grammar;
   - `Admit Obligations`;
   - what a stdlib reals development depends on;
   - `coqchk` context summary.
3. H-08a, H-44, H-12a, H-14a.
4. Was `rocq-mcp` ever available under the documented names between 2026-04 and 2026-12? No historical claim is made.
5. Coq 8.x behaviour.

## 8. Severity summary (conditional, for the review)

| High (in stated context) | Medium | Low |
|---|---|---|
| D01, D03a, D04, D05a, D10 (R-S-only, `checked` rigor); D02 with D03a | D02 alone, D03b, D06, D08, D11, D12a, D13a, D13b | D07a, D07b, D09, D12b, D15a–d, D16a–d, D16f |

## 9. Mapping v1 → v2

| v1 | v2 |
|---|---|
| D01 Confirmed (static), RC1 | D01 CD Supported (static); fix locus L62–L69; origin → CH-2 |
| D02 | D02 CD |
| D03a "consequence of RC1" | D03a CD (static+SEM); reference C3 made explicit |
| D03b RC3 | D03b CD |
| D04 RC4 | D04 CD |
| D05a RC5 (example lacked header; "by construction" overstatement) | D05a CD; isolated example; overstatement removed |
| D05b Open | D05b OPEN with expanded factors |
| D06 RC6 "inconsistent" | D06 CD, rescoped into material / immaterial / accuracy / possibly scoped |
| D07 RC7 | D07a CD, D07b CD, D07c not a defect |
| D08 RC8 (+H-08a) | D08 CD; H-08a OPEN; new H-44 OPEN |
| D09 RC9 | D09 CD |
| D10 RC10 High "not enforced; non-blocking" | D10 CD rewritten: missing enforced assurance / ambiguous failure handling; no G5 claim; composite (CONS-2) |
| D11 RC11 | D11 CD (sub-item Weak until CAL) |
| D12 RC12 | D12a CD (META, dated); D12b Weak (conditional on identity); D12c OPEN |
| D13 RC13 | D13a CD (wording vs enforcement); D13b CD (static+SEM, Git docs) |
| D14 RC14 | D14 DL (corrected bypass description); H-14a OPEN |
| D15 RC15 (aggregate; "does not search") | D15a/b/c CDs; smart_search corrected (it does search locally) |
| (v1 FILE_REGISTER note only: find_usages comment filter) | D15d CD (newly registered) |
| v1 FILE_REGISTER `defects` column used stale IDs D17–D22 that did not exist in the v1 register | column regenerated with v2 IDs (tools/gen_file_register.py); defect disclosed in REVIEW_RESPONSE_RV1 |
| D16 RC16 (aggregate) | D16a–d, D16f CDs; D16e not a defect |
| "16 root causes" | withdrawn. Fix loci (CH-1) are not claimed to be independent mechanisms |
