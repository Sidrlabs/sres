# CS001.2 / E1 — independent technical review (2026-12-02)

**Disposition: BLOCKED.** Public environment machine smoke PASS is confirmed, not E1 acceptance. No E2, subject execution, oracle implementation/calibration, upstream write, merge or disclosure authorization. Owner decides acceptance.

## 1. Scope and independence

Reviewed candidate `7e4423ca03af8dd7638c5c2a8b94f8f45a83ba84`; executed infrastructure `d0718e6c57bd63219a6cb3756b3bb6bc13f751f6`; accepted static predecessor `e7fba38fc8997aef82526aca50b312be02a1bf1c`; subject `11cbe8807e6e572530bd56905e65b6861ec47dd3`. PR [#5](https://github.com/sidrlab/sres/pull/5), open draft. GitHub comparison: 12 ahead / 0 behind static predecessor; 2 ahead / 0 behind executed SHA, seven documentation paths changed. Independent recursive Git tree comparison: all 9 blobs (eight infrastructure files and workflow), paths, object IDs and modes identical. Both trees non-truncated. Upstream main API still points to the pinned subject. No upstream code was executed.

Reviewed root AGENTS, VISION, ROADMAP, RESEARCH_WORKFLOW, ARM/ASA charters, ASA roadmap, D019–D022, case PLAN, CS001_1_DECISION, execution protocol, version policy, environment register (including resource/provenance sections), preparation, custody proposal, OQ dispositions, task 02, STATUS/HANDOFF, CP00–CP10 and all 9 infrastructure/workflow files in full. Read private custody policy and neutral probe under existing authorization, with no private contents or identifiers reproduced here. Source evidence: GitHub connector responses and original CI job logs, not merely author summaries. Local neutral Bash controls below.

Reviewer: GPT-6.2, separate ChatGPT conversation, shared model family/project context with author, same linked GitHub principal; effort setting not independently established. Author did not supply this review's conclusions; the reviewer read prior records as required and independently inspected source and fetched primary CI records. Not independent account, model-family or execution-host replication. Local host observed UID 0, x86_64, GNU Bash 5.2.37; no rocq, opam, docker or podman on PATH. No new container execution or independent registry byte retrieval performed. CI evidence is retrospective observation through GitHub's trusted service, not a new replay.

## 2. E1 acceptance matrix

Status PASS means supported only in the specified scope, PARTIAL means incomplete evidence, BLOCKED means required condition unmet/unverifiable. Derived review criteria implement execution protocol section 2 and D019–D022; they are not newly ratified general SRES standards.

| ID | Required criterion | Independent disposition | Evidence / condition |
|---|---|---|---|
| E1-A01 | Baseline, target, ancestry and machine infrastructure unchanged | PASS | GitHub PR, compare, recursive tree comparison, upstream main |
| E1-A02 | Required official releases and version disposition | PASS | Official release API; D021; historical job logs |
| E1-A03 | Actual image, architecture, compiler, core/runtime, Stdlib, dependency identity | PASS for locked public smoke; PARTIAL for restricted execution | Both job logs and two lock files; same digests; transfer not demonstrated |
| E1-A04 | Reproducible setup, provenance and trusted artifact inventory | PARTIAL | Digest-pinned retrieval and setup documented; package inventory logged; restricted runner, actual load path and durable retrieval contingency not established |
| E1-B01 | Public compilation, closed theorem and kernel-check success | PASS (observed) | Both jobs successful; exact smoke source; checked markers, exit propagation for compile/check |
| E1-B02 | Fail-closed validation, negative/error controls | PARTIAL | Positive checks real; two neutral Bash counterexamples; end-to-end negative runner tests absent, M01 |
| E1-C01 | Actual non-root and effective public runtime confinement | PASS within observed public probe | UID/GID, zero CapEff, NoNewPrivs, read-only mount, loopback interface |
| E1-C02 | Isolated restricted executor, no unrelated data/secrets, controlled transfer | BLOCKED | No concrete approved executor demonstrated, M02 |
| E1-C03 | Resource and stopping limits established and justified | PARTIAL | Public flags and CI timeout exist; no verified effective cgroup limits or approved restricted workload budget, M03 |
| E1-D01 | Owner-authorized private store, private visibility, own neutral read | PASS within same-account scope | D022, independent metadata and exact branch/pinned neutral read |
| E1-D02 | Distinct executor/reviewer privileges and least privilege | BLOCKED | Same administrative principal, no demonstrated separate authorization, C01 |
| E1-D03 | Protected evidence history, integrity, retention, recovery and sharing controls | BLOCKED | Protected retention not established, configuration access limited, no approved backup/recovery evidence, C01 |
| E1-E01 | Scientific governance, scope, historical disposition, no premature phase advance | PASS within inspected public evidence | D019–D022, public workflow, diff and checkpoints; no evidence of subject runs in inspected scope |
| E1-E02 | Complete independent E1 review and owner acceptance | BLOCKED | This disposition; owner acceptance not given |

No aggregation of partial/blocked criteria into a passing percentage.

## 3. Actual CI and reproducibility evidence

Original [run 46791079982](https://github.com/sidrlab/sres/actions/runs/46791079982), event push, attempt 1, conclusion success, head exactly `d0718e6c57bd63219a6cb3756b3bb6bc13f751f6`. Independently fetched job summaries and original decoded job logs; both checkout and preflight steps successful. The runs are public neutral smoke, not research experiments.

| Observation | 9.3.0 (job 143153493312) | 9.1.1 (job 143153493785) |
|---|---|---|
| Registry digest (rocq/rocq-prover) | sha256:97a68f230e785726c3bab4ba17e1d416fdd630de4af4548eb49b08712f29af93 | sha256:9a1e969649a3cc3c6f310d5be5a842e2187384560337c6c0807aba9f8565efba |
| Image ID | sha256:74de0163ab4bfea2cbc0cc1bcf491dd2a68bbb2ab18e828feac9189a64216ab4 | sha256:68c2b82465b98676f9272ce9a90e959e69f455dda0bf0696a03dbe40857b8980 |
| Platform / default user | linux/amd64 / rocq | linux/amd64 / rocq |
| Rocq core/runtime | 9.3.0 / 9.3.0 | 9.1.1 / 9.1.1 |
| Stdlib | 9.2.0 | 9.0.0 |
| OCaml / OPAM / switch | 4.14.2 / 2.3.0 / 4.14.2+flambda | same |
| Regular .vo/.cmxs files | 1474 | 756 |
| SHA256 of library manifest | f18326b08e17fad2792e680ebe2e7fc4b64b3e5d52519e4cdc9cb05c9755a410 | 3dc2f470579d9efb430193c00cfde446ea68f642bcb200a0a60abe8a1aee79d9 |
| Lock verification | OK | OK |
| Rocq launcher SHA256 (reported) | b5969f43649df1c91d571e3fa9714e8317537d3c6cb27d0b7226dc15d3aae5b0 | 45800e202cb4c14b478bf002a7f3db7a23ff416e78f949f48d696279dd46966c |
| Smoke.vo SHA256 (reported) | 2ca4267bf1e6c2b36077519c84950986a9fdb1585c7976b1fd3b48fa138a64b3 | 475463d6ef9487da326e844d0bb59baa9790e3f8750b0ca4183af8665f2f6113 |
| Isolation, closed theorem, final marker | PASS / closed / PASS 01:56:42 UTC | PASS / closed / PASS 01:57:02 UTC |

Both report the same Smoke.v SHA256 `03ea345d94457eb9a542e8c7bf557c14c35fe44598fb8fb0e98edce0abe49219`, GNU grep 3.8 (PCRE positive probe), Python 3.11.2, Dune 3.21.1, ocamlfind 1.9.6, Zarith 1.14; full installed OPAM list present in original logs. Bignums and coqide-server differ appropriately by environment. The absolute Rocq load location is reported. Image and library locks match source values; observed binary and proof hashes are logged, not individually asserted. Distinguish registry manifest digest from local image config ID; neither alone proves publisher authorization, but both plus verified image content fix selected image bytes conditional on registry/runtime trust. A different Stdlib and plugin inventory means an environment-level comparison, not isolated kernel causality. No independently downloaded OCI manifest, signatures, SBOM or package-by-package rebuild claimed. A rebuild of official images is not required merely to replay digest-pinned images.

Official release API (accessed 2026-12-02): [latest](https://api.github.com/repos/rocq-prover/rocq/releases/latest) V9.3.0, published 2026-09-19, non-draft/non-prerelease; [V9.1.1](https://api.github.com/repos/rocq-prover/rocq/releases/tags/V9.1.1) 2026-02-09; [V9.1.0](https://api.github.com/repos/rocq-prover/rocq/releases/tags/V9.1.0) 2025-09-15. D021 is scientifically defensible: primary current stable plus historical patch control; 9.1.0 only for a discriminating question, not an arbitrary full factorial matrix. Independently read previous job 143145382878, run 46788732592: metadata commit recorded, derived 9.1.0 build completed, core/runtime 9.1.0, OCaml 4.14.2, Stdlib 9.0.0, 730 artifacts, final marker at 01:51:03 UTC. Not a locked reusable image; not final CP08 confinement evidence. No repetition justified. Retained recipe pins base digest, metadata Git commit, source checksum literals and selected package constraints; inherited pins/dependencies and environment mean exact rebuild equivalence is unproved. Keep historical cell optional and blocked for research use until its own reviewed lock if ever needed.

## 4. Checking infrastructure and neutral counterexamples

Reviewed preflight.sh, smoke.sh, images.tsv, environment-locks.tsv, Smoke.v, Dockerfile.9.1.0, build-9.1.0.sh, README and workflow. Strengths: exact required image ID/platform, digest syntax, pull by digest, no runtime pull, duplicate row count, staged explicit public inputs, strict shell mode, compilation exit guard, fresh temporary work directory, required proof file, one exact closed-assumptions line, library digest and count validation, kernel check before final marker. Workflow uses a commit-pinned checkout, read-only contents permission, no persisted checkout credentials, fixed two-cell matrix, no public research fixture or upload step. No ordinary reproducible false PASS in observed locked smoke identified. Scope is one fixed theorem, not general proof-assumption soundness, oracle completeness or adversarial subject execution.

M01: Some nested producers' exit codes are not independently propagated. In preflight.sh, `mapfile -t entries < <(awk ...)` checks mapfile and count rather than awk exit; `test "$(docker image inspect ...)" = ...` checks test rather than producer exit. Analogous nested calls in smoke.sh include id, package version, compiler, grep/count. Most failure cases also cause missing/wrong output and are rejected; a producer that emits expected output then exits unsuccessfully can escape that guard. This is a demonstrated shell-level property, not a claim Docker or Rocq did so in CI.

Local neutral execution (GNU Bash 5.2.37, no subject):
```bash
set -euo pipefail
fail_after_output(){ printf '%s\n' expected; return 7; }
if test "$(fail_after_output)" = expected; then
  echo 'NEGATIVE_CONTROL_1: test accepted output despite producer exit=7'
fi
mapfile -t entries < <(fail_after_output)
if test "${#entries[@]}" = 1; then
  echo 'NEGATIVE_CONTROL_2: mapfile accepted partial stream despite producer exit=7'
fi
```
Actual stdout:
```
NEGATIVE_CONTROL_1: test accepted output despite producer exit=7
NEGATIVE_CONTROL_2: mapfile accepted partial stream despite producer exit=7
```
This isolates language semantics of the actual constructs, not a full runner test. No mocked Rocq result or fabricated test log. Require explicit checked assignments/producer status and representative neutral end-to-end negatives (wrong lock, wrong version/identity, nonzero producer with plausible output, missing/incorrect proof, failed check, isolation violation) before claiming robust fail-closed behavior. Do not reuse subject fixtures or implement E2 oracle to test these.

## 5. Isolation, resource policy and TCB

Declared Docker flags: linux/amd64, network none, cap-drop ALL, no-new-privileges, pids-limit 256, memory 4g, cpus 2, readonly explicit staging bind, ephemeral container. Actual both jobs observed UID/GID 1000:1000, effective capabilities zero, NoNewPrivs=1, read-only /sres mount and loopback-only interfaces via /proc checks. This supports confinement of the neutral smoke, not a formal guarantee against container escape, hostile kernel, hidden channels or arbitrary subject code. The container root filesystem is writable; work uses a fresh temp dir, default image user is checked after entry rather than explicitly selected. Mount check identifies a readonly mount, not a full host-mount inventory. Network interfaces are not a test of every socket/egress path. Docker flags set limits but smoke does not independently inspect effective cgroups, swap, disk/output limits or local wall clock. The CI job timeout is 45 min and covers provisioning; no local timeout enforced by preflight.sh. No total CPU-time budget follows from --cpus. Public workflow deliberately has no subject execution.

TCB includes GitHub runner/action/service, registry, Docker daemon/runtime and host kernel, image and its OPAM configuration, shell/utilities, Rocq launcher/kernel/compiler/checker, Stdlib/plugins, checkout and SRES smoke source. Ubuntu runner label is moving; runner version observed 2.338.2. Image identity does not pin the host kernel, Docker or hardware; define acceptable host equivalence and log relevant executor versions. opam env is evaluated as trusted image output. For restricted work approve an actual least-privilege executor, pin/read back exact image/commands and load environment, keep credentials and custody write capability outside subject namespace, define mount/write/egress policy, verify effective constraints and controlled evidence transfer with neutral inputs. No requirement for a full general-purpose sandbox proof; scope the threat model and residual risks. Public preflight must never become a restricted runner by adding sensitive inputs.

## 6. Custody (public-safe findings only)

Independently fetched repository visibility and active permissions, read custody policy and neutral object both at current branch and pinned revision; byte strings and Git blob identities agree. Private visibility and same-principal neutral read therefore confirmed. The reviewer did not modify private evidence, read unrelated records, or publish private names, paths, hashes, IDs, contents or settings payloads. No evidence of actual restricted-data exposure. Observed current account does not provide a separate read-only reviewer role; least-privilege separation and protected history are not established, consistent with the already-public CP10 caveats. History protection/configuration API access was denied or unavailable; no evidence of an effective alternate immutable anchor. Inspected default tree has no workflows and Actions run listing reports no runs; this does not establish repository-wide settings, sharing, collaborator/app restrictions, Pages, integrations or retention. Administration settings were not available through the connector. No independent backup, recovery drill, retention approval, MFA or access audit evidence. A private store and Git hashes alone do not prevent authorized overwrites or deletion. D022 architecture approval is not custody verification.

Owner action: provide separately scoped executor write and reviewer read principals (or explicit owner-approved equivalent independently witnessed append-only custody), verify their access on neutral objects, protection/immutability and independently witnessed manifests, approve host, disclosure, retention, encrypted backup/recovery, and check sharing/CI/integration settings. If native protection is unavailable use another owner-approved protected store/independent immutable anchor; never make the store public to get protection. Record detailed configuration only in authorized custody. No restricted ingestion before resolution. An explicit material exception would require owner governance, not self-certification; same-account access cannot be represented as distinct roles.

## 7. Findings register and remediation

Severity assesses E1 gate impact; CRITICAL here denotes a mandatory custody gate failure, not a confirmed exploit or data leak.

| ID | Severity | Type / evidence | Required response |
|---|---|---|---|
| E1-RV-C01 | CRITICAL | Mandatory custody incomplete; same-principal access, no demonstrated protected retention; administrative settings, independent access and backup approval unverified | Owner/custodian establishes and documents effective separation, integrity, retention/recovery and sharing controls; independent reviewer verifies neutral access and protected history |
| E1-RV-M01 | MAJOR | Observed Bash exit-propagation counterexamples; no full negative runner suite | Repair in a separate implementation revision; prove or exercise fail-closed checks with neutral negatives and both required locked cells |
| E1-RV-M02 | MAJOR | Public smoke confinement observed; restricted execution and transfer boundary not provisioned/verified | Specify, approve and exercise actual isolated executor and trusted transfer using non-sensitive neutral material; record TCB and host equivalence |
| E1-RV-M03 | MAJOR | Public CPU/memory/PID flags and CI timeout documented; effective limits and justified restricted-run resource/stopping policy absent | Define approved bounded run and aggregate budgets, wall time, output/disk and relevant cgroup/swap constraints; verify effective limits; E2 may refine per-cell allocation but E1 needs an operational envelope |
| E1-RV-N01 | MINOR | Lock manifest covers regular .vo/.cmxs only; binary hashes/package list reported, no complete artifact or load-path policy; OCI publisher trust conditional | Retain package/host manifests and independently reviewed provenance/retrieval contingency; document symlink/plugin/load-path scope; pin actual trusted artifacts for restricted execution. A full source rebuild/signature requirement is not imposed by this review |
| E1-RV-N02 | MINOR | README and custody proposal leading status and historical instructions contain superseded statements; newer CPs disambiguate | Add clear current status and distinguish required locked mode from optional discovery/historical candidates; preserve history |

Scientific methodology: D019 static scope preserved; D020 package separation and pre-score freeze respected in inspected diff/workflow; D021 optional 9.1.0 justified; D022 explicitly incomplete. Nothing in the observed public records establishes a Rocq Skills defect experimentally. Public CI success cannot imply completeness of future oracle, causal kernel differences, confidentiality or E1 gate closure. Prior failed CP07 run remains excluded; no new historical build, calibration or experiments.

## 8. Verdict

**BLOCKED** (mandatory external custody/configuration and restricted execution prerequisites not satisfied; infrastructure revision also required). Public smoke results remain valid within their actual scope. No critical exposure established. Do not advance E2 or merge. Next: owner resolves custody and executor authorization; separate E1 remediation agent addresses C01/M01–M03 with neutral evidence, then new independent review of resulting exact SHA; owner decides. This reviewer makes no infrastructure changes. Public document and checkpoint contain only disclosure-safe findings.
