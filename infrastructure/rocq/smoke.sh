#!/usr/bin/env bash
set -euo pipefail
export LC_ALL=C
test "$(id -u)" -ne 0 || { echo 'ROOT_EXECUTION_REFUSED' >&2; exit 1; }
printf 'UID=%s GID=%s\n' "$(id -u)" "$(id -g)"
eval "$(opam env)"
for cmd in rocq opam ocamlc bash grep find sha256sum git; do command -v "$cmd"; done
rocq --version
actual=$(rocq c --print-version | awk 'NR==1{print $1}')
test "$actual" = "$EXPECTED_ROCQ"
printf 'ROCQ_VERSION=%s OCAML_VERSION=%s\n' "$actual" "$(ocamlc -version)"
opam --version
opam switch show
opam list --installed --columns=name,version --color=never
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
find "$lib" -type f \\( -name '*.vo' -o -name '*.cmxs' \\) -print0 | sort -z | xargs -0 -r sha256sum > library-files.sha256
test -s library-files.sha256
printf 'LIBRARY_ARTIFACT_COUNT=%s\n' "$(wc -l < library-files.sha256)"
sha256sum library-files.sha256
rocq check -silent -Q . SresSmoke SresSmoke.Smoke
echo "SRES_ENV_SMOKE_PASS version=$actual"
