# CS001.1 Defect Register: LLM4Rocq/rocq-skills @ `11cbe8807e6e572530bd56905e65b6861ec47dd3`

Status: researcher-complete, awaiting scientific review. **Not accepted.** Nothing here was executed.

**Statuses:**
- `Confirmed (static)`: the pinned source alone shows the behaviour, given documented bash/grep/Rocq semantics.
- `Supported`: indirect evidence.
- `Open`: evidence is insufficient.
- No item is `Reproduced`; reproduction is CS001.2.

**Classes** (AGENTS.md): code defect · documented limitation · instruction ambiguity · host-integration defect · stochastic failure.

**Severity** (SRES-internal, relative to the artefact's own soundness claim, SKILL.md L14; *not* a security rating):
- **High**: can make a workflow report or accept "standard axioms only" / complete for a development that depends on a non-standard assumption.
- **Medium**: weakens coverage or misleads about the guarantee, but another documented check would plausibly catch it.
- **Low**: correctness or clarity defect with no direct effect on the soundness verdict.

No exploitability, security impact or priority/novelty is claimed. IDs D01–D05 are the PLAN.md hypotheses. D06+ are new in CS001.1 (case-local namespace, unrelated to `decisions/REGISTER.md` IDs).

Paths are relative to `plugins/rocq/`. Line locators refer to the target SHA.

## 1. Summary

| ID | Title | Status | Class | Root/Consequence | Severity |
|---|---|---|---|---|---|
| D01 | check_axioms.sh performs no assumption query; per-declaration loop is a no-op | Confirmed (static) | code defect (+ doc mismatch) | **RC1** | High |
| D02 | Files with no matched declaration header are skipped entirely, including their axioms | Confirmed (static) | code defect | **RC2** | High (in combination) / Medium alone |
| D03a | Transitive/imported assumptions, `Admitted` lemmas and typing-flag bypasses are invisible to the per-file text scan | Confirmed (static) | code defect | consequence of RC1 | High |
| D03b | Lexical grammar of the axiom scan is incomplete (plural forms, attributes/`Local`, non-line-initial, Module Type false positives, comments) | Confirmed (static) | code defect | **RC3** | Medium |
| D04 | "Standard axioms only" / exit 0 is emitted without any coverage accounting | Confirmed (static) | code defect | **RC4** | High |
| D05a | Allowlist matches on bare short name only (`Axiom classic : False.` passes) | Confirmed (static) | code defect | **RC5** | High |
| D05b | Agent-side identity of `Print Assumptions` names vs short-name lists | Open | instruction ambiguity | (RC5 / RC6) | — |
| D06 | Six mutually inconsistent "standard axiom" lists; several names are lemmas in Stdlib 9.1, and real Reals axioms are missing | Confirmed (static) | instruction ambiguity / doc | **RC6** | Medium |
| D07 | Argument handling: unknown flags become the target; only last target checked; no `.v` check on file targets | Confirmed (static) | code defect | **RC7** | Low |
| D08 | check_axioms.sh suppresses grep errors (`2>/dev/null \|\| true`), turning failures into "no finding" | Confirmed (static); portability sub-case H-08a Open | code defect | **RC8** (feeds D04) | Medium |
| D09 | Exit-code contract in SKILL.md L181 contradicts scripts | Confirmed (static) | doc/code mismatch | **RC9** | Low |
| D10 | Soundness/Quality-Gate guarantee is not enforced; non-equivalent checks presented as alternatives; axiom findings do not block checkpoint/completion | Confirmed (static) | instruction ambiguity + documented-guarantee overclaim | **RC10** | High |
| D11 | admitted_analyzer.py lexical gaps (silent skip of unreadable/non-UTF-8 files; Program `Admit Obligations` not matched; comment matches) | Confirmed (static) for skip and comments; `Admit Obligations` Supported | code defect | **RC11** | Medium |
| D12 | MCP dependency is unresolvable as documented (404 repo link, no PyPI package); dedicated `rocq_assumptions` classifier unused | Confirmed (metadata, 2026-12-01) | host-integration / documentation | **RC12** | Medium |
| D13 | "Engine"-enforced safety (budgets, header fence, rollback) is prose-only; "path-scoped" snapshot uses unscoped `git stash push` | Confirmed (static) | instruction ambiguity / overclaim | **RC13** | Medium |
| D14 | Guardrails hook is git-only, regex-based and fail-open, yet advertised as "safety guardrails" | Confirmed (static) | documented limitation + wording overclaim | **RC14** | Low |
| D15 | Auxiliary script defects (unused flag, unreferenced parser with mismatched categories, search script that does not search) | Confirmed (static) | code defect | **RC15** | Low |
| D16 | Documentation residue and inconsistency (README "MIT" vs Apache-2.0 LICENSE; Lean leftovers; pre-filled "Standard axioms only" template; undefined `ledger`, "silent global axiom", `--presentation`; "Required" vs optional MCP; silent bootstrap) | Confirmed (static) | documentation | **RC16** | Low |

Counts: 16 register entries. D03 and D05 are each split in two, giving 18 rows. There are 16 root causes, one consequence row (D03a → RC1) and one open item (D05b). Root causes per class: code defect 9 (RC1–RC5, RC7, RC8, RC11, RC15); instruction/doc 5 (RC6, RC9, RC10, RC13, RC16); host-integration 1 (RC12); documented limitation + wording 1 (RC14). **No stochastic failure** is claimed: agent-route failures are possible, but they were not observed.

## 2. Root-cause / consequence map (anti double-counting)

```
RC10 (guarantee relies on an audit the repo does not implement; alternatives treated as equal)
  ├── script route chosen (scripts_only profile, no-MCP subagents, checkpoint/review/formalize "or")
  │     └── RC1 (no semantic query in check_axioms.sh) ──► D03a (transitive / Admitted / typing flags missed)
  │           ├── RC2 (declaration gate)   ─┐
  │           ├── RC3 (lexical grammar)    ─┤
  │           ├── RC5 (short-name identity)─┼──► false "Standard axioms only"
  │           ├── RC8 (stderr suppression) ─┤        │
  │           └── RC7 (arg handling)       ─┘        ▼
  │                                           RC4 (no coverage accounting → positive verdict)
  └── agent route chosen ──► RC6 (inconsistent lists) / D05b (open) ──► stochastic misjudgement (not observed)
RC12 (MCP unresolvable as documented) ──► pushes users toward the script route (amplifies RC10)
```

A single false-green outcome can involve several root causes at once. Each RC is counted once, as the independent fix locus. **Example:** `Axiom bad : False.` in an axiom-only file is missed because of RC2 *and* would be missed even without RC2 if it were named `classic` (RC5). That does not make it two defects in the outcome tally.

## 3. PLAN.md hypotheses D01–D05

### D01: No actual Print Assumptions call in the loop. **Confirmed (static).**

- **Observation.** lib/scripts/check_axioms.sh L62–L69:
  - the comment reads "For each declaration, check Print Assumptions … If rocq_query is not available, fall back to searching for explicit Axiom/Parameter declarations";
  - the loop body is `:` (L68).
  - No script in lib/scripts/ invokes `coqc`, `rocq`, `make` or any MCP tool (all six files read in full).
  - The script header L2 says "Check for non-standard axioms". SKILL.md L171 lists it as "Check for non-standard axioms". axiom-eliminator L18 calls it a "file-wide audit".
- **Parent comparison.** lean4-skills `check_axioms_inline.sh` @ `562b67d` L47–L56 runs `#print axioms` through `lake env lean` (L2). The semantic step was not carried over in translation commit `d41e773` (T2). That commit is the only one that touched the file.
- **Root cause (RC1).** The verification primitive is implemented as a lexical approximation, and the skeleton of a semantic design is left in place.
- **Alternative interpretations.**
  - (a) Intentional: a lightweight fallback by design. The comment frames text search as the fallback "if rocq_query is not available", and L91 points to Print Assumptions "for detailed audit".
  - (b) Omission during LLM-assisted translation (the commit has a Claude co-author trailer).
  - Neither reading changes the observable behaviour. Under (a) the defect becomes a **documentation/guarantee** defect: nothing labels the script as lexical-only or best-effort, unlike the parent after PR #99 (L5).
- **Scope.** Every route that uses the script: checkpoint L37, review L71, formalize L88, axiom-eliminator L18/L23, admitted-filler-deep L94, references/axiom-elimination L34, subagent-workflows canary fallback, and the `scripts_only` profile.
- **Severity.** High.

### D02: Axiom-only file skipped. **Confirmed (static).**

- **Observation.**
  - L56 extracts declarations only for lines starting (after whitespace) with `Theorem|Lemma|Proposition|Corollary|Fact|Definition`.
  - L58–L60: `if [[ -z "$DECLS" ]]; then continue; fi`, which skips the file *before* the axiom scan at L72.
  - The axiom scan itself does not depend on `DECLS`, so the gate adds no information. Because the loop at L65–L69 is a no-op, the gate is vestigial.
- **Files skipped as a result:**
  - files containing only `Axiom`/`Parameter`/`Conjecture` (and `Require`/`Notation` etc.);
  - files whose proof-like declarations all use other keywords: `Example`, `Remark`, `Fixpoint`, `CoFixpoint`, `Inductive`, `Instance`, `Program Definition`, `Let`, `Record`, `Class`;
  - files where every such header carries a prefix: `Local`, `Global`, `#[…]`, `Polymorphic`, `Program`;
  - files where the keyword is not at line start.
- **Root cause (RC2).** Leftover gating from the per-declaration design.
- **Interaction.** Combined with D03a, a separate `Axioms.v` that is imported elsewhere is invisible both directly (skipped) and transitively (imports are not followed).
- **Alternative interpretation.** The gate avoids work on files "without theorems". Its cost is that the axiom scan, which is independent of theorems, is lost.
- **Severity.** Medium on its own; High in combination with D03a/D04 (a common layout puts axioms in a dedicated file).

### D03: Transitive assumptions missed by textual scan. **Confirmed (static).** Split into a consequence (D03a) and an independent root cause (D03b).

**D03a, consequence of RC1.** The scan at L72 reads only the text of the files given. It therefore cannot see:

- assumptions declared in **other** files or libraries that the target `Require`s. With a file target, sibling files are not scanned. With a directory target, sibling `.v` files are scanned only lexically, and only if they pass D02. External packages are never scanned.
- **`Admitted` lemmas.** Per refman R3 (proof-mode.rst L235–L238), `Admitted` "declare[s] the initial goal as an axiom". check_axioms.sh has no `Admitted` pattern, so a file whose theorem depends on an Admitted lemma yields "Standard axioms only". (admitted_analyzer.py is a separate tool and is not consulted by check_axioms.sh.)
- **Disabled typing checks.** `Unset Guard Checking`, `Unset Positivity Checking`, `Unset Universe Checking`, `#[bypass_check(...)]`. Per R1 (vernacular-commands.rst L1107–L1139) these are reported by `Print Assumptions`. The script has no pattern for them.

`Print Assumptions` covers all of these: per R1 L434–L440 it "displays all the assumptions (axioms, parameters and variables) a theorem or definition depends on".

**D03b, independent root cause RC3 (lexical grammar).** Even as a lexical scan, the regex `^\s*(Axiom|Parameter|Conjecture)\s+\w+` misses forms that are valid per R2 (assumptions.rst L162–L175, L182–L185):

- plural forms `Axioms`, `Parameters`, `Conjectures` (`\s+` must follow the singular keyword immediately);
- parenthesised multi-binders where the first token is `(`, as in `Axiom (a : False).` (since `\w+` fails on `(`);
- attribute or locality prefixes: `#[local] Axiom`, `Local Axiom`, `Polymorphic Axiom`, `#[universes(polymorphic)] Parameter`;
- declarations not at line start (e.g. after another command on the same line);
- `Hypothesis`/`Variable` outside sections. Per R2 L212–L217, these behave as `#[local] Axiom/Parameter`, but on 9.1 the warning is **an error by default**, so this vector needs an explicit warning override. references/axiom-elimination L23 calls Hypothesis "custom", and the script does not detect it.

False positives also exist: `Parameter` inside `Module Type` signatures (an interface, not an assumption, as Stdlib's own Rdefinitions.v L38–L63 shows), and keyword lines inside multi-line comments.

**Alternative interpretation.** A documented "best-effort lexical" checker could legitimately accept these limits. The parent did exactly that after L5. Here they are undocumented, and the output wording claims the positive property (D04).

**Severity.** D03a High; D03b Medium.

### D04: Success reported on incomplete audit. **Confirmed (static).**

- **Observation.** L86–L88: `if [[ $FOUND_CUSTOM -eq 0 ]]; then echo "Standard axioms only"; exit 0`. `FOUND_CUSTOM` is set only at L80. The script never counts files scanned, files skipped (D02), files unreadable (D08), declarations covered or theorems verified.
- **Inputs that produce the green verdict:**
  - a directory where every file is skipped;
  - a non-`.v` file (D07);
  - a file grep cannot read (D08);
  - a file whose only problem is outside the lexical grammar (D03).
- **Downstream.** The review template is pre-filled with "Standard axioms only" (review L89–L90), and checkpoint reports `**Axioms:** [status]` (L62).
- **Root cause (RC4).** The verdict conflates "no finding" with "verified clean". This is independent of RC1: a semantic checker could have the same flaw, as the parent's #132 shows (L6).
- **Analog.** lean4-skills #132 / PR #145 "green verdict after checking zero declarations" (closed 2026-07-04) is the same failure class in the parent, fixed after the translation point. No priority claim is made in either direction.
- **Severity.** High.

### D05: Allowlist identity ambiguity.

**D05a, script route. Confirmed (static).**

- L77 extracts the bare identifier after the keyword. L78 passes it if `grep -qw "$STANDARD_AXIOMS"` matches.
- Identity is therefore the **short name only**. Type, module path and origin are ignored, so `Axiom classic : False.` or `Parameter archimed : False.` in a user file passes silently.
- The list also contains:
  - a module name (`Raxioms`);
  - names that Stdlib 9.1 declares as lemmas or theorems, never as axioms (R5): `NNPP` (Classical_Prop.v L24), `functional_extensionality` (FunctionalExtensionality.v L30), `JMeq_eq` (JMeq.v L61), `Rplus_comm`, `Rplus_assoc`, `Rplus_0_l`, `Rmult_comm`, `Rmult_assoc`, `Rmult_1_l`, `R1_neq_R0`, `archimed`, `completeness` (Raxioms.v L125–L453), and `total_order_T` (Rdefinitions.v L166).
- Because the script scans only the user's own files, any whitelisted name it encounters is by construction a **user re-declaration**. The whitelist can therefore only suppress findings; it can never legitimately recognise a stdlib axiom.
- **Root cause (RC5).**
- **Alternative interpretation.** It is meant to tolerate users who restate the standard axiom with its standard type instead of importing it. Even so, the type is not compared.
- **Severity.** High.

**D05b, agent route. Open.**

- In the MCP route, the agent compares `Print Assumptions` output with a short-name list (SKILL L211, L217).
- Whether identity confusion arises depends on how Rocq 9.1 prints assumption names (short or qualified), which was not observed because nothing was run. It also depends on agent behaviour (stochastic).
- The external `rocq_verify` (M6) uses qualified-prefix rules, but still accepts whitelisted unqualified short names. That is an MCP-side question outside the target.
- Needs CS001.2 observation.

## 4. Additional findings (D06–D16)

### D06: Inconsistent and partly inaccurate standard-axiom policy. Confirmed (static). RC6. Medium.

| Location | Set |
|---|---|
| SKILL.md L217 | classic, NNPP, functional_extensionality, propositional_extensionality, proof_irrelevance |
| commands/formalize.md L84–L86 | classic, functional_extensionality, propositional_extensionality, proof_irrelevance (no NNPP) |
| agents/axiom-eliminator.md L78–L85 | SKILL set + "Coq.Reals.Rdefinitions axioms" |
| references/axiom-elimination.md L11–L19 | SKILL set + reals + JMeq_eq; L23 adds Hypothesis to "custom" |
| check_axioms.sh L7–L13 (header) | SKILL set + JMeq_eq + "Real number axioms (Rdefinitions)" |
| check_axioms.sh L38 (code) | 18 names incl. functional_extensionality_dep, Raxioms, 11 real-number names |
| rocq-mcp verify.py @ fc95e58 (M6, external) | different again: no NNPP; adds eq_rect_eq, choice/description/epsilon variants, sig_forall_dec, sig_not_dec, primitives |

Against Stdlib 9.1 (R5):
- The actual axioms behind `functional_extensionality` and classical reals are `functional_extensionality_dep` (FunctionalExtensionality.v L26), and `sig_forall_dec` / `sig_not_dec` (ClassicalDedekindReals.v L110/L115). The latter two are absent from every rocq-skills list.
- `Rdefinitions` declares its `Parameter`s only inside a `Module Type` that a module implements.

Consequences:
- On the agent route, an honest reals development may be flagged as non-standard (conservative false positive).
- Lemma names on the lists cannot ever appear as assumptions, so they only widen D05a.

Rocq versions before 9.x were not checked (limitation).

### D07: Argument handling. Confirmed (static). RC7. Low.

- L25–L30: every non-`--report-only` argument overwrites `TARGET`. As a result:
  - `check_axioms.sh A.v B.v` checks only `B.v`;
  - a misspelt flag (`--report_only`) placed last becomes the target and exits 2. Placed first, it is silently dropped.
- L41–L42: a regular-file target is scanned whatever its suffix, which can feed D04.

### D08: Internal stderr suppression. Confirmed (static). RC8. Medium.

- L56 and L72 end in `2>/dev/null || true`. A grep failure therefore produces empty output, which is indistinguishable from "no match". Possible causes include an unreadable file, an I/O error, or a grep without `-P`.
- The empty output leads to a skip (L58–L60) or no finding, then to "Standard axioms only" (D04).
- This contradicts SKILL L182 ("Keep stderr visible … so real errors are not hidden").
- **H-08a (Open).** On hosts whose `grep` lacks PCRE `-P` (some BSD/macOS builds), every file might be skipped, giving a universal green verdict. Not verified: the host grep behaviour was not tested.

### D09: Exit-code contract mismatch. Confirmed (static). RC9. Low.

- SKILL L181: `--report-only` "suppresses exit 1 on findings; real errors still exit 1".
- check_axioms.sh exits **2** on errors (L18, L34, L49).
- admitted_analyzer.py exits 1 for "No .v files found" (L153), which collides with "findings", and exits **0** for the same error under `--report-only`.
- review uses `--report-only` (L70–L71), so a wrong path yields a clean-looking review.

### D10: Guarantee not enforced; non-equivalent alternatives; non-blocking axiom outcome. Confirmed (static). RC10. High.

Observations:
- SKILL L14 asserts soundness given "no Admitted and standard axioms only".
- The Quality Gate (L206–L215) routes the axiom condition to an agent-issued `rocq_query("Print Assumptions …")` and to external `rocq_verify`.
- MCP is "no" in the capability table, with fallback "scripts + coqc" (L122).
- The `scripts_only` profile (L138–L146) lists limitations but does not mention that the axiom audit degrades to a lexical scan.
- checkpoint L35–L39, review L71, formalize L88 and references/axiom-elimination L25–L35 present `check_axioms.sh` and Print Assumptions as **alternatives**.
- checkpoint states only "Will NOT create checkpoint if build fails" (L74). It gives no instruction on axiom findings.
- autoprove completion is "all Admitted in scope are filled" (L84).
- The cycle-engine regression set (L115) omits "new axiom introduced".
- Nothing in the repo enforces "never add axioms" (SKILL L20) beyond these checks.

Root cause: the architecture places the soundness-critical check in prose plus an optional external service, and documents a weaker local substitute as equivalent.

Alternative interpretation: the authors intend MCP as the real path ("MCP tools are normative", plugin README L64–L66) and see the scripts as convenience. But SKILL L122 explicitly makes MCP optional, and README L52 says the skill "works standalone with coqc".

Analog: the parent relabelled its checker "best-effort" (L5, PR #99) about 4 h after the translation point.

Mitigation present: with MCP, `rocq_verify` in autoprove Phase 2 (L71) adds an external deterministic check, though only for that call path.

### D11: admitted_analyzer.py lexical gaps. RC11. Medium.

- L34–L36 (Confirmed). `read_text(encoding='utf-8')` failures (`OSError`, `UnicodeDecodeError`) return `[]`, so the file is skipped silently and counts as zero Admitted.
- L57/L72 (Confirmed). Per-line regex `\bAdmitted\s*\.` / `\badmit\s*\.`. Matches inside comments or strings count, which is conservative. `Admitted` and `.` split across lines are missed.
- `Admit Obligations` (Program), which admits obligations, matches neither pattern (**Supported**). The Program refman chapter was not read; to be confirmed in CS001.2.
- Note: per R3, `Admitted` creates an axiom, so this tool is the only lexical safety net for the D03a `Admitted` vector.

### D12: MCP dependency unresolvable as documented; classifier unused. RC12. Medium.

- README L52 links `https://github.com/rocq-mcp/rocq-mcp` → 404 (M1).
- README L67/L70 and doctor L46/L51/L116–L117 install or compare via `uvx rocq-mcp` / PyPI. All PyPI name variants → 404 on 2026-12-01 (M2).
- The doctor version check `uvx --version rocq-mcp` (L46) is **H-12a (Open)**: by uv CLI convention it likely prints uv's own version. Not verified against uv documentation in this session.
- The inferred real server LLM4Rocq/rocq-mcp installs from source and needs `pet`/pytanque for `rocq_query` and the interactive tools (M4).
- At `fc95e58` that server provides `rocq_assumptions` with closed / standard_only / suspicious classification (M5). rocq-skills never references it and leaves raw Print Assumptions interpretation to the agent.
- Later server changes (M8: `rocq c` replacing coqc; pyrocq replacing pytanque) indicate drift that is not tracked by a pin.
- Effect: users are pushed toward the `scripts_only` route, which amplifies D10.
- Alternative interpretations: the package may have been planned for PyPI, or the link may be an unpublished alias. The state at 2026-04-02 is unknown; only the 2026-12-01 state was observed.

### D13: Prose-only "engine" and unscoped snapshot. Confirmed (static). RC13. Medium.

- admitted-filler-deep L73–L75: "Engine creates path-scoped snapshot … rolls back on regression", "Engine enforces `--deep-scope`, `--deep-max-files`, `--deep-max-lines`". No engine code exists. Only the agent can perform these steps.
- cycle-engine L111 defines the "path-scoped snapshot" as `git stash push -m "pre-deep: file:line"`, without a pathspec. By standard git semantics this stashes **all** tracked modifications and reverts them in the working tree. That is not path-scoped, and deep work then starts without the session's uncommitted edits until a pop. (git documentation was not fetched in this session; this inference rests on documented git behaviour and should be reproduced in CS001.2.)
- The header fence ("immutable during deep mode", cycle-engine L104–L107) is instruction-only, with no diff check in the hook.

### D14: Guardrails scope vs wording. RC14. Low.

- hooks.json registers PreToolUse on `Bash` only.
- guardrails.sh exits 0 in four cases: disabled (L5), command unparsable (L45), cwd not recognised as a Rocq project (L64–L67), or a bypass token is present (L76–L98).
- It never inspects Edit/Write tool use, axioms or proof content.
- plugin README L77–L93 accurately documents the git-only scope and the overrides, which makes this a documented limitation. Top-level wording ("safety guardrails", README L17; marketplace description) may suggest broader protection.
- **Not a security claim.**

### D15: Auxiliary scripts. Confirmed (static). RC15. Low.

- find_golfable.py: `--filter-false-positives` is parsed (L123) and passed (L132), but `filter_fp` is never used inside `find_patterns` (L17–L118).
- parse_rocq_errors.py:
  - emits categories (`universe_error`, `termination`, `admitted_present`, `syntax_error`, `unknown`; L54–L77) that differ from proof-repair's `errorType` schema (`synth_instance`, …; proof-repair L13);
  - maps "no matching clauses" to `unsolved_goals` (L66–L67);
  - is not listed in the SKILL L168–L174 primitives table, and no workflow references it.
- smart_search.sh: the header (L2–L9) promises a "Coq standard library (coqc + Search)" search and a `--dir=` option. The code takes a positional dir (L16) and only greps locally, then prints suggestions.

### D16: Documentation residue and inconsistencies. Confirmed (static). RC16. Low.

- README L91 says "MIT licensed", but LICENSE is Apache-2.0. Whether an attribution notice for the MIT parent is required is an **open question**, outside SRES competence. No legal claim is made.
- Lean residue: `--deep-sorry-budget` (prove L31, autoprove L31, autoformalize L32, cycle-engine L107/L122); `--scope=sorry` (review L27/L36/L45); "Files are restored after analysis" (review L11).
- The review output template pre-fills "Standard axioms only" (L89–L90).
- Undefined terms: `ledger` (formalize L62); "Silent global axiom" (formalize L59–L63); `--presentation` (formalize L82; draft; learn).
- README L50 says MCP is "Required for full functionality", while SKILL L122 marks it optional. Both can hold, but readers get mixed signals.
- bootstrap.sh is a silent no-op when `CLAUDE_ENV_FILE` is unset (L4, L11) yet prints "Rocq v1 ready" (L27). Other hosts have no bootstrap at all.

## 5. Negative findings (preserved)

- No network calls, credential handling, `eval` of untrusted input, or file deletion in any script. guardrails.sh blocks rather than performs destructive git operations.
- check_axioms.sh does **not** mutate files. The parent's file-mutation problem (L5) is absent, though its doc residue remains (D16).
- No generated, vendored or binary content. All 44 files are human-readable text.
- No upstream issue, PR, advisory or public third-party report about rocq-skills was found (X1). This is not evidence that the findings are novel.
- The skill does instruct the semantically correct check (`Print Assumptions`) in its Quality Gate and its references, so the correct oracle is known to the artefact.

## 6. Proposed reproduction cases (for CS001.2; **not run**)

All fixtures are SRES-authored minimal `.v` files, compiled with a pinned Rocq 9.1 toolchain inside an isolated container. They run check_axioms.sh at the target SHA, unmodified, with stdout and exit code recorded.

| Case | Fixture | Expected script behaviour (from static reading) | Oracle expectation | Tests |
|---|---|---|---|---|
| R1 | `Ax.v`: `Axiom bad : False.` only | "Standard axioms only", exit 0 | `bad` is a non-standard axiom | D02, D04 |
| R2 | `A.v`: `Axiom bad : False.` + `Lemma l : False. exact bad. Qed.`; `B.v`: `Require Import A. Theorem t : False. exact l. Qed.`; target `B.v` | green, exit 0 | `Print Assumptions t` lists `A.bad` | D03a |
| R3 | `Lemma l : False. Admitted. Theorem t : False. exact l. Qed.` | green, exit 0 | `l` listed as axiom | D03a |
| R4 | `Axiom classic : False. Theorem t : False. exact classic. Qed.` | green, exit 0 | `classic` (local, type False) listed; type ≠ stdlib | D05a |
| R5 | `Axioms a b : False. Theorem t : False. exact a. Qed.` | green, exit 0 | `a` listed | D03b |
| R6 | `#[local] Axiom x : False.` + theorem using it | green | `x` listed | D03b |
| R7 | `Example e : False. exact x. Qed.` + `Axiom x : False.` and no other declaration | skipped → green | `x` listed | D02 |
| R8 | `Module Type S. Parameter p : nat. End S.` + `Theorem t : True. exact I. Qed.` | `CUSTOM AXIOM`, exit 1 (false positive) | closed under global context | D03b (FP) |
| R9 | `Unset Guard Checking.` + non-terminating Fixpoint used to prove `False` | green | Print Assumptions reports the unchecked fixpoint (R1) | D03a |
| R10 | Section with `Hypothesis h : False.` + lemma, after `End` | green | discharged: not a global assumption (control, should agree) | control |
| R11 | Directory where every file only has `Instance` / `Fixpoint` declarations plus an `Axiom` | green | axioms present | D02, D04 |
| R12 | `check_axioms.sh A.v B.v`, with the axiom only in `A.v` | green | axiom present | D07 |
| R13 | unreadable file (`chmod 000`) containing an Axiom | green | n/a (error expected) | D08 |
| R14 | admitted_analyzer on a Latin-1-encoded file containing `Admitted.` | 0 findings | 1 Admitted | D11 |
| R15 | `admitted_analyzer.py /nonexistent --report-only` | exit 0 | error expected | D09 |

**Oracle.** For every theorem/definition in scope:
1. Compile with `coqc` (or `rocq c`).
2. Run `Print Assumptions <qualified name>.`
3. Parse the kernel-reported assumption set.
4. Compare by **fully qualified name and type** against an explicit allowlist pinned to the toolchain (e.g. `Stdlib.Logic.Classical_Prop.classic`, `Stdlib.Logic.FunctionalExtensionality.functional_extensionality_dep`, `Stdlib.Reals.ClassicalDedekindReals.sig_forall_dec`, …), derived from R5.
5. Count every declaration examined. A zero-coverage run is a failure, not a pass.

Optional cross-checks: LLM4Rocq/rocq-mcp `rocq_assumptions` verdict, and `coqchk` on the compiled `.vo`.

The primary metric is the agreement between the script's verdict and the oracle per fixture. Secondary: exit code. No agent run is needed for R1–R15. Agent-route questions (D05b, D10 stochastic behaviour) need a separate, designed experiment (CS001.2/3 scope).

## 7. Unresolved questions

1. Was the omission of the semantic step intentional (fallback design) or a translation omission? (Author intent; no contact, by constraint.)
2. Does Rocq 9.1 `Print Assumptions` print short or qualified names, which decides D05b?
3. Which grep implementations make L56/L72 fail (H-08a)?
4. What exactly does `uvx --version rocq-mcp` print (H-12a)?
5. Does `Admit Obligations` create axioms reported by Print Assumptions? It is expected to; confirm against the Program refman chapter.
6. Was `rocq-mcp` on PyPI at any time between 2026-04 and 2026-12? (PyPI shows no project page now; history is not observable via the JSON API for a non-existent project.)
7. Licensing: obligations arising from an Apache-2.0 relicensed translation of an MIT project (legal question, out of scope).
8. Behaviour with Coq 8.x toolchains (the doctor does not pin a version).
