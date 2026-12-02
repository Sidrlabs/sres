# CS001.1 Architecture Audit: LLM4Rocq/rocq-skills @ `11cbe88`

Status: revision RV1 after the supervisory review of PR #4 (review 6142467010, REVISE). **Not accepted.** v1 is preserved at https://github.com/sidrlab/sres/blob/1334ef592e25c9cc431439f86e66f79300eb50ce/case-studies/CS001-rocq-skills/ARCHITECTURE_AUDIT.md. Changes are listed in §11. Defect IDs follow DEFECT_REGISTER **v2**. Every statement is static, from pinned sources; nothing was executed. Paths are relative to `plugins/rocq/` unless they start with `/`. Line locators refer to the target SHA. Source IDs (T*, L*, M*, R*) refer to [SOURCE_REGISTER.md](SOURCE_REGISTER.md). Defect IDs refer to [DEFECT_REGISTER.md](DEFECT_REGISTER.md).

## 1. What the artefact is

rocq-skills is an **instruction package** for LLM coding agents: a Claude Code plugin plus a host-agnostic SKILL.md. It is not a verifier. Of the 44 files (4,985 lines):

- **30** are Markdown instructions for an LLM: SKILL.md, 11 commands, 4 subagent definitions, 14 references.
- **6** are helper scripts: 3 Python (`admitted_analyzer.py`, `find_golfable.py`, `parse_rocq_errors.py`) and 3 Bash (`check_axioms.sh`, `find_usages.sh`, `smart_search.sh`). *(Corrected in RV1; v1 said 2 Python and 4 Bash.)*
- **2** are hooks plus a hooks.json registration.
- **2** are manifests (plugin.json, marketplace.json).
- **2** are READMEs, and there is 1 LICENSE.

There are no tests, no CI, no lockfile or dependency manifest, no MCP configuration, and no generated, vendored or binary files (FILE_REGISTER.tsv).

History (T2): one translation commit `d41e773` ("translated from lean4-skills"), plus 4 small commits within about 17 hours. All verification-relevant code dates from the translation commit. The parent at the translation point is lean4-skills `562b67d` (L1).

## 2. Components and routes

```
User ──► Host agent (Claude Code / Codex / Gemini / Cursor…)
            │ reads (prompt context, untrusted-to-enforce)
            ├── SKILL.md, commands/*.md, agents/*.md, references/*.md   [agent-mediated policy]
            │
            ├── Bash tool ──► lib/scripts/*.sh|*.py                      [deterministic, lexical]
            │                 coqc / make (user toolchain)               [deterministic, kernel]
            │      ▲
            │      └── PreToolUse(Bash) hook: hooks/guardrails.sh         [deterministic, git-only regex]
            │
            ├── SessionStart hook: hooks/bootstrap.sh → CLAUDE_ENV_FILE    [env setup only]
            │
            └── MCP tools mcp__rocq-mcp__*  ──► external server (not in repo; inferred LLM4Rocq/rocq-mcp, M3)
                     rocq_compile / rocq_query / rocq_verify / rocq_start / rocq_check / rocq_step_multi …
```

### 2.1 Instruction layer (agent-mediated)

- **SKILL.md** (L1–L4 activation; L10–L20 principles; L115–L150 capability/profile matrix; L166–L184 primitives and invocation contract; L206–L217 Quality Gate and standard-axiom list).
- **Commands:** prove, autoprove, formalize, autoformalize, draft, learn, review, checkpoint, golf, refactor, doctor. They share the "cycle engine" described in references/cycle-engine.md.
- **Subagents:** proof-repair (sonnet), admitted-filler-deep, axiom-eliminator, proof-golfer (opus). Each has a restricted tool list in its front matter. That is the only machine-readable capability boundary in the instruction layer. Its enforcement is a **host claim** (the host is expected to honour `tools:`). Host behaviour was not observed (G5).
- **"Engine"** (budgets, header fence, snapshot/rollback, regression detection, stop rules) exists **only as prose** in cycle-engine.md, prove.md, autoprove.md and admitted-filler-deep.md. No code implements it. Prose-only orchestration is a legitimate design. The candidate defect is the mismatch with wording that asserts the engine "enforces" (D13a).

### 2.2 Script layer (lexical; deterministic only relative to its environment)

| Script | Role | Mechanism | Calls a prover? |
|---|---|---|---|
| `check_axioms.sh` | "Check for non-standard axioms" (SKILL L171) | grep over `.v` text | **No** |
| `admitted_analyzer.py` | Find `Admitted`/`admit` | per-line regex | No |
| `find_golfable.py` | golf candidates | line-pair regex | No |
| `find_usages.sh` | usage list | `grep -rn` | No |
| `smart_search.sh` | "multi-source search" | performs a local grep search, then prints suggestions for stdlib search | No (header L8 claims coqc + Search; D15c) |
| `parse_rocq_errors.py` | coqc error → JSON | regex classification | No; no file in the repo references it. This does not show that no host or user calls it |

No script invokes `coqc`, `rocq`, `make` or any MCP tool.

"Deterministic" here means: given the same input files **and the same environment**. The output depends on the environment: grep dialect and PCRE support (H-08a), file permissions and readability (D08, H-44), locale and encoding (D11), bash version. The only deterministic kernel-level checks are the user's own `coqc` / `make` builds, which the instructions tell the agent to run.

### 2.3 Hook layer

- `hooks.json` registers `bootstrap.sh` on SessionStart (`startup`) and `guardrails.sh` on PreToolUse with matcher `Bash` only.
- `bootstrap.sh` writes `ROCQ_*` exports to `$CLAUDE_ENV_FILE` if that variable is set. Otherwise it is a silent no-op (L4, L11) that still prints "ready" (L27).
- `guardrails.sh` parses the Bash command and gates `git push`, `git commit --amend`, `gh pr create` and destructive git operations with regexes. It exits 0 (allows) in these cases:
  - it is disabled (L5);
  - the command cannot be parsed (L45);
  - the cwd is not detected as a Rocq project (L64–L67).
  The one-shot bypass token (L78–L80) applies **only** to collaboration ops under the default `ask` policy (L91). It is ignored under `block` (L86–L88), and destructive-op checks are "never bypassable" (L119–L149). *(v1 grouped the token with the early exits; corrected.)* The guard does not inspect file edits (Edit/Write tools), proof content, axioms or `Admitted`. It is a workflow nudge, not a soundness or security boundary. Its scope is documented (plugin README L77–L93), so this is a documented limitation (D14). Static hypothesis H-14a concerns the `stash … push` exemption at L103.

### 2.4 External MCP dependency

All MCP tool names are `mcp__rocq-mcp__*`. The repo contains no server, pin, version or config.

- README L52 links `github.com/rocq-mcp/rocq-mcp`, which returned 404 at access (M1; re-captured 2026-12-02 with raw evidence, E1).
- README L67/L70 install with `uvx rocq-mcp`. PyPI returned 404 for that name and its variants at access (M2, E1). This is dated, not a claim of universal or historical unresolvability (D12a).
- The only matching public server found is **LLM4Rocq/rocq-mcp** (M3). Its identity as the intended dependency is an **inference**. It installs from source. Its interactive tools need `pet` (coq-lsp) or pytanque (M4).
- At the contemporaneous commit `fc95e58` it exposes `rocq_assumptions`, a structured `Print Assumptions` classifier (M5), and `rocq_verify`, which uses a module sandbox and a qualified-name whitelist (M6).
- No file of rocq-skills mentions `rocq_assumptions` or `rocq_compile_file` (grep over the tree). Its API reference (references/rocq-mcp-tools-api.md L9–L16) documents 8 tools: rocq_start, rocq_check, rocq_step_multi, rocq_compile, rocq_query (with a `Print Assumptions` example at L112), rocq_toc, rocq_notations, rocq_verify. *(v1 wrongly said "only `rocq_query`".)* Hosts expose MCP tool lists dynamically, so the absence of a mention does not show that agents never call these tools (D12b).

## 3. Trust boundaries

| # | Boundary | Who decides | Enforcement in repo |
|---|---|---|---|
| B1 | Rocq kernel (coqc / MCP compile) | Rocq | External, strong. Only as good as *what is compiled* and *whether the result is read* |
| B2 | Assumption audit (axioms, Admitted, typing-flag bypass) | **Agent**, with MCP `rocq_query("Print Assumptions …")`; or **script** `check_axioms.sh` | Agent-mediated, or lexical script. No deterministic semantic audit in repo |
| B3 | Statement integrity (header fence, "no statement changes") | Agent | Instruction-only. `rocq_verify` `problem_statement` (MCP) is the only external anchor |
| B4 | Scope/budget/rollback ("engine") | Agent | Instruction-only |
| B5 | Git collaboration safety | `guardrails.sh` | Deterministic regex, Bash-only, fail-open |
| B6 | Tool capability per subagent | Host (front-matter `tools:`) | Host-enforcement **claimed** by the plugin format; not observed |
| B7 | Dependency provenance (MCP server) | User | None. Broken link, no pin |

The central architectural observation: **the soundness claim (SKILL.md L14) rests on B2, and B2 has no deterministic semantic implementation inside the repository.**

## 4. Guarantee → enforcement trace

| Advertised guarantee (locator) | Enforcement | Type | Fallback / error path | Finding |
|---|---|---|---|---|
| "if it compiles with no `Admitted` and standard axioms only, the proof is sound" (SKILL L14; inherited verbatim from lean4 SKILL L14, L3) | Conjunction of B1 + admitted check + B2 | Mixed | See next rows | D10 |
| Quality Gate: "Only standard axioms (check via `rocq_query("Print Assumptions theorem_name.")`)" (SKILL L211) | Agent issues a query per theorem and interprets raw text against a short-name list (SKILL L217) | Agent-mediated | MCP optional (SKILL L122). In `scripts_only` there is no Print Assumptions route at all (L138–L146) | D10, D05b |
| "`rocq_verify` confirms proof correctness" (SKILL L212) | External MCP | External deterministic | Unavailable without MCP. No local substitute | D10, D12a |
| "Zero `Admitted`/`admit` in agreed scope" (SKILL L210) | admitted_analyzer.py (lexical) or agent reading | Deterministic-lexical or agent | Unreadable or non-UTF-8 files are skipped silently (L34–L36) | D11 |
| checkpoint "Check Axioms — Verify no unwanted custom axioms: `bash check_axioms.sh .`, Or via MCP …" (checkpoint L35–L39) | check_axioms.sh, or agent | Lexical, or agent | Only "build fails" is stated to block (L74). The action on axiom findings is unspecified: this is ambiguous, not demonstrated non-blocking behaviour | D01–D05, D10 |
| `/rocq:review` "Axiom Check — `check_axioms.sh <target> --report-only` or Print Assumptions" (review L71); output template pre-filled "Standard axioms only" (L89–L90) | Same | Lexical, or agent | `--report-only` forces exit 0 | D04, D10, D16c |
| formalize: "Always run `check_axioms.sh <target> --report-only` or `rocq_query("Print Assumptions ...")` before presenting final results" (L88); rigor table FAILs on "Silent global axiom" at every level (L59–L63) | Same | Lexical, or agent | "Silent global axiom" is undefined and cannot be detected lexically | D10, D16d |
| axiom-eliminator: "Use `check_axioms.sh FILE.v` for file-wide audit"; MCP canary falls back to check_axioms.sh + coqc (L16–L23) | Script | Lexical | This is the designated no-MCP route | D01–D05 |
| admitted-filler-deep: "Verify no axioms: `$ROCQ_SCRIPTS/check_axioms.sh`" (L94); "Engine creates path-scoped snapshot … rolls back on regression", "Engine enforces …" (L73–L75) | Script; "engine" is prose | Lexical; agent | Snapshot = `git stash push -m …` with no pathspec (cycle-engine L111) | D01, D13a, D13b |
| autoprove "Completion — all Admitted in scope are filled" (L84); commits by default (L42, L74) | Agent; rocq_verify in Phase 2 (L71) | Agent + external | L84 is a stop condition, not a certification claim. Without MCP, neither the stop rules nor the per-cycle steps contain an axiom criterion other than the checkpoint's check, whose failure handling is unspecified. The cycle-engine regression set (L115) omits "new axiom" | D10 |
| "Never … add axioms without explicit permission" (SKILL L20); subagents "May NOT introduce axioms" (admitted-filler-deep L69) | Instruction | Agent-mediated | Detection relies on B2 | D10 |
| "Real errors still exit 1" (SKILL L181) | Scripts | Deterministic | check_axioms.sh exits 2 on errors (L18, L34, L49); admitted_analyzer exits 1 for "no files", or 0 with `--report-only` (L153) | D09 |
| "Keep stderr visible … so real errors are not hidden" (SKILL L182) | — | — | check_axioms.sh itself discards grep stderr (L56, L72) | D08 |
| "safety guardrails" (README L4, marketplace description L7) | guardrails.sh | Deterministic regex | Early exits; git-only; scope documented in plugin README L77–L93 | D14 (DL) |
| Host-agnostic workflows (README L5) | SKILL.md + scripts | — | Non-Claude hosts: "Documented*, not CI-verified" (README L73–L81, an explicitly documented limitation). No hooks; bootstrap absent, so `$ROCQ_SCRIPTS` is unset → "stay MCP-only" (SKILL L184) | documented limitation; D16f (bootstrap message) |

## 5. The axiom-audit route in detail (`check_axioms.sh`, 97 lines, blob `4c698209e712b45d46e4e8e2fbc3d687151bb7e4`)

The control flow, read line by line:

1. **L25–L30.** Arguments: `--report-only` sets a flag. *Any other argument* becomes `TARGET` (the last one wins). Unknown flags are treated as paths (D07).
2. **L38.** `STANDARD_AXIOMS` is a BRE alternation of 18 short names, including a module name (`Raxioms`) and names that are lemmas in Stdlib 9.1 (R5) (D05, D06).
3. **L41–L45.** A file target is accepted regardless of suffix. A directory target goes through `find -name '*.v'`. If no files are found: exit 2 (L47–L50).
4. **L56.** `DECLS` = `grep -oP '^\s*(Theorem|Lemma|Proposition|Corollary|Fact|Definition)\s+\K\w+' … 2>/dev/null || true`. Errors are swallowed (D08).
5. **L58–L60.** If `DECLS` is empty, `continue`: **the whole file is skipped**, including its axiom lines (D02).
6. **L62–L69.** Comment: "For each declaration, check Print Assumptions … If rocq_query is not available, fall back to searching for explicit Axiom/Parameter declarations." The loop body is `:` (no-op). **No assumption query of any kind** (D01).
7. **L72.** `AXIOMS` = `grep -nP '^\s*(Axiom|Parameter|Conjecture)\s+\w+' … 2>/dev/null || true`. This is a per-file lexical scan (D03b grammar gaps; D03a transitive blindness).
8. **L77–L78.** The name is taken from the regex match. A finding is reported only if `! grep -qw "$STANDARD_AXIOMS"` on that name. Identity is the **short name only**, whatever the type, module or origin (D05).
9. **L86–L88.** `FOUND_CUSTOM == 0` → prints **"Standard axioms only"** and exits 0. Nothing tracks how many files were skipped or unreadable, or how many declarations were covered (D04).
10. **L90–L96.** On findings: it suggests `rocq_query("Print Assumptions …")` and exits 1, or 0 with `--report-only`.

**Comparison with the parent (L2).** lean4-skills `check_axioms_inline.sh` @ `562b67d` appends `#print axioms <decl>` for each declaration and runs `lake env lean` (L47–L56), so it obtains the kernel's transitive axiom set. The Rocq translation keeps the per-declaration loop skeleton and the "standard axioms" concept, but drops the prover call. The comment at L62–L64 describes the intent that was not implemented.

Without a primary statement from the author it is not determined whether this was deliberate (e.g. to avoid mutating files or to stay fast) or an omission. Both readings are recorded in D01.

## 6. Deterministic vs agent-mediated checks

| Check | Deterministic? | Semantic (kernel-level)? | Present in repo? |
|---|---|---|---|
| Compilation | yes (coqc / make, or MCP compile) | yes | Command text only. Toolchain is external |
| No Admitted | yes (admitted_analyzer.py) | no (lexical) | yes |
| Axiom audit, script route | yes | **no** (lexical, per file, declaration-gated) | yes |
| Axiom audit, MCP route | no (the agent reads raw `Print Assumptions` text) | yes (Rocq computes it) | Instruction only; MCP external |
| Structured assumption classifier (`rocq_assumptions`) | yes | yes | **Not used** (exists in M5) |
| Sandboxed verification (`rocq_verify`) | yes | yes | External; optional |
| Statement integrity / header fence | no | — | Instruction only |
| Budgets, rollback, regression | no | — | Instruction only |
| Git guardrails | yes | n/a | yes (hook) |

## 7. Policy consistency

Six "standard axiom" lists coexist: SKILL L217, formalize L84–L86, axiom-eliminator L78–L87, references/axiom-elimination L11–L23, check_axioms.sh L7–L13 (header), and check_axioms.sh L38 (code). Differences are not automatically inconsistencies: a list may be scoped to its command. DEFECT_REGISTER v2 D06 separates the kinds of difference:
- **Material conflicts.** Three lists claim exhaustiveness yet disagree on real-number axioms. None names the actual Stdlib 9.1 reals axioms (`sig_forall_dec`, `sig_not_dec`).
- **Immaterial differences** for `Print Assumptions`-based checks, e.g. `NNPP`, which is a lemma in Stdlib 9.1 and so never appears as an assumption.
- **Accuracy issues:** lemmas listed as axioms.

The external MCP whitelist (M6) differs again but is outside the target.

The mismatch matters most on the agent-mediated route. There the agent compares `Print Assumptions` output against whichever list happens to be in its context.

## 8. Translation residue

There are Lean-specific leftovers:
- `--deep-sorry-budget` (autoformalize L32, autoprove L31, prove L31, cycle-engine L107/L122);
- `--scope=sorry` (review L27/L36/L45);
- "Files are restored after analysis" (review L11), inherited from the parent's file-mutating checker;
- the soundness sentence (L3).

Together these show that the instructions were adapted textually from lean4-skills. Some Lean-side mechanisms (semantic axiom print, file restore) did not carry over (D16b; origin hypothesis CH-2).

## 9. Upstream state and history

- Target repo (T3, T4): no commits after `11cbe88` as of 2026-12-01; no issues, PRs, releases, tags or advisories; no CONTRIBUTING or SECURITY policy. There is one fork at the same SHA.
- The LICENSE is Apache-2.0, but README L91 says "MIT licensed". The README does not carry an attribution notice for the MIT parent. Whether that is required is a legal question outside SRES competence; it is recorded as an open question, not a claim.
- The parent (L5, L6) later fixed two analogous problems in its own checker:
  - documentation overclaim, relabelled "best-effort" (PR #99, about 4 h after the translation);
  - green verdict on zero coverage (PR #145, 2026-07-04).
  Neither fix was ported. These are analogs, not reports about rocq-skills.
- No public report about rocq-skills' checker was found (X1). This does not establish novelty, and no priority is claimed.

## 10. Answers to the stage questions (summary)

1. **Architecture.** A prose-driven agent workflow with lexical helper scripts, git-only hooks, and an optional external MCP server that is not pinned and has a broken link.
2. **Guarantees vs enforcement.** The soundness guarantee depends on an assumption audit. In the repo that audit is either agent-mediated (MCP route) or lexical and incomplete (script route). Workflows present the two as interchangeable.
3. **Deterministic vs agent-mediated.** Only compilation (external) and lexical scans are deterministic. Every semantic assumption check is agent-mediated or external.
4. **D01–D05.** D01, D02, D03a, D03b, D04 and the D05a mechanism are **supported by static evidence** (source, plus official semantics where cited). The supervisory review independently supported D01, D02, D03a, D04 and D05a, and D03b in the cases it inspected. Nothing is runtime-confirmed. D05b (agent route) remains open.
5. **Additional findings.** DEFECT_REGISTER v2 layers them as observations, candidate defects, documented limitations, causal hypotheses, consequences and open items, with conditional severity and route. D10 is a composite system-level gap (missing enforced assurance and ambiguous failure handling). It is not a claim about actual agent behaviour.
6. **History and literature.** Single translation commit. No upstream reports. Analogous parent fixes exist (L5, L6), plus one independent analog in another project (X2).

## 11. Revision RV1 changes (append-only log)

| Item | Change | Review point |
|---|---|---|
| §1 | Helper scripts corrected to 3 Python + 3 Bash | nonblocking |
| §2.1, §3 B6 | Subagent tool restriction described as a host claim, not an observation; "engine" wording mismatch (D13a) separated from prose-only design | nonblocking, RV05 |
| §2.2 | Script determinism stated as conditional on environment; smart_search does a local search; absence of references ≠ non-use | nonblocking |
| §2.3 | Bypass-token behaviour corrected; D14 reclassified as a documented limitation; H-14a added | nonblocking, RV05 |
| §2.4 | API-reference tool list corrected (8 tools); MCP identity marked as inference; 404 observations dated, with raw evidence E1 | nonblocking, RV05 |
| §4 | README locator corrected (L4, not L17) | — |
| §7 | Policy lists rescoped (material / immaterial / accuracy / possibly scoped) | RV05 |
| §10 | Status wording "confirmed" → "supported by static evidence"; D10 described as a composite assurance gap with no G5 claim | RV04, RV05 |
| §12 | Guarantee layers G1–G5 added | RV04 |

## 12. Guarantee layers (added in RV1, responds to RV04)

The guarantee → enforcement trace in §4 is read against five layers:

| Layer | Meaning | In rocq-skills @ `11cbe88` |
|---|---|---|
| G1 Conditional kernel soundness | A kernel-checked term inhabits the statement relative to its assumptions and the trusted base | Provided by Rocq when compilation happens (B1). SKILL L14 states it conditionally ("standard axioms only") |
| G2 Statement fidelity | The formal statement is the intended one | Instruction-only (header fence, SKILL L20). `rocq_verify` `problem_statement` is an external anchor. Out of oracle scope |
| G3 Instruction obligations | What the agent is told to do | Quality Gate SKILL L206–L215; L20; L181; workflow steps. Authorised weaker states exist: `axiomatic` and `sketch` rigor (formalize L59–L63) and progress checkpoints with remaining Admitted |
| G4 Implementation coverage | What repo code deterministically checks | Lexical scans only (R-S). No deterministic semantic assumption check in the repo |
| G5 Actual behaviour | What hosts and agents actually do | **Not observed.** No claim |

D10 (v2) concerns the G3/G4 gap and the ambiguous failure handling. It makes no G5 claim.
