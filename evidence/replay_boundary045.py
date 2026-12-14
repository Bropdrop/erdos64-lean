#!/usr/bin/env python3
"""Replay the three local finite checks of packet 045 with exact output checks."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary045"
SOURCES = ["average/check_strict.py", "average/strict.txt", "independent/check.py",
           "inflate/check.cpp", "inflate/rules.h", "inflate/README.md"]
WHEELS = """d=5 reduced=False words=59049 legal=5355 min_balance=0 tight=5355 boundary_patterns=31
d=6 reduced=False words=531441 legal=60217 min_balance=0 tight=72 boundary_patterns=665
d=6 reduced=True words=531441 legal=92734 min_balance=0 tight=102 boundary_patterns=665
"""


def hashes():
    paths = [Path(__file__).resolve()] + [DIR / f for f in SOURCES]
    return {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary045.json")
    args = parser.parse_args()
    before = hashes()
    rows = []
    strict = (DIR / "average/strict.txt").read_text()
    inflate = (DIR / "inflate/README.md").read_text().split("```text\n")[1].split("```")[0]
    if not strict.endswith("29 skeletons. No survivor.\n") or len(inflate.splitlines()) != 8:
        raise SystemExit("Incomplete expected counts")

    def run(argv, expected):
        actual = [arg.replace("{tmp}", tmp) for arg in argv]
        proc = subprocess.run(actual, cwd=DIR, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        passed = proc.returncode == 0 and proc.stdout == expected
        print(*argv, "exit", proc.returncode, "passed", passed, flush=True)
        rows.append(dict(argv=argv, exit_code=proc.returncode, log=proc.stdout, passed=passed))
        if not passed:
            print(proc.stdout)
        return passed

    with tempfile.TemporaryDirectory() as tmp:
        run(["python3", "-I", "average/check_strict.py"], strict)
        run(["python3", "-I", "independent/check.py"], WHEELS)
        if run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                "inflate/check.cpp", "-o", "{tmp}/inflate"], ""):
            run(["{tmp}/inflate"], inflate)

    passed = len(rows) == 4 and all(r["passed"] for r in rows) and before == hashes()
    report = dict(passed=passed, lean_checked=False, full_conjecture=False,
                  scope="Short arm skeletons, planar wheel words and marked wheel certificate",
                  cwd=str(DIR.relative_to(ROOT)), source_sha256=before, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
