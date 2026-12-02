#!/usr/bin/env bash
# SRES-owned public environment-only probe. No target code, fixtures or secrets.
set -euo pipefail
export LC_ALL=C
version=${1:?expected Rocq version}
root=$(cd "$(dirname "$0")" && pwd -P)
case "$version" in 9.1.0|9.1.1|9.3.0) ;; *) echo "Unsupported matrix version" >&2; exit 2;; esac
mapfile -t entries < <(awk -F '\t' -v v="$version" '$1==v {print $0}' "$root/images.tsv")
test "${#entries[@]}" = 1
IFS=$'\t' read -r declared tag locked <<< "${entries[0]}"
test "$declared" = "$version"
if [[ "$locked" == UNRESOLVED ]]; then
  # Discovery only: immediately resolve and use the digest, never use the mutable tag to execute.
  [[ "$tag" =~ ^rocq/rocq-prover:[0-9.]+-ocaml-[0-9.]+-flambda$ ]]
  docker pull --platform linux/amd64 "$tag"
  image=$(docker image inspect --format '{{range .RepoDigests}}{{println .}}{{end}}' "$tag" | awk '/^rocq\/rocq-prover@sha256:[0-9a-f]+$/ {print}')
  echo 'LOCK_STATE=DISCOVERY_ONLY'
else
  image=$locked
  echo 'LOCK_STATE=LOCKED'
fi
[[ "$image" =~ ^rocq/rocq-prover@sha256:[0-9a-f]{64}$ ]]
docker pull --platform linux/amd64 "$image"
printf 'IMAGE_LOCK\t%s\t%s\n' "$version" "$image"
docker image inspect --format 'IMAGE_ID={{.Id}} OS={{.Os}} ARCH={{.Architecture}} DEFAULT_USER={{.Config.User}}' "$image"
# Do not override a root image user: fail inside before any prover command.
# The only host mount is this public SRES-owned smoke directory.
docker run --rm --platform linux/amd64 \
  --network none --cap-drop ALL --security-opt no-new-privileges \
  --pids-limit 256 --memory 4g --cpus 2 \
  --mount "type=bind,src=$root,dst=/sres,readonly" \
  --env "EXPECTED_ROCQ=$version" --env LC_ALL=C \
  --entrypoint bash "$image" /sres/smoke.sh
