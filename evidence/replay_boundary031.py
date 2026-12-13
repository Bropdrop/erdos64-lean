#!/usr/bin/env python3
"""Replay the three-face paths, simultaneous detours and chain restrictions."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary031"
CHECKS = [
    "segments/check.py", "squares/check.py", "medium/doubles.py",
    "medium/signatures.py", "chains/spans.py", "short/check.py",
    "flexible/check.py", "higher/check.py", "all_e/check.py",
    "doubles/classify.py", "medium/profiles.py", "chains/four.py",
]
HELPERS = {"pieces.py", "all_e/test.cpp", "doubles/scan.cpp", "flexible/rows.py",
           "flexible/triangles.cpp", "higher/squares.cpp", "medium/segments.cpp",
           "medium/signatures.cpp", "segments/check.cpp", "short/circuits.cpp",
           "short/core.cpp", "short/profiles.py", "squares/test.cpp"}


def sources():
    files = [Path(__file__).resolve(), ROOT / "Erdos64/MarkSelection.lean"]
    for folder in (DIR, ROOT / "research/boundary030", ROOT / "research/boundary029",
                   ROOT / "research/boundary028"):
        files += sorted(p for p in folder.rglob("*") if p.suffix in {".cpp", ".py", ".txt"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def run(check):
    source = str((DIR / check).relative_to(ROOT))
    command = ["python3", "-B", source]
    result = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
    print(check, "exit", result.returncode, flush=True)
    if result.returncode:
        print(result.stdout)
    return dict(check=check, argv=command, exit_code=result.returncode, log=result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary031.json")
    args = parser.parse_args()
    if set(CHECKS) | HELPERS != {
            str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.suffix in {".py", ".cpp"}}:
        raise SystemExit("Unexpected packet 031 inventory")
    hashes = sources()
    with ThreadPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(run, CHECKS))
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Three-edge intersections of ten-cycles forming paths on at most three faces, and chain constraints",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
