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
