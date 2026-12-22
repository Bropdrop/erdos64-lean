#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
here=$PWD
out=$(mktemp -d)
out=$(cd "$out" && pwd)
printf 'Lean build output %s\n' "$out"
cd "$here/../../.."
lake build ThetaParallel
lp=$(lake env printenv LEAN_PATH)
cd "$here/.."
python3 -I check_control_theta.py
LEAN_PATH="$lp" lean -o "$out/ControlTheta16.olean" ControlTheta16.lean
LEAN_PATH="$out:$lp" lean packing/Bounds.lean | tee "$out/bounds.txt"
if grep -q 'sorryAx' "$out/bounds.txt"; then
    echo 'unexpected sorryAx' >&2
    exit 1
fi
