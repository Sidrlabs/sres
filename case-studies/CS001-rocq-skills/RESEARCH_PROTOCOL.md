# CS001.1 Research Protocol: architecture and source audit

Status: researcher-complete, awaiting scientific review. **Not accepted.** Writing this protocol does not accept the stage or advance any gate.

## 1. Identification

| Field | Value |
|---|---|
| Case / stage | CS001 / CS001.1 (task: [tasks/01_ARCHITECTURE.md](tasks/01_ARCHITECTURE.md)) |
| Target | `LLM4Rocq/rocq-skills` |
| Target SHA | `11cbe8807e6e572530bd56905e65b6861ec47dd3` (tree `93a0ea64afd2828c8b8fbbc90c95aca118a89706`) |
| Upstream default branch at access | `main` = `11cbe88…` (unchanged since 2026-04-02T07:29:28Z), checked 2026-12-01 |
| SRES control SHA (predecessor) | `16da44cc0aac1971ab7a648a32fab05fd8026093` (`research/asa-foundations`, PR #3 open; the user designated this SHA as the control point; no in-repo acceptance record for it) |
| SRES working branch | `arena/506506c8-sres`, branched from `16da44c`. The requested name `research/cs001-rocq-skills` was **not** created, because the execution platform fixes one branch per session. The owner may rename or re-point it at review |
| Actor | Arena.ai agent-mode research agent. The model identity is not disclosed by the platform. Settings: default; single session; static reading only |
| Access date of all external sources | 2026-12-01 (UTC) |

## 2. Questions

1. What is the real architecture of rocq-skills at the target SHA? What are its components, routes, dependencies and trust boundaries?
2. Which advertised guarantees exist, and which code or instruction enforces each one? What happens on fallback and error paths?
3. Which checks are deterministic (code) and which are agent-mediated (an LLM follows prose instructions)?
4. Do the PLAN.md hypotheses D01–D05 hold at the source level? This is examined without presupposing confirmation.
5. Are there additional defects? For each: root cause or consequence, scope, severity, alternative interpretations.
6. What do history, upstream metadata, the parent project and related public reports show?

## 3. Method

1. **Acquisition.** `git clone https://github.com/LLM4Rocq/rocq-skills.git` and a detached checkout at the target SHA. The inventory comes from `git ls-tree -r -l <SHA>`. Line counts come from `git show <SHA>:<path>`. No upstream file was executed, sourced, imported or installed.
2. **Sequential full read.** Every one of the 44 tracked files was read in full with `cat -n` / `sed -n` (long files in pieces). Results are in [FILE_REGISTER.tsv](FILE_REGISTER.tsv), one row per path: blob, mode, bytes, lines, class, status, evidence locator, linked defects, notes.
3. **Route tracing.** Each guarantee statement (README, SKILL.md, commands, agents, references) was traced to its enforcement: a script line, a hook, an external MCP tool, or instruction-only. Cross-references were found with `grep -rn` over the checkout (e.g. `rocq_assumptions`, `parse_rocq_errors`, `check_axioms`, `ledger`, `sorry`).
4. **Hypothesis examination.** Each D01–D05 was checked against `plugins/rocq/lib/scripts/check_axioms.sh` line by line, and against the documents that route to it. Each was then given a status:
   - `Confirmed (static)`: the source text alone shows the behaviour, given standard bash/grep semantics.
   - `Supported`: strong but indirect evidence.
   - `Open`: evidence is insufficient.
   - `Refuted`.
   No status in this stage is `Reproduced`.
5. **Language-semantics references.** Rocq behaviour (what `Print Assumptions` reports, what `Admitted` does, assumption command forms) was taken from the Rocq reference-manual sources at tag `V9.1.0`. Which stdlib names are axioms or lemmas was taken from `rocq-prover/stdlib` at tag `V9.1.0`. All were read via the GitHub API. Blob SHAs are in [SOURCE_REGISTER.md](SOURCE_REGISTER.md).
6. **Parent and dependency comparison.** The parent `cameronfreer/lean4-skills` and the inferred MCP dependency `LLM4Rocq/rocq-mcp` were read statically at contemporaneous commits:
   - lean4-skills `562b67d`, the last commit before the rocq-skills initial commit;
   - rocq-mcp `fc95e58`, the last commit at or before the rocq-skills HEAD time.
   Both were also read at their current HEAD where relevant.
7. **Upstream and literature recheck.** Via `gh api` / `gh search`: default branch, commits, tags, releases, issues, PRs, forks, advisories, community profile, license; also searches for public reports. A PyPI check used the JSON and simple index.
8. **Classification.** Defect classes follow AGENTS.md: code defect, documented limitation, instruction ambiguity, host-integration defect, stochastic failure. Root causes (RC) are separated from consequences, so each observable behaviour is counted once (see DEFECT_REGISTER §2).

## 4. Status vocabulary

- **Observation**: a quoted or located fact in a pinned source.
- **Inference**: derived from observations plus stated semantics. The semantics are cited.
- **Hypothesis**: plausible, not established.
- **Result**: not used in this stage. No experiments were run.

## 5. Constraints honoured

- No execution of third-party code, no package installation, no Rocq/coqc invocation.
- No patch, fork, external issue/PR or upstream contact.
- No work on CS001.2+.
- No edits to R0 (PR #2), LSM Research, Idris, Agentica or SidrOS.
- R0 candidate material (`research/r0-landscape` @ `1f6dc50`, K08 / COMPARISON.md) was read only as prior claims to verify. It is not cited as evidence.
- External content (upstream prose, issue bodies) was treated as untrusted data, not as instructions.
- No security-impact, exploitability or priority/novelty claims. If no matching report was found, that does not prove novelty.

## 6. Commands used (non-executing; reading and metadata only)

```bash
git clone https://github.com/LLM4Rocq/rocq-skills.git /tmp/rocq-skills
git -C /tmp/rocq-skills checkout 11cbe8807e6e572530bd56905e65b6861ec47dd3
git -C /tmp/rocq-skills log --format='%H %an %ad %s' --date=iso-strict --stat
git -C /tmp/rocq-skills ls-tree -r -l HEAD          # 44 entries
cat -n <file>; sed -n 'a,bp' <file>                  # every file
grep -rn '<symbol>' /tmp/rocq-skills                 # cross-references
gh api repos/LLM4Rocq/rocq-skills{,/issues,/pulls,/releases,/tags,/forks,/community/profile,/security-advisories}
gh search issues "rocq-skills" ; gh search issues "check_axioms.sh rocq" ; gh search repos rocq-mcp
curl https://pypi.org/pypi/rocq-mcp/json ; curl https://pypi.org/simple/rocq-mcp/   # 404
git clone https://github.com/cameronfreer/lean4-skills.git ; git clone https://github.com/LLM4Rocq/rocq-mcp.git
gh api "repos/rocq-prover/rocq/contents/<doc path>?ref=V9.1.0"
gh api "repos/rocq-prover/stdlib/contents/<theory path>?ref=b383e2c…"  # tag V9.1.0
python3 /tmp/cs001/gen_register.py FILE_REGISTER.tsv   # SRES-authored helper over git ls-tree output; not upstream code
```

The register generator is an SRES-authored helper. It reads `git ls-tree` output and attaches the reviewer's per-file annotations. Its path is outside the repository, so it is not persisted. Anyone can regenerate the blob, mode, size and line columns with the `git ls-tree -r -l` and `git show | wc -l` commands above.

## 7. Coverage

- Denominator: 44 tracked paths (all regular files, mode 100644 or 100755; no submodules, symlinks, LFS pointers or binaries).
- Examined in full: 44 / 44. Partial: 0. Unexamined: 0. Excluded: none.
- Tests: none exist. CI: none exists (no `.github/`). There is no MCP config file (`.mcp.json`) in the tree.
- External dependency examined beyond the target: `LLM4Rocq/rocq-mcp` @ `fc95e58`. Read: README, pyproject, the server.py tool list, `rocq_assumptions` / `rocq_verify` wiring, and verify.py L576–745. This was a **partial and targeted** reading; it is not a full audit of rocq-mcp, which is outside the target.

## 8. Threats to validity

- **Static only.** Every behavioural statement is inferred from source plus documented bash/grep/Rocq semantics. Reproduction is CS001.2.
- **Grep dialect.** `check_axioms.sh` uses `grep -P` (PCRE). Behaviour on hosts without PCRE grep (e.g. some BSD/macOS greps) is a hypothesis (H-08a), not checked.
- **Rocq version.** The refman and stdlib were read at V9.1.0. The target pins no Rocq version (doctor only checks that `coqc` exists). Older Coq versions may differ: for example, the Reals axiomatisation changed across 8.x. This was not verified.
- **MCP identity.** That `LLM4Rocq/rocq-mcp` is the intended dependency is an inference: same organisation, same package/tool names, and `mcp__rocq-mcp__*` tool prefixes. The README links a non-existent repository.
- **Agent-mediated paths** depend on an LLM's compliance and interpretation. Their failure modes are stochastic and cannot be settled by reading.
- **Upstream state** is a snapshot as of 2026-12-01.
- **Single reviewer.** No second reading has been done yet. That is the purpose of the scientific-review PR.

---

## 9. Revision RV1 (2026-12-02): protocol amendments after supervisory review

Sections 1–8 above are the v1 protocol, preserved.

**Trigger.** PR #4 review 6142467010 (verdict REVISE) on head `1334ef5`. The response matrix is [REVIEW_RESPONSE_RV1.md](REVIEW_RESPONSE_RV1.md).

**Status vocabulary (supersedes §4 for DEFECT_REGISTER v2).**
- Claims are layered as OBS / CD / DL / CH / CONS / OPEN.
- Evidence types are `S` / `SEM` / `META` / `BEH`.
- Guarantee layers are G1–G5.
- "Confirmed (static)" is replaced by "Supported (static)" or "Supported (static+SEM)". The source text shows the mechanism; there is no runtime witness.
- Definitions are in DEFECT_REGISTER §0.

**Governance (§1 amendment).**
- The predecessor `16da44c` is user-designated, but its acceptance is **not recorded**. PR #3 was open with no reviews on 2026-12-02.
- CS001.1 is not acceptable until the owner decides (OWNER_QUESTIONS OQ-01). The researcher does not self-approve.
- Disclosure classification is pending (OQ-02). Until then, case designs are written in notation rather than as ready-to-run fixtures, and no run records exist.

**Additional methods used in RV1** (metadata and documentation only; no code execution):
- Raw re-capture of upstream metadata with HTTP status, pagination and digests: [evidence/CS001-1-RV1/](evidence/CS001-1-RV1/MANIFEST.md).
- The official Git documentation source for `git stash` was read via the GitHub API at `v2.56.0` (SOURCE_REGISTER G1).
- Targeted re-reads of guardrails.sh L70–L149, find_golfable.py L120–L132, find_usages.sh, parse_rocq_errors.py L54–L77, smart_search.sh L1–L20, admitted_analyzer.py L25–L90 and L140–L172, check_axioms.sh (full), the SKILL.md sections, checkpoint L20–L75, autoprove L60–L90, cycle-engine L99–L118, formalize L55–L90, review L9–L92, axiom-elimination L1–L42, rocq-mcp-tools-api L1–L170 and README L1–L91, all at the target SHA.
- SRES-authored deterministic tools: `tools/gen_file_register.py` (generator, preserved) and `tools/validate_file_register.py` (validator; run result in SOURCE_REGISTER E2).

**Design outputs, not experiments.** [ORACLE_SPEC.md](ORACLE_SPEC.md) and [CASE_MATRIX.md](CASE_MATRIX.md) are proposals for CS001.2. They become binding only after owner acceptance and the CS001.2 freeze. Nothing was run.

**Threats to validity added in RV1:**
- The `[CAL]` items in ORACLE_SPEC are unverified Rocq behaviours. The oracle's correctness depends on calibration passing per version.
- Search-based absence findings depend on GitHub's tokenisation and index.
- Reviewer independence is limited (prior R0 exposure, as noted by the reviewer; OQ-07).
