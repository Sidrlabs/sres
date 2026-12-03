#!/usr/bin/env bash
# Run only the public E2 corpus, after the unchanged lock and confinement checks.
set -euo pipefail
bash /sres/smoke.sh
test "$EXPECTED_ROCQ" = 9.1.1
eval "$(opam env)"
stage=$(mktemp -d)
trap 'rm -rf "$stage"' EXIT
cp -R /sres/e2 "$stage/e2"
cd "$stage/e2"
echo "SRES_E2_CONTROL=CP18_PLUS_VERSIONED_REVIEW_REGRESSIONS"
sha256sum probe.ml api_91.ml
status=0
python3 run_calibration.py ci-control --version 9.1.1 || status=$?
evidence=.work/ci-control/evidence.json.gz
if [[ -f "$evidence" ]]; then
  sha256sum "$evidence"
  base64 -w 1000 "$evidence" | sed 's/^/SRES_E2_EVIDENCE /'
fi
exit "$status"
