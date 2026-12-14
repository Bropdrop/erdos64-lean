#!/usr/bin/env python3
"""Replay the grouping, global selection and length proofs."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary030"
CHECKS = [
    "segments/check.py", "merged/blocks.py", "regroup/check.py", "ultimate/check.py",
    "medium/check.py", "short/check.cpp", "short/cross.cpp", "short/iso.py",
    "doubles/check.py", "doubles/rings.py", "higher/check.py", "long/check.py",
    "lengths/check.cpp", "lengths/seven.py", "selection/check.cpp", "selection/control.py",
    "chains/check.py",
]
HELPERS = {"higher/blocksD.py", "doubles/chords.cpp", "merged/links.cpp",
           "segments/check.cpp", "regroup/products.cpp", "ultimate/check.cpp"}


def sources():
    files = [Path(__file__).resolve(), ROOT / "Erdos64/JoinResidues.lean"]
    for folder in (DIR, ROOT / "research/boundary029", ROOT / "research/boundary028"):
        files += sorted(p for p in folder.rglob("*") if p.suffix in {".md", ".cpp", ".py", ".txt"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def run(check):
    source = str((DIR / check).relative_to(ROOT))
    commands = [["python3", "-B", source]]
    if check.endswith(".cpp"):
        commands = [["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                     source, "-o", "{tmp}/check"], ["{tmp}/check"]]
    rows = []
    with tempfile.TemporaryDirectory() as temp:
        for command in commands:
            result = subprocess.run([s.format(tmp=temp) for s in command], text=True,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
            rows.append(dict(check=check, argv=command, exit_code=result.returncode, log=result.stdout))
            print(check, *command, "exit", result.returncode, flush=True)
            if result.returncode:
                print(result.stdout)
                break
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary030.json")
    args = parser.parse_args()
    if set(CHECKS) | HELPERS != {
            str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.suffix in {".py", ".cpp"}}:
        raise SystemExit("Unexpected packet 030 inventory")
    hashes = sources()
    with ThreadPoolExecutor(max_workers=3) as pool:
        batches = list(pool.map(run, CHECKS))
    rows = [row for batch in batches for row in batch]
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Ten-cycle contacts with at most one wide partner per face and further selection constraints",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
