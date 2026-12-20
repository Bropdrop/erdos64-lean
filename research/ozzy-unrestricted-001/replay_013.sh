#!/usr/bin/env bash
# Reproduce checkpoint 013 from any directory. The first argument is an output directory.
set -euo pipefail
out=${1:-$(mktemp -d)}
mkdir -p "$out"
out=$(cd "$out" && pwd)
cd "$(dirname "$0")"
echo "Replay files in $out"
for f in verify636 check_piece_covers check_hubs check_rails; do
    "${CXX:-g++}" -O3 -std=c++17 -Wall -Wextra -pedantic "$f.cpp" -o "$out/$f"
done

python3 -I check_lifts.py --export "$out"
{ head -1 "$out/636.cycles"; head -1 "$out/42612.cycles"; } | diff -u lift_witnesses.txt -
(
    cd "$out"
    sha256sum -c - <<'SUMS'
ef6b7cd51878bbd36ecccbc0cab3dfa5ef3e7ae2c52c5d2e7c19612b441237a1  636.edges
0d41e7e5ae49c0db150ab9b34dda36fafd7a645eea2df1dec1c6de05e0faa02e  42612.edges
SUMS
)
control=../boundary042/tree/control.txt
"$out/verify636" "$control"
"$out/verify636" "$control" --negative
python3 -I verify42612.py "$control"

python3 -I check_abelian.py
python3 -I check_density.py
python3 -I check_eight.py
for n in 1 2 3 4 5 6 7; do
    "$out/check_piece_covers" "$n"
done | tee "$out/pieces.log"
diff -u piece_replay.txt "$out/pieces.log"

"$out/check_hubs"
python3 -I check_chain_k4.py
python3 -I check_cherries.py
python3 -I check_rail_witnesses.py
"$out/check_rails" 9
echo "Checkpoint 013 replay complete"
