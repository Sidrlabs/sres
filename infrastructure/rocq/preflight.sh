#!/usr/bin/env bash
# SRES-owned public environment-only probe. No target code, fixtures or secrets.
set -euo pipefail
export LC_ALL=C
version=${1:?expected Rocq version}
root=$(cd "$(dirname "$0")" && pwd -P)
case "$version" in 9.1.0|9.1.1|9.3.0) ;; *) echo "Unsupported matrix version" >&2; exit 2;; esac
# Syntax-check public probe before any pull/build.
bash -n "$root/smoke.sh"
bash -n "$root/build-9.1.0.sh"
mapfile -t entries < <(awk -F '\t' -v v="$version" '$1==v {print $0}' "$root/images.tsv")
test "${#entries[@]}" = 1
IFS=$'\t' read -r declared tag locked <<< "${entries[0]}"
test "$declared" = "$version"
if [[ "$locked" == UNRESOLVED ]]; then
  # Historical exact-version alias, never latest/major/minor.
  test "$tag" = "rocq/rocq-prover:$version"
  if docker pull --platform linux/amd64 "$tag"; then
    image=$(docker image inspect --format '{{range .RepoDigests}}{{println .}}{{end}}' "$tag" | awk '/^rocq\/rocq-prover@sha256:[0-9a-f]+$/ {print}')
    echo 'LOCK_STATE=DISCOVERY_ONLY'
    [[ "$image" =~ ^rocq/rocq-prover@sha256:[0-9a-f]{64}$ ]]
    docker pull --platform linux/amd64 "$image"
    printf 'IMAGE_LOCK\t%s\t%s\n' "$version" "$image"
  elif [[ "$version" == 9.1.0 ]]; then
    # Preserve the failed pull in the log. Rebuild this exact release, never substitute 9.1.1.
    echo 'HISTORICAL_TAG_PULL_FAILED; EXACT_SOURCE_BUILD_CANDIDATE'
    docker pull --platform linux/amd64 rocq/rocq-prover@sha256:9a1e969649a3cc3c6f310d5be5a842e2187384560337c6c0807aba9f8565efba
    docker build --platform linux/amd64 --pull=false --file "$root/Dockerfile.9.1.0" --tag sres-rocq:9.1.0-candidate "$root"
    image=$(docker image inspect --format '{{.Id}}' sres-rocq:9.1.0-candidate)
    [[ "$image" =~ ^sha256:[0-9a-f]{64}$ ]]
    printf 'DERIVED_IMAGE_ID\t%s\t%s\n' "$version" "$image"
    echo 'LOCK_STATE=DERIVED_CANDIDATE_ONLY'
    sha256sum "$root/Dockerfile.9.1.0" "$root/build-9.1.0.sh"
  else
    echo 'UNRESOLVED_IMAGE' >&2; exit 1
  fi
else
  image=$locked
  echo 'LOCK_STATE=LOCKED'
  [[ "$image" =~ ^rocq/rocq-prover@sha256:[0-9a-f]{64}$ ]]
  docker pull --platform linux/amd64 "$image"
  printf 'IMAGE_LOCK\t%s\t%s\n' "$version" "$image"
fi
docker image inspect --format 'IMAGE_ID={{.Id}} OS={{.Os}} ARCH={{.Architecture}} DEFAULT_USER={{.Config.User}}' "$image"
# Enforce observed platform/image identity for required versions.
test "$(docker image inspect --format '{{.Os}}/{{.Architecture}}' "$image")" = linux/amd64
if [[ "$version" != 9.1.0 ]]; then
  expected_id=$(awk -F '\t' -v v="$version" '$1==v {print $2; n++} END {if(n!=1) exit 1}' "$root/environment-locks.tsv")
  test "$(docker image inspect --format '{{.Id}}' "$image")" = "$expected_id"
fi
# Stage only explicit public inputs, never the checkout or future fixtures.
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
chmod 0755 "$stage"
for f in smoke.sh Smoke.v environment-locks.tsv; do
  cp "$root/$f" "$stage/$f"
  chmod 0644 "$stage/$f"
done
entry=(/sres/smoke.sh)
if [[ ${E2_CONTROL:-0} == 1 ]]; then
  test "$version" = 9.1.1
  oracle="$root/../../case-studies/CS001-rocq-skills/e2"
  mkdir -p "$stage/e2/fixtures"
  for f in probe.ml api_91.ml oracle.py calibration.py regression.py reviewed_sources.json run_calibration.py ci-control.sh; do
    cp "$oracle/$f" "$stage/e2/$f"
  done
  cp "$oracle"/fixtures/*.v "$stage/e2/fixtures/"
  chmod -R a+rX "$stage/e2"
  entry=(/sres/e2/ci-control.sh)
fi
docker run --rm --pull=never --platform linux/amd64 \
  --network none --cap-drop ALL --security-opt no-new-privileges \
  --pids-limit 256 --memory 4g --cpus 2 \
  --mount "type=bind,src=$stage,dst=/sres,readonly" \
  --env "EXPECTED_ROCQ=$version" --env LC_ALL=C \
  --entrypoint bash "$image" "${entry[@]}"
