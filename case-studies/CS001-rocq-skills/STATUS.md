# Status

CS001: OPEN. Static audit accepted within bounded scope under the owner's conditional transition instruction; see [CS001_1_DECISION.md](CS001_1_DECISION.md). The public E2 oracle has been revised and recalibrated after independent REVISE. No scored subject comparison or repair has been performed. D05b remains OPEN/deferred. No upstream contact or publication authorized.

| Stage | State | Accepted evidence |
|---|---|---|
| CS001.1 | ACCEPTED — STATIC SCOPE ONLY | [Decision](CS001_1_DECISION.md); [CP01](checkpoints/CS001-1-CP01.md), [CP02](checkpoints/CS001-1-CP02.md), [CP03](checkpoints/CS001-1-CP03.md); RV1 reviewed SHA `904ff7a`; CR amendment `18a779c`; target `11cbe88` |
| CS001.2 | E2 — REVISED CANDIDATE FOR INDEPENDENT REVIEW | [Revision report](E2_REVISION_REPORT.md), [protocol candidate](EXPERIMENT_PROTOCOL.md); owner freeze pending |
| CS001.3 | NOT STARTED | — |
| CS001.4 | NOT STARTED | — |
| CS001.5 | NOT STARTED | — |
| CS001.6 | NOT STARTED | — |
| CS001.7 | NOT STARTED | — |

Use explicit owner decision, reviewed SHA, verdict and evidence links to update status. Researcher completion is not gate acceptance. Previous state is preserved at `18a779c`.

## CS001.2 internal packages

| Package | State |
|---|---|
| E1 | MACHINE PASS (CP08); INDEPENDENT REVIEW BLOCKED (CP11) — 1 CRITICAL, 3 MAJOR, 2 MINOR; mandatory custody and restricted execution unresolved; not accepted |
| E2 | REVISED PUBLIC CANDIDATE — 39/39 primary, 38/38 control, and fresh motive replay; independent re-review pending |
| E3 | NOT STARTED — requires E2 review and owner freeze acceptance |
| E4 | NOT STARTED — requires E3 review |
| E5 | NOT STARTED — requires E4 review |

No package exit is accepted. Owner approval of the organization is not approval of experimental evidence or disclosure. See D020.

D021: two required toolchain smoke environments passed; historical 9.1.0 is no longer an E1 blocker. E1 remains unaccepted pending custody and review. See VERSION_POLICY.md.

CP07: historical build and smoke succeeded once; no further historical run. Required identity and confinement guards strengthened. See ENVIRONMENT_REGISTER.md and EVIDENCE_CUSTODY_PROPOSAL.md. No E2 authorization.

CP08: CP07 source-generation error corrected on immediate readback; final hardening CI pending. CP06 head CI completed both required jobs SUCCESS.

CP09: CP08 final CI 46791079982 succeeded 2/2; D022 custody architecture approved, concrete custody not verified. No phase advance.

CP10: private store provisioned; neutral linked-account write/read verified. No restricted evidence transferred. Separate reviewer access, least privilege and custody settings remain unverified. No E2 authorization.

CP11: [E1 independent review](E1_INDEPENDENT_REVIEW.md) at candidate `7e4423ca03af8dd7638c5c2a8b94f8f45a83ba84`: BLOCKED. Required public smoke 2/2 and unchanged infrastructure confirmed; neutral access confirmed within same-account scope. No E2 until custody, executor and technical blocking findings resolved and fresh review/owner disposition. No infrastructure changes in review.

CP12: organization migration and public main ruleset verified; owner-reported private Actions disable not directly verifiable. [Custody R1 proposal](E1_CUSTODY_R1.md), neutral helper/tests candidate; no real anchor, backup, separated credentials or gate acceptance. E1 remains BLOCKED. No E2.

CP13: [neutral custody CI](https://github.com/Sidrlabs/sres/actions/runs/46800328219) tested `0d157b6958977c2256e96d16b909ad37de1373a2`, job 143184800913 SUCCESS; Python 3.12.3, 13/13 generated-data tests passed (raw job log independently retrieved in same author session). This is narrow helper validation, not actual custody/backup/signature/role verification. E1 remains BLOCKED. No private material or real public anchor, no E2.

CP14: owner OS corrected to Arch Linux; [owner-local backup candidate](../../infrastructure/custody/ARCH_LINUX.md) and synthetic recovery drill added. Actual owner machine, keys, encrypted volume, independent backup and role separation not verified. E1 remains BLOCKED.

CP15: [neutral backup CI](https://github.com/Sidrlabs/sres/actions/runs/46805179670), tested `cdef39268cf8dc1d318372063ccc52a392cd907c`, job 143201278052 SUCCESS. Original logs confirm 13/13 commitment tests and synthetic GnuPG/Git backup drill PASS (2 positive, 5 negative controls). Actual Arch machine, encrypted volume, owner key, independent backup copy and role separation unverified; E1 remains BLOCKED. No real evidence or public anchor, no E2.

CP16: owner directed deferral of additional off-device backup setup and return to the full CS001 research/repair plan. Local Arch Linux custody deployment and key/backup recovery checks were reported successful by owner (not independently replayed); initial secret-key recovery failed with zero imported keys, corrected V2 export/encryption and functional recovery subsequently owner-confirmed. No actual private content, opening, fingerprint, or anchor published. Independent off-device copy, separate principals, retention/configuration verification and restricted-executor authorization remain open. No waiver of C01, no E1 acceptance, no E2 authorization. Next: bounded E1 technical remediation M01–M03 and N01–N02, followed by fresh independent review. Public synthetic-only scope is a possible separately approved stage boundary, not an existing exception. Full seven-stage PLAN.md retained; do not narrow the repair to a single script. No upstream publication authorized by this checkpoint.

CP17 / D023: owner-approved public-only CS001 scope; expanded restricted-custody infrastructure removed from public-mode prerequisites, retained for future restricted work. E1 restricted remains BLOCKED; public E2 preparation/exploratory tests authorized. [X01](exploratory/X01_SCRIPT_REPRODUCTION.md): 8 synthetic inputs x 2 processes = 16 observed invocations; five suspect green outcomes, two expected clean/detection controls and one missing-path error control; no Rocq semantic oracle yet. No upstream change. Next E2 calibration/freeze and full reproduction; retain whole defect register.

CP21: primary and reduced control calibration complete within the
[documented bounds](ORACLE_VALIDATION.md). Baseline predictions are
at CP18. Initial adverse runs are preserved. [K matrix](e2/CALIBRATION_MATRIX.tsv),
[freeze candidate manifest](e2/FREEZE_CANDIDATE.sha256). The next action
is independent review of this exact candidate and owner disposition of
the proposed E3 cells and policy bindings. Restricted E1 state is
unchanged. E3 has not started.

CP22: [E2 control review](E2_CONTROL_REVIEW.md) PASS WITH SCOPED REMARKS at `4adf22f32f4441ef321bade7b19b7b3a93de2a0f` for calibrated public subset; raw evidence and original control CI verified retrospectively, no new Rocq replay. E3 exact fixtures/scopes/policy freeze and owner authorization pending. No general completeness claim or infrastructure expansion.

CP28: [independent REVISE](E2_INDEPENDENT_REVIEW_4adf22f.md) at
`4adf22f32f4441ef321bade7b19b7b3a93de2a0f` addressed by the
[revision candidate](E2_REVISION_REPORT.md). Both versions recover
the omitted stored-motive axiom and guard bypass. CP22 and all prior
observations remain in history. The current candidate needs independent
re-review, exact E3 manifest freeze and owner authorization.
