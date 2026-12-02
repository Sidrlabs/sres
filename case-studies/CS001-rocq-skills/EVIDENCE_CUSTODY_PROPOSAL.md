# CS001.2 — restricted evidence custody proposal (E1)

Status: PROPOSED / BLOCKED — no owner-authorized nonpublic store or reviewer access demonstrated. SRES is public. D020 and OQ-02 prohibit restricted fixtures/logs/oracle artifacts in public Git, PRs, Actions logs/artifacts, issues or attachments. No storage provisioned or material uploaded.

## Recommended arrangement

- Owner creates separate private evidence repository or equivalent encrypted object store. Prefer private Git for versioned manifests and reviewer access; encrypted object storage for large or sensitive artifacts. No public fork, Pages, workflows, cross-repo sync or caches. Verify private visibility, limit collaborators/app installations, use MFA and least privilege. No private repository name or credentials in public records.
- Owner designates custodian and reviewer(s); grant explicit read access to reviewer and minimum write access to executor. Verify both roles with a synthetic harmless test object before restricted work. Isolated executor: no unrelated files/secrets, restricted network, ephemeral execution. Transfer evidence from trusted host outside subject execution. Private CI is not automatically confidential from collaborators/service operators: approve host, log retention and access separately.
- Per run: append-only record of run/cell ID, protocol/target/environment/fixture/oracle hashes, commands, timestamps, exits, stdout/stderr and provenance. Generate SHA-256 manifest of exact bytes; sign or anchor privately to independently witnessed commit/version. Reviewer verifies bytes and manifest. Encrypt backups; log access; owner approves retention/deletion. Git history alone is not immutable against admin rewriting; use protected refs/immutable object versions. Hashes of low-entropy material can disclose information; do not publish them automatically.
- Public SRES contains only disclosure-reviewed status and opaque references; hashes only if expressly permitted. Reviewer must inspect actual private artifacts, not merely public digests.

## Gate checklist

| Requirement | State |
|---|---|
| Owner approval of concrete location, retention, host and disclosure | OPEN |
| Private visibility and access verified | NOT TESTED |
| Executor/reviewer access with neutral object | NOT TESTED |
| Independent custody/reproducibility review | PENDING |

No waiver or new policy decision. E1 cannot close and E2/restricted work cannot start under the execution protocol until custody resolved.
