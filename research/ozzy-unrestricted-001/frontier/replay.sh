#!/usr/bin/env bash
# Run in a checkout with its pinned Lean toolchain and Mathlib available.
set -euo pipefail
cd "$(dirname "$0")"
here="$PWD"
out=$(mktemp -d)
out=$(cd "$out" && pwd)
printf 'Temporary build output %s\n' "$out"
python3 -I ../check_control_theta.py
python3 -I coverage.py
python3 -I overlap.py
(
    cd "$here/../../.."
    lake build ThetaParallel
    lp=$(lake env printenv LEAN_PATH)
    cd "$here/.."
    LEAN_PATH="$lp" lean -o "$out/ControlTheta16.olean" ControlTheta16.lean
    LEAN_PATH="$lp" lean cap34/NoSix.lean
    LEAN_PATH="$out:$lp" lean frontier/Overlap.lean
) | tee "$out/lean.txt"
if grep -q 'sorryAx' "$out/lean.txt"; then
    echo 'unexpected sorryAx in dependency report' >&2
    exit 1
fi
g++ -std=c++17 -O3 -Wall -Wextra -Werror -pedantic ../cap34/audit.cpp -o "$out/audit"
for mode in positive 34 35 36 38 39; do
    timeout 240s "$out/audit" "$mode"
done | tee "$out/fresh.txt"
diff -u counts.txt "$out/fresh.txt"
echo 'All controls and fresh searches passed.'
