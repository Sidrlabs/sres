# E1 — environment register (initial candidate)

Date: 2026-12-02. Target: `11cbe8807e6e572530bd56905e65b6861ec47dd3`. No experiments performed.

Official release catalogues checked: https://api.github.com/repos/rocq-prover/rocq/releases/latest (V9.3.0); https://api.github.com/repos/rocq-prover/rocq/releases?per_page=20 ; https://rocq-prover.org/releases . Required releases 9.1.0 (2025-09-15), 9.1.1 (2026-02-09), 9.3.0 (2026-09-19). 9.2.0 (2026-03-27) optional only. Recheck at scored protocol freeze; any change to version population requires recorded disposition. Release existence does not prove image availability.

| Rocq | Image status | SRES runtime status |
|---|---|---|
| 9.1.0 | explicit historical tag candidate; registry digest unresolved | NOT RUN |
| 9.1.1 | known Idris W3 digest, independently recheck | NOT RUN |
| 9.3.0 | official explicit tag candidate; registry digest unresolved | NOT RUN |

Current assistant container inspected with command -v: no rocq/coqc/coqchk/opam/docker/podman; uid 0; Docker Hub DNS resolution failed. Not a suitable executor. SRES GitHub repository is public, with push rights; actual CI permissions and run availability must be verified. Public-neutral smoke probe only. Prior results from Idris/LSM are design references, not SRES execution evidence.

New environment assets: infrastructure/rocq/{images.tsv,preflight.sh,smoke.sh,Smoke.v,README.md}; .github/workflows/rocq-environment.yml. Proposed E1 public toolchain configuration; lock and validate per run. Record SHA, run IDs, job results, exact versions, image IDs and observed digests after CI. No pass or E1 acceptance inferred. Restricted evidence custody remains unresolved; no CS001.2 experiment allowed until that prerequisite and independent review.

## Initial actual SRES CI evidence — 2026-12-02

Run: https://github.com/sidrlab/sres/actions/runs/46787657966 ; tested SHA `2e520251031aa72eeb2cc49403a2ad1eacaffbc1`. Supervisor retrieved job logs; no research target executed. Overall run failed because one matrix cell could not pull its image.

| Rocq | Job | Result | Actual environment |
|---|---|---|---|
| 9.1.0 | 143141709782 | BLOCKED: manifest unknown; job failure | No runtime, no proof test |
| 9.1.1 | 143141709813 | SUCCESS; closed context and smoke pass | OCaml 4.14.2, Stdlib 9.0.0, UID/GID 1000, GNU grep 3.8, Python 3.11.2, amd64; image digest `sha256:9a1e969649a3cc3c6f310d5be5a842e2187384560337c6c0807aba9f8565efba`, image ID `sha256:68c2b82465b98676f9272ce9a90e959e69f455dda0bf0696a03dbe40857b8980` |
| 9.3.0 | 143141709508 | SUCCESS; closed context and smoke pass | OCaml 4.14.2, Stdlib 9.2.0, UID/GID 1000, Python 3.11.2, amd64; observed digest `sha256:97a68f230e785726c3bab4ba17e1d416fdd630de4af4548eb49b08712f29af93`, image ID `sha256:74de0163ab4bfea2cbc0cc1bcf491dd2a68bbb2ab18e828feac9189a64216ab4` |

Historical source build candidate uses official package metadata at https://github.com/ocaml/opam-repository/tree/aecd55c53227a58c5eb0eaa984b4976c23c8ac60/packages ; Rocq source checksum matches official release asset. See infrastructure/rocq/README.md. Choice: match historical pair's Stdlib 9.0.0, not automatically newest Stdlib; record all differences. 9.3.0 now digest-locked. Re-run updated smoke on all cells. No claim of successful 9.1.0 reconstruction, E1 completion or authorized evidence custody until actual checks and review.

## Locked verification snapshot — 2026-12-02

Revised infrastructure SHA `a6752e467a3095cbc4b6f50c3857c2217432c2af`, run https://github.com/sidrlab/sres/actions/runs/46788319904. The intervening run 46788253988 was cancelled as superseded after correcting a shell escaping error in the artifact-inventory command; it is not counted as a verification result.

| Version | Job | Verdict | Actual library artifact count | SHA-256 of sorted library-artifact hash manifest |
|---|---|---|---:|---|
| 9.1.1 | 143144078284 | SUCCESS, LOCKED, Stdlib import/closed proof/kernel check | 756 | `3dc2f470579d9efb430193c00cfde446ea68f642bcb200a0a60abe8a1aee79d9` |
| 9.3.0 | 143144078426 | SUCCESS, LOCKED, Stdlib import/closed proof/kernel check | 1474 | `f18326b08e17fad2792e680ebe2e7fc4b64b3e5d52519e4cdc9cb05c9755a410` |

Both repeated checks match the previously recorded image digests and non-root UID/GID 1000; actual OCaml 4.14.2. The aggregate hashes are environment fingerprints, not a completed axiom-policy allowlist or evidence of full oracle completeness. 9.1.0 job 143144077727 completed with failure. Relevant public log lines:

```
2026-12-02T01:35:00.8617330Z Error response from daemon: manifest for rocq/rocq-prover:9.1.0 not found: manifest unknown: manifest unknown
2026-12-02T01:35:00.8637295Z HISTORICAL_TAG_PULL_FAILED; EXACT_SOURCE_BUILD_CANDIDATE
2026-12-02T01:36:05.2068980Z #7 5.051 OPAM_REPOSITORY_COMMIT=aecd55c53227a58c5eb0eaa984b4976c23c8ac60
```
Requires separate review/lock disposition before research execution.

E1 remains open: historical-version resolution/lock (or reviewed blocked disposition), independent review and authorized nonpublic evidence custody. No target experiments, no E2, no merge. The latest run may subsequently change status; this is the observed checkpoint, not a final claim about that run.

## Historical build correction

Job 143144077727 in run 46788319904 established both absent exact 9.1.0 Docker tags and the inherited 9.1.1 OPAM pins. The pinned metadata checkout and checksum checks succeeded, optional packages were removed, then OPAM exited 5 before compiling: rocq-runtime and rocq-core 9.1.0 unavailable because the installed base pinned them to 9.1.1. This is a provisioning failure, not a Rocq Skills result. The next candidate removes just those pins with `opam pin remove --no-action --yes` inside the disposable derived build, retains exact 9.1.0 package constraints and source checksums, and records pin list before and after. No successful historical build is claimed yet.

## CP06 — version-policy amendment and repeated CI observation

D021 supersedes the full three-version mandate; see VERSION_POLICY.md. In run https://github.com/sidrlab/sres/actions/runs/46788732592 at ad85e838636f7a076980873029d625e0f1f758f4, job 143145382801 (9.1.1) and job 143145382548 (9.3.0) succeeded again, with matching locked library inventory hashes and counts (756, 1474 respectively). Historical job 143145382878 remained in progress at this observation; no final claim. Automatic public CI now checks only the two required environments. 9.1.0 retained as optional; inspect the existing run without repeated provisioning unless justified. Custody and E1 review outstanding.

## CP07 — actual historical outcome and hardening candidate

Live PR #5 head before amendment: dc93d2fe972b5b43620e3a97093d4d60d9c4ee95; accepted predecessor is an ancestor (8 ahead, 0 behind). Run [46788732592](https://github.com/sidrlab/sres/actions/runs/46788732592) at ad85e838636f7a076980873029d625e0f1f758f4 completed SUCCESS; all three jobs passed. Direct log retrieval checked both required image IDs, lock digests, Rocq/core/runtime and Stdlib versions, UID/GID 1000, OCaml 4.14.2, closed proof, library counts/digests and final smoke markers against CP04/CP06. Same-author verification, not independent acceptance.

Historical job 143145382878: exact 9.1.0 tag unavailable, pinned source build completed 01:50:36 UTC; smoke passed 01:51:03 UTC on 2026-12-02. Derived image ID sha256:36e80388b7df173119be678c02781b30e67e496c536293c4bfdeab06f1ffa44e, linux/amd64, UID/GID 1000, OCaml 4.14.2, core/runtime 9.1.0, Stdlib 9.0.0, 730 library files, manifest SHA256 3f93789e3d1d0204890547a2afa16122582b0f5801d0a9ded88966c6f606a845. Dockerfile SHA256 bba167e50523af2b263c66b76a0a8cb1e5f5728aafa098f2616826c8639216db; build script SHA256 bc2a392f36493cae87071cadcd559457efa1eb48e1448d477ba920155dad8ba7. D021 disposition: OPTIONAL, DERIVED_CANDIDATE_ONLY; no additional provisioning; not a reusable immutable image or proof of rebuild equivalence. Earlier failures retained. If scientifically required later, review exact dependency pins (including inherited stdlib pin), build context and durable artifact custody first.

Current-head run [46790218358](https://github.com/sidrlab/sres/actions/runs/46790218358) was in progress at inspection, two required cells only. CP07 changes executable guards and therefore requires its own CI. No CP07 machine PASS claimed. No subject code executed. Custody blocked pending owner authorization and actual access verification.

CP08: immediate post-write readback detected CP07 shell-source corruption from replacement-string escaping (duplicated original suffix at IFS). Corrected before reliance on new CI; superseded CP07 run 46790967491 not counted as validation of corrected candidate. Added bash syntax checks before provisioning. CP06 head run 46790218358 completed both required jobs SUCCESS. CP08 requires its own CI; no amended PASS claimed.

## CP09 — final CP08 machine verification

Run [46791079982](https://github.com/sidrlab/sres/actions/runs/46791079982), tested SHA `d0718e6c57bd63219a6cb3756b3bb6bc13f751f6`, completed SUCCESS. Direct job logs: 9.3.0 job 143153493312 at 01:56:35–01:56:42 UTC; 9.1.1 job 143153493785 at 01:56:54–01:57:02 UTC, 2026-12-02. Both emitted ISOLATION_CHECK=PASS (UID/GID 1000:1000, effective capabilities zero, no-new-privileges, read-only public mount, loopback-only), library-files.sha256: OK, ENVIRONMENT_LOCK_CHECK=PASS, and SRES_ENV_SMOKE_PASS for their exact version. CP07 run 46790967491 both jobs failed; preserved, superseded by CP08 correction. No historical rerun. CP09 changes documentation only; tested executable infrastructure unchanged. Same-author observation, not independent acceptance. D022 owner approval of private storage arrangement recorded; provisioning and actual access not verified.
