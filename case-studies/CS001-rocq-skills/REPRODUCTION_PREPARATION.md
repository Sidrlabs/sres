# CS001.2 — preparation checkpoint (2026-12-02)

Status: PREPARATION STARTED; no fixture execution, no scored evidence, no protocol freeze. Accepted static predecessor: `e7fba38fc8997aef82526aca50b312be02a1bf1c` (PR #4; CS001_1_DECISION.md). Target remains `11cbe8807e6e572530bd56905e65b6861ec47dd3`. This is a public high-level record only.

## Preflight observations
Official release API queried on 2026-12-02:
- https://api.github.com/repos/rocq-prover/rocq/releases/tags/V9.1.0 → V9.1.0, published 2025-09-15T12:51:13Z, non-draft/non-prerelease.
- https://api.github.com/repos/rocq-prover/rocq/releases/tags/V9.1.1 → V9.1.1, published 2026-02-09T16:15:17Z, non-draft/non-prerelease.
- https://api.github.com/repos/rocq-prover/rocq/releases/latest → V9.3.0, published 2026-09-19T13:32:36Z, non-draft/non-prerelease. This is the API-designated latest at this check, not proof that no later tag exists. Recheck at actual execution date.

Local assistant execution environment: command -v for rocq/coqc/coqchk/opam/docker/podman returned no paths; uid=0; GNU grep 3.11. No toolchain installed, no upstream script executed. These observations apply to this assistant container only, not to Arena or Codex.

## Entry conditions before execution
1. Review disclosure classification and authorize an evidence location for concrete fixtures and raw logs. Public high-level documentation is permitted; restricted records must not be committed here. If no permitted location exists, stop.
2. Provision isolated non-root execution with pinned versions, dependencies, load-path and trusted artifact digests. Verify actual installed binaries; distinguish missing releases from unavailable environments.
3. Materialize version-specific case/target/build manifests and policy membership; freeze exact expected outcomes and comparison reference prior to scoring. Validate calibration independently, report blocked cases and preserve changes to the protocol as distinct versions. See ORACLE_SPEC and CASE_MATRIX.
4. Run deterministic experiments only after prerequisites. D05b/G5 behavioral study deferred. No repair or upstream write. Gate requires reproducible witness/refutation/justified blocked status for D01–D04 and D05a plus clean controls; D05b OPEN under case decision.

Author: ChatGPT GPT-6.2; metadata preflight only. No experimental or independent implementation-validation claim.

## Superseding scope decision D021

See VERSION_POLICY.md: 9.3.0 primary, 9.1.1 control, 9.1.0 optional. This preflight history is preserved; the two required environments have subsequently passed public smoke tests (ENVIRONMENT_REGISTER.md). No authorization for restricted evidence execution or E2.
