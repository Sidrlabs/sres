#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
test "$(id -u)" -ne 0 || { echo 'ROOT_EXECUTION_REFUSED' >&2; exit 1; }
printf 'UID=%s GID=%s\n' "$(id -u)" "$(id -g)"
# Verify effective runtime confinement, not just the docker command line.
test "$(id -u):$(id -g)" = 1000:1000
awk '$1=="CapEff:" && $2 ~ /^0+$/ {ok=1} END {exit !ok}' /proc/self/status
awk '$1=="NoNewPrivs:" && $2=="1" {ok=1} END {exit !ok}' /proc/self/status
awk '$5=="/sres" && ("," $6 ",") ~ /,ro,/ {ok=1} END {exit !ok}' /proc/self/mountinfo
awk -F: 'NR>2 {gsub(/[[:space:]]/,"",$1); if ($1=="lo") lo=1; else bad=1} END {exit (!lo || bad)}' /proc/net/dev
echo 'ISOLATION_CHECK=PASS uid_gid=1000:1000 capeff=0 no_new_privs=1 public_mount=ro loopback_only=1'
opam_env=$(opam env)
eval "$opam_env"
for cmd in rocq opam ocamlc bash grep find sha256sum git; do command -v "$cmd"; done
rocq --version
actual=$(rocq c --print-version | awk 'NR==1{print $1}')
test "$actual" = "$EXPECTED_ROCQ"
printf 'ROCQ_VERSION=%s OCAML_VERSION=%s\n' "$actual" "$(ocamlc -version)"
opam --version
opam switch show
packages=$(opam list --installed --columns=name,version --color=never)
printf '%s\n' "$packages"
package_version() {
  printf '%s\n' "$packages" | awk -v p="$1" '$1==p {print $2; n++} END {if(n!=1) exit 1}'
}
test "$(package_version rocq-core)" = "$actual"
test "$(package_version rocq-runtime)" = "$actual"
if [[ "$actual" != 9.1.0 ]]; then
  row=$(awk -F '\t' -v v="$actual" '$1==v {print; n++} END {if(n!=1) exit 1}' /sres/environment-locks.tsv)
  IFS=
sha256sum "$(command -v rocq)"
rocq c -where
grep --version | sed -n '1p'
printf 'test\n' | grep -P '^test$' >/dev/null
if command -v python3 >/dev/null; then python3 --version; else echo 'OPTIONAL_PYTHON3=UNAVAILABLE'; fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
cp /sres/Smoke.v .
sha256sum Smoke.v
rocq dep -Q . SresSmoke Smoke.v
rocq compile -q -Q . SresSmoke Smoke.v >compile.log 2>&1 || { cat compile.log; exit 1; }
cat compile.log
test -f Smoke.vo
test "$(grep -c '^Closed under the global context$' compile.log)" -eq 1
sha256sum Smoke.vo
# Report aggregate trusted artifact inventory digest, not an authorization of every axiom.
lib=$(opam var lib)
find "$lib" -type f \( -name '*.vo' -o -name '*.cmxs' \) -print0 | sort -z | xargs -0 -r sha256sum > library-files.sha256
test -s library-files.sha256
printf 'LIBRARY_ARTIFACT_COUNT=%s\n' "$(wc -l < library-files.sha256)"
sha256sum library-files.sha256
if [[ "$actual" != 9.1.0 ]]; then
  test "$(wc -l < library-files.sha256 | tr -d '[:space:]')" = "$locked_count"
  printf '%s  library-files.sha256\n' "$locked_hash" | sha256sum --check --strict
  echo 'ENVIRONMENT_LOCK_CHECK=PASS'
else
  echo 'ENVIRONMENT_LOCK_CHECK=HISTORICAL_CANDIDATE_ONLY'
fi
rocq check -silent -Q . SresSmoke SresSmoke.Smoke
echo "SRES_ENV_SMOKE_PASS version=$actual"
\t' read -r locked_version locked_id locked_ocaml locked_stdlib locked_count locked_hash <<< "$row"
  test "$locked_version" = "$actual"
  test "$(ocamlc -version)" = "$locked_ocaml"
  test "$(package_version rocq-stdlib)" = "$locked_stdlib"
  [[ "$locked_count" =~ ^[0-9]+$ && "$locked_hash" =~ ^[0-9a-f]{64}$ ]]
fi
sha256sum "$(command -v rocq)"
rocq c -where
grep --version | sed -n '1p'
printf 'test\n' | grep -P '^test$' >/dev/null
if command -v python3 >/dev/null; then python3 --version; else echo 'OPTIONAL_PYTHON3=UNAVAILABLE'; fi
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cd "$work"
cp /sres/Smoke.v .
sha256sum Smoke.v
rocq dep -Q . SresSmoke Smoke.v
rocq compile -q -Q . SresSmoke Smoke.v >compile.log 2>&1 || { cat compile.log; exit 1; }
cat compile.log
test -f Smoke.vo
test "$(grep -c '^Closed under the global context$' compile.log)" -eq 1
sha256sum Smoke.vo
# Report aggregate trusted artifact inventory digest, not an authorization of every axiom.
lib=$(opam var lib)
find "$lib" -type f \( -name '*.vo' -o -name '*.cmxs' \) -print0 | sort -z | xargs -0 -r sha256sum > library-files.sha256
test -s library-files.sha256
printf 'LIBRARY_ARTIFACT_COUNT=%s\n' "$(wc -l < library-files.sha256)"
sha256sum library-files.sha256
rocq check -silent -Q . SresSmoke SresSmoke.Smoke
echo "SRES_ENV_SMOKE_PASS version=$actual"
