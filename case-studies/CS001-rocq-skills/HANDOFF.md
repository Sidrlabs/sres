# Handoff — initial state

Read root AGENTS.md, VISION.md, ROADMAP.md, RESEARCH_WORKFLOW.md, research/asa/CHARTER.md, research/asa/ROADMAP.md, this case PLAN.md and STATUS.md. Read R0 source at the pinned candidate SHA separately (do not merge R0). Verify current branches and the accepted setup commit before writing.

Next: CS001.1 only, [task](tasks/01_ARCHITECTURE.md). Target SHA: 11cbe8807e6e572530bd56905e65b6861ec47dd3. No audit performed at setup. Stop at stage gate or checkpoint if coverage is unfinished.

For each subsequent handoff record: accepted predecessor SHA and decision, current branch and SHA, target SHA, actor/model/settings, scope, files examined/total/partial/unexamined, claims and statuses, artefacts and exact commands/results, changes, limitations, unresolved blockers, next batch/gate, PR link. Avoid claims of future completion. Keep existing records and append new checkpoint.

---

## Handoff — CS001.1 researcher completion (2026-12-01)

Latest checkpoint: [checkpoints/CS001-1-CP01.md](checkpoints/CS001-1-CP01.md). The initial-state record above is preserved.

- **Predecessor:** `16da44cc0aac1971ab7a648a32fab05fd8026093` (`research/asa-foundations`, PR #3 open). The user designated this as the control SHA. There is no in-repo acceptance record.
- **Branch:** `arena/506506c8-sres`, branched from the predecessor. The requested name `research/cs001-rocq-skills` was not created, because of the one-branch-per-session platform constraint. The commit SHA is in the PR.
- **Target:** `LLM4Rocq/rocq-skills` @ `11cbe8807e6e572530bd56905e65b6861ec47dd3`. Upstream `main` was unchanged on 2026-12-01.
- **Actor:** Arena.ai agent-mode research agent; model not disclosed; static reading only.
- **Scope:** CS001.1 only.
- **Coverage:** 44/44 files examined in full; 0 partial; 0 unexamined; no exclusions ([FILE_REGISTER.tsv](FILE_REGISTER.tsv)).
- **Claims:**
  - D01–D04 and D05a: Confirmed (static).
  - D05b: Open.
  - Additional D06–D16: Confirmed (static), except one Supported sub-item in D11.
  - H-08a and H-12a: Open.
  - Nothing reproduced. See [DEFECT_REGISTER.md](DEFECT_REGISTER.md).
- **Artefacts:** [RESEARCH_PROTOCOL.md](RESEARCH_PROTOCOL.md), [SOURCE_REGISTER.md](SOURCE_REGISTER.md), [FILE_REGISTER.tsv](FILE_REGISTER.tsv), [ARCHITECTURE_AUDIT.md](ARCHITECTURE_AUDIT.md), [DEFECT_REGISTER.md](DEFECT_REGISTER.md).
- **Commands:** listed in RESEARCH_PROTOCOL §6. No third-party code was executed.
- **Changes:** documentation inside `case-studies/CS001-rocq-skills/` only.
- **Limitations:**
  - static only;
  - Rocq 9.1 semantics come from docs and stdlib sources only;
  - the MCP dependency (LLM4Rocq/rocq-mcp) is inferred and was only partially read;
  - single reviewer.
- **Blockers:** none for review.
- **Next gate:** owner scientific review of the CS001.1 PR. Do not start CS001.2 before acceptance. CS001.2 inputs are DEFECT_REGISTER §6 (R1–R15 plus the oracle) and §7 (open questions).
- **PR:** https://github.com/sidrlab/sres/pull/4 (head `arena/506506c8-sres`, base `research/asa-foundations`; audit commit `8ba60e3`).

---

## Handoff: CS001.1 revision RV1 (2026-12-02)

Latest checkpoint: [checkpoints/CS001-1-CP02.md](checkpoints/CS001-1-CP02.md). CP01 and the earlier handoff records above are preserved.

- **Trigger:** PR #4 supervisory review 6142467010 (REVISE) on `1334ef5`. Response matrix: [REVIEW_RESPONSE_RV1.md](REVIEW_RESPONSE_RV1.md).
- **Predecessor:** `16da44c`. Acceptance not recorded (OQ-01). No self-approval.
- **Branch:** `arena/506506c8-sres`. The new head SHA is in the PR comment.
- **Target:** `11cbe88`, unchanged upstream at 2026-12-02.
- **Coverage:** 44/44 (unchanged). Register re-validated mechanically.
- **Claims:** DEFECT_REGISTER v2 (layered; 26 CD, 1 DL, 2 observation-only, 5 OPEN). Nothing reproduced.
- **New design inputs for CS001.2** (not binding until acceptance and freeze): [ORACLE_SPEC.md](ORACLE_SPEC.md), [CASE_MATRIX.md](CASE_MATRIX.md).
- **Owner decisions needed:** [OWNER_QUESTIONS.md](OWNER_QUESTIONS.md), OQ-01 to OQ-08.
- **Evidence:** [evidence/CS001-1-RV1/](evidence/CS001-1-RV1/MANIFEST.md).
- **Next gate:** control review of the RV1 head, then an owner decision. Do not start CS001.2.
- **PR:** https://github.com/sidrlab/sres/pull/4


---

## Handoff — CR amendment (2026-12-02)

CP03, CR_RESPONSE.md and revised ORACLE_SPEC/CASE_MATRIX address control review 6142769409. Owner direction recorded in OWNER_QUESTIONS. Do not treat the oracle as frozen or any predicted outcome as observed. After gate record, use a named child for CS001.2; verify toolchain availability, freeze protocol and evidence disclosure before execution. D05b remains OPEN/deferred. No other projects, upstream writes or merges.

## Handoff — static gate disposition

See CS001_1_DECISION.md (owner conditional transition; role overlap disclosed). CS001.2 preparation authorized, no experimental run. Create named child from this accepted static baseline; preserve stage-1 PR and checkpoint evidence. Resolve disclosure/storage and actual toolchain before freeze or execution.

## Handoff — owner-approved E1–E5 organization (2026-12-02)

D020 and [CS001_2_EXECUTION_PROTOCOL.md](CS001_2_EXECUTION_PROTOCOL.md) define the internal work packages. Current assignment E1 only. Read CP00 and REPRODUCTION_PREPARATION.md; validate the new executor's actual environment and resolve custody authorization. Stop at the E1 review gate or a blocker. No execution/calibration/scored runs recorded. The exact new head is external to this file, on PR #5. Static predecessor and prior checkpoints unchanged.

## Handoff — E1 infrastructure candidate

CP02 and ENVIRONMENT_REGISTER.md document the three-version public preflight. Infrastructure and CI are not yet runtime-validated. Resolve missing digests from actual public CI, rerun locked matrix, record evidence; preserve disclosure blocker and obtain review. No target experiments or E2 work.

## Handoff — actual E1 smoke and version lock

CP03: first public CI passed 9.1.1 and 9.3.0, blocked 9.1.0. ENVIRONMENT_REGISTER.md records actual logs and identities. The revised workflow pins observed 9.3.0 digest and offers a source-built exact 9.1.0 candidate; no successful reconstruction claimed. Review revised runs, package/stdlib provenance, lock procedure, and custody before E1 exit. No E2 or target tests.

## Handoff — locked preflight snapshot (CP04)

Infrastructure SHA `a6752e467a3095cbc4b6f50c3857c2217432c2af` verified by CI run 46788319904 on 9.1.1 and 9.3.0. Consult the live 9.1.0 job and ENVIRONMENT_REGISTER.md before declaring E1 complete. Resolve historical version lock or reasoned blocked disposition; restricted evidence store still requires owner authorization. Do not enter E2 before review.

## CP05 correction

The first exact source build failed on inherited OPAM version pins. New candidate removes those pins before installing the fixed 9.1.0 versions. Check current CI actual result and lock/provenance of a derived image before E1 review. Preserve failure evidence.

## CP06 — reduced version matrix

Owner approved D021; read VERSION_POLICY.md. Required primary 9.3.0 and control 9.1.1 smoke checks passed, including repeated checks on CP05. 9.1.0 build was still in progress at the observation; it is optional and not an E1 blocker. Automatic CI reduced to two cells. Next: inspect final CI results, resolve authorized evidence custody, and submit E1 for independent review. No E2 work.

## CP07 — E1 final preparation candidate, blocked at exit

Control parent dc93d2fe972b5b43620e3a97093d4d60d9c4ee95. Run 46788732592 completed 3/3 including optional derived 9.1.0; no further historical provisioning. CP07 enforces observed locked image/platform/library identity and effective runtime confinement, stages only public files. Verify new CI; prior PASS does not validate new guards. Custody proposal documented but owner-authorized location and reviewer access unverified. Independent E1 technical review with blockers explicit; no E2 or merge. Exact head external to file, PR #5.

CP08 corrects CP07 shell escaping and adds pre-provisioning syntax guards; prior CP07 run not evidence of CP08. Recheck CI on actual final HEAD, custody and independent review still outstanding.

## CP09 — final machine results and owner custody decision

CP08 tested SHA d0718e6c57bd63219a6cb3756b3bb6bc13f751f6; CI 46791079982 SUCCESS 2/2, direct isolation and lock markers verified. CP09 documentation only. D022 records approval of private storage arrangement, not E1 independent acceptance. Connector cannot create the private repository; owner provisioning and access verification remain blockers. Next: independent review of CP08 infrastructure and CP09 evidence/decision, verify custody. No E2 until gate satisfied.

## CP10 — owner-designated private store

Private visibility and linked-account neutral write/read verified; bootstrap policy recorded in the private store. No restricted data transferred. Private identifiers intentionally omitted from public records. Reviewer must verify own access and actual custody controls, including privilege separation, protected retention and configuration, then issue independent E1 disposition. Existing CP08 CI success unchanged. No E2 or merge.

## CP11 — independent E1 disposition

Reviewed candidate `7e4423ca03af8dd7638c5c2a8b94f8f45a83ba84`, machine SHA `d0718e6c57bd63219a6cb3756b3bb6bc13f751f6`. All 9 infrastructure/workflow blobs unchanged; raw CI 2/2 and optional historical outcome independently inspected. Neutral Bash controls identify producer-status propagation weakness. Private visibility and same-principal neutral access confirmed, not separated custody. **BLOCKED**; 1 CRITICAL, 3 MAJOR, 2 MINOR, see [E1_INDEPENDENT_REVIEW.md](E1_INDEPENDENT_REVIEW.md) and [CP11](checkpoints/CS001-2-CP11.md). Reviewer had no independent container runtime or admin-settings access; shared account/model-family limits disclosed. Next: owner resolves custody/executor authorization, separate E1 remediation, then fresh review. No E2, target experiments, oracle, infrastructure change, private mutation or merge.

## CP12 — custody preparation


CP12: organization migration and public main ruleset verified; owner-reported private Actions disable not directly verifiable. [Custody R1 proposal](E1_CUSTODY_R1.md), neutral helper/tests candidate; no real anchor, backup, separated credentials or gate acceptance. E1 remains BLOCKED. No E2.
Next: neutral candidate CI, owner-local backup and protected anchor drill, separately scoped principals, independent review; technical E1 remediation separate. No restricted ingestion or merge.

## CP13 — neutral custody CI

CP13: [neutral custody CI](https://github.com/Sidrlabs/sres/actions/runs/46800328219) tested `0d157b6958977c2256e96d16b909ad37de1373a2`, job 143184800913 SUCCESS; Python 3.12.3, 13/13 generated-data tests passed (raw job log independently retrieved in same author session). This is narrow helper validation, not actual custody/backup/signature/role verification. E1 remains BLOCKED. No private material or real public anchor, no E2.

## CP14 — Arch owner-local backup

CP14: owner OS corrected to Arch Linux; [owner-local backup candidate](../../infrastructure/custody/ARCH_LINUX.md) and synthetic recovery drill added. Actual owner machine, keys, encrypted volume, independent backup and role separation not verified. E1 remains BLOCKED.

## CP15 — synthetic recovery CI

CP15: [neutral backup CI](https://github.com/Sidrlabs/sres/actions/runs/46805179670), tested `cdef39268cf8dc1d318372063ccc52a392cd907c`, job 143201278052 SUCCESS. Original logs confirm 13/13 commitment tests and synthetic GnuPG/Git backup drill PASS (2 positive, 5 negative controls). Actual Arch machine, encrypted volume, owner key, independent backup copy and role separation unverified; E1 remains BLOCKED. No real evidence or public anchor, no E2.

## CP16 — return to core research

CP16: owner directed deferral of additional off-device backup setup and return to the full CS001 research/repair plan. Local Arch Linux custody deployment and key/backup recovery checks were reported successful by owner (not independently replayed); initial secret-key recovery failed with zero imported keys, corrected V2 export/encryption and functional recovery subsequently owner-confirmed. No actual private content, opening, fingerprint, or anchor published. Independent off-device copy, separate principals, retention/configuration verification and restricted-executor authorization remain open. No waiver of C01, no E1 acceptance, no E2 authorization. Next: bounded E1 technical remediation M01–M03 and N01–N02, followed by fresh independent review. Public synthetic-only scope is a possible separately approved stage boundary, not an existing exception. Full seven-stage PLAN.md retained; do not narrow the repair to a single script. No upstream publication authorized by this checkpoint.

## CP17 — D023 and exploratory reproduction

CP17 / D023: owner-approved public-only CS001 scope; expanded restricted-custody infrastructure removed from public-mode prerequisites, retained for future restricted work. E1 restricted remains BLOCKED; public E2 preparation/exploratory tests authorized. [X01](exploratory/X01_SCRIPT_REPRODUCTION.md): 8 synthetic inputs x 2 processes = 16 observed invocations; five suspect green outcomes, two expected clean/detection controls and one missing-path error control; no Rocq semantic oracle yet. No upstream change. Next E2 calibration/freeze and full reproduction; retain whole defect register.

## CP21 — public E2 candidate

CP18 preregistered 30 primary and 29 control cases. CP19 and CP20 record
the first results and adapter correction. Final evidence: 30/30 on
local Rocq 9.3.0 and 29/29 on locked 9.1.1 CI, including expected FAIL,
EMPTY and INCONCLUSIVE outcomes. CI tested
`f4bc01931cc310f56f28eb16bb62f30f518848a7`; the candidate SHA is the
CP21 commit on PR #5. Check the [validation](ORACLE_VALIDATION.md),
[per-case matrix](e2/CALIBRATION_MATRIX.tsv) and
[candidate protocol](EXPERIMENT_PROTOCOL.md). Independent reviewer
should replay the decisive controls and challenge the inventory,
theory and provenance bounds. Owner decides the E3 freeze, including
exact scored fixtures/scopes and relevant policy bindings. Subject
`11cbe8807e6e572530bd56905e65b6861ec47dd3` unchanged. No E3 scores
or independent acceptance.

## CP22 — bounded E2 control review

CP22: [E2 control review](E2_CONTROL_REVIEW.md) PASS WITH SCOPED REMARKS at `4adf22f32f4441ef321bade7b19b7b3a93de2a0f` for calibrated public subset; raw evidence and original control CI verified retrospectively, no new Rocq replay. E3 exact fixtures/scopes/policy freeze and owner authorization pending. No general completeness claim or infrastructure expansion.

## CP28 — repair candidate after independent REVISE

[Independent review](E2_INDEPENDENT_REVIEW_4adf22f.md) of
`4adf22f32f4441ef321bade7b19b7b3a93de2a0f` found a false P3_T PASS.
The [repair report](E2_REVISION_REPORT.md) explains F1–F4 and anchors
the revised test inputs and raw output. CP26 and CP27 bind the
runtime runs. Primary 39/39, control 38/38, and independent-process
primary repeat 1/1, with the original adverse logs retained.
Review the CP28 candidate in draft PR #5. Check the stored-term
walker and its incomplete interface, loaded-path binding, source
admission, and remaining scoped policy work. Pending independent
disposition and owner freeze. E3 has not started.
