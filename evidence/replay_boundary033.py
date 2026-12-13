#!/usr/bin/env python3
"""Replay the local exit, detour, short circuit and double-link calculations."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary033"
CHECKS = [
    "exits/check.py", "lengths/check.py", "lengths/eight.py", "lengths/seven.py", "lengths/medium.py",
    "short/verify.py", "short/ring.py", "square/verify.py", "doubles/check.py", "doubles/overlap.cpp",
]
HELPERS = {"short/extend.cpp", "short/diagonal.cpp", "short/ring.cpp"}


def sources():
    files = [Path(__file__).resolve(), ROOT / "Erdos64/TerminalIdentity.lean"]
    for folder in (DIR, ROOT / "research/boundary032", ROOT / "research/boundary031", ROOT / "research/boundary030",
                   ROOT / "research/boundary029",
                   ROOT / "research/boundary028"):
        files += sorted(p for p in folder.rglob("*") if p.suffix in {".cpp", ".py", ".txt", ".inc"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def run(check):
    source = str((DIR / check).relative_to(ROOT))
    commands = [["python3", "-B", source]]
    if source.endswith(".cpp"):
        commands = [["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", source, "-o", "{tmp}/check"],
                    ["{tmp}/check"]]
    runs = []
    with tempfile.TemporaryDirectory() as tmp:
        for command in commands:
            argv = [w.replace("{tmp}", tmp) for w in command]
            result = subprocess.run(argv, text=True, stdout=subprocess.PIPE,
                                    stderr=subprocess.STDOUT, cwd=ROOT)
            print(check, command[0], "exit", result.returncode, flush=True)
            runs.append(dict(argv=command, exit_code=result.returncode, log=result.stdout))
            if result.returncode:
                print(result.stdout)
                break
    return dict(check=check, exit_code=result.returncode, runs=runs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary033.json")
    args = parser.parse_args()
    if set(CHECKS) | HELPERS != {
            str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.suffix in {".py", ".cpp", ".inc"}}:
        raise SystemExit("Unexpected packet 033 inventory")
    hashes = sources()
    with ThreadPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(run, CHECKS))
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Exit counts, length sets, short eligible circuits and interactions of doubled links",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
