#!/bin/sh
# Re-check every CERTIFIED link from the committed logs and recompute samples from scratch; then the side claims.
# A fresh, empty cache directory is used, so nothing cached is read back.
# Usage: sh verify.sh            (single process, roughly 20 minutes on an idle machine; see README for measured times)
set -e
cd "$(dirname "$0")"
export CERT_CACHE="$(mktemp -d)"
run() { echo "== $*"; /usr/bin/time -p nice -n 10 python3 "$@"; }
run exit_condition.py                       # exit condition + ladder bookkeeping (seconds)
run bond_move_certificate.py                # bond-move inequality, full recomputation (no log needed)
run quadrant_lemma_middle.py verify 6       # middle range: log coverage + 6 random blocks from scratch
run quadrant_lemma_endpoints.py verify      # endpoints: log + 2 low ends and 1 high end (rungs -14..37) from scratch
run quadrant_lemma_high_end.py verify       # high end, rungs 38..48: log
run quadrant_lemma_high_end.py spot 48      # high end, rung 48 (smallest a) from scratch
run mk_trajectories.py                      # side claims: Wilson MK trajectories, SU(2) and U(1) (seconds)
run twist_counterexample.py                 # side claim: counterexample to Lemma Y* (under a second)
echo "verify.sh: all checks passed"
# Optional, longer: kill checks (independent 30-digit references, false targets must be rejected)
#   python3 quadrant_lemma_middle.py kill; python3 quadrant_lemma_endpoints.py kill; python3 quadrant_lemma_high_end.py kill
