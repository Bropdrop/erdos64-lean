#!/usr/bin/env python3
"""Check the width-three tables, subdivision profiles and two decagon pivots."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary042"
INPUTS = ["tree/states.txt", "tree/exceptional.txt", "tree/control.txt"]
SOURCES = ["tree/check.cpp", "tree/control.py", "packing/check.py",
           "factor/check.py", "pivot/check.cpp", "pivot/finish.py"]


def hashes():
    paths = [Path(__file__).resolve()] + [DIR / f for f in INPUTS + SOURCES]
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary042.json")
    args = parser.parse_args()
    if set(INPUTS + SOURCES) != {
            str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.suffix in {".py", ".cpp", ".txt"}}:
        raise SystemExit("Unexpected verification inventory")
    before = hashes()
    rows = []

    def run(argv, *, inputs=(), expect=()):
        actual = [item.replace("{tmp}", tmp) for item in argv]
        data = b"".join((DIR / name).read_bytes() for name in inputs)
        proc = subprocess.run(actual, cwd=DIR, input=data, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        output = proc.stdout.decode()
        passed = proc.returncode == 0 and all(item in output for item in expect)
        print(*argv, "exit", proc.returncode, "passed", passed, flush=True)
        rows.append(dict(argv=argv, stdin_files=inputs, exit_code=proc.returncode, log=output, passed=passed))
        if not passed:
            print(output)
        return passed

    with tempfile.TemporaryDirectory() as tmp:
        if run(["g++", "-std=c++20", "-O2", "-Wall", "-Wextra", "-pedantic",
                "tree/check.cpp", "-o", "{tmp}/width"]):
            run(["{tmp}/width"], inputs=INPUTS[:2],
                expect=["states 60\n", "minimum root deficit 3", "states 2155\n",
                        "minimum root deficit 2"])
        run(["python3", "-I", "tree/control.py"], expect=["completion cubic, 3-connected, no 4, 8 or 16"])
        run(["python3", "-I", "packing/check.py"],
            expect=["maximum clean interior order: 9", "strip profiles after 22 joins: 0",
                    "rooted leaf expressions checked explicitly: 100",
                    "chain profile counts: [7, 12, 9, 6, 5, 4, 2, 0]"])
        run(["python3", "-I", "factor/check.py"],
            expect=["Short cases 48 survivors 0", "Single cases 5934", "Long gap cases 123354 survivors 0",
                    "Target words 12 search nodes 1466 survivors 0"])
        if run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "pivot/check.cpp", "-o", "{tmp}/pivot"]):
            run(["{tmp}/pivot"], expect=["64 words, 3030104 nodes, 883840 concrete tests, 64 classified survivors"])
        run(["python3", "-I", "pivot/finish.py"], expect=["Single tests 7420", "Comparison tests 142720",
                                                          "Near checks 30 survivors 0"])
    passed = len(rows) == 8 and all(r["passed"] for r in rows) and before == hashes()
    report = dict(passed=passed, lean_checked=False, full_conjecture=False,
                  scope="Width-three states and control, series-parallel profiles and decagon schedules",
                  cwd=str(DIR.relative_to(ROOT)), source_sha256=before, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
