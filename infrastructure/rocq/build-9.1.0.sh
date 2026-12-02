#!/usr/bin/env bash
# Network is used ONLY for toolchain provisioning; the later smoke run is offline.
set -euo pipefail
export LC_ALL=C OPAMYES=1 OPAMJOBS=4
test "$(id -u)" -ne 0
eval "$(opam env)"
snapshot=aecd55c53227a58c5eb0eaa984b4976c23c8ac60
repo=$(mktemp -d)
trap 'rm -rf "$repo"' EXIT
git -C "$repo" init -q
git -C "$repo" remote add origin https://github.com/ocaml/opam-repository.git
git -C "$repo" fetch --depth 1 origin "$snapshot"
git -C "$repo" checkout --detach -q FETCH_HEAD
test "$(git -C "$repo" rev-parse HEAD)" = "$snapshot"
echo "OPAM_REPOSITORY_COMMIT=$snapshot"
# Confirm the independently inspected official metadata binds the exact release source.
for package in rocq-runtime rocq-core; do
  grep -Fq 'sha256=b236dc44f92e1eeca6877c7ee188a90c2303497fe7beb99df711ed5a7ce0d824' "$repo/packages/$package/$package.9.1.0/opam"
done
grep -Fq 'sha512=97faa80d63a398c2c6872e043d65b1b907bb01ec3ea42f35cf757b3457b8fa2b64475d1577000ce2dea2c3f93e59e36cc5af9864adacf47f92db96ecbe307a45' "$repo/packages/rocq-stdlib/rocq-stdlib.9.0.0/opam"
opam repository add sres-snapshot "$repo" --rank=1 --yes
opam repository set-repos sres-snapshot --yes
# These optional packages are not required for the neutral probe and can constrain the downgrade.
opam remove --yes coqide-server rocq-bignums
# Base image pins runtime/core to 9.1.1. Remove only these inherited pins without solver actions.
opam pin list
opam pin remove --no-action --yes rocq-runtime rocq-core
opam pin list
# Same OCaml and Stdlib release as the validated 9.1.1 baseline; exact Rocq core/runtime.
opam install --yes --jobs=4 rocq-runtime.9.1.0 rocq-core.9.1.0 rocq-stdlib.9.0.0 dune.3.21.1 ocamlfind.1.9.6 zarith.1.14
# Ensure the library was compiled against the historical kernel.
opam reinstall --yes --jobs=4 rocq-stdlib.9.0.0
eval "$(opam env)"
test "$(rocq c --print-version | awk 'NR==1{print $1}')" = 9.1.0
test "$(ocamlc -version)" = 4.14.2
opam list --installed --columns=name,version --color=never
# Retain the exact metadata snapshot identity in logs; do not leave a mutable repository enabled.
opam repository remove sres-snapshot --yes
echo 'HISTORICAL_BUILD_COMPLETE'
