#!/usr/bin/env python3
"""Replay the five local finite checks of packet 046 with exact output checks."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary046"
CHECKS = ["wheel", "gaps", "small", "obstruction"]
SOURCES = [f"{d}/check.cpp" for d in CHECKS]
SOURCES += ["wheel/rules.h", "gaps/rules.h", "wheel/README.md",
            "obstruction/regions.py", "obstruction/regions.txt"]
SOURCES += [f"{d}/counts.txt" for d in CHECKS[1:]]


def hashes():
    paths = [Path(__file__).resolve()] + [DIR / f for f in SOURCES]
    return {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary046.json")
    args = parser.parse_args()
    before = hashes()
    rows = []
    wheel = (DIR / "wheel/README.md").read_text().split("```text\n")[1].split("```")[0]
    expected = [wheel] + [(DIR / d / "counts.txt").read_text() for d in CHECKS[1:]]
    regions = (DIR / "obstruction/regions.txt").read_text()
    if [len(t.splitlines()) for t in expected] != [18, 20, 7, 13] or not regions:
        raise SystemExit("Incomplete expected counts")
    if not (expected[2].splitlines()[-1].startswith("18 generated ") and
            expected[3].splitlines()[-1].startswith("14 prefixes ")):
        raise SystemExit("Incomplete graph range")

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
        for name, output in zip(CHECKS, expected):
            binary = "{tmp}/" + name
            if run(["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                    name + "/check.cpp", "-o", binary], ""):
                run([binary], output)
        run(["python3", "-I", "obstruction/regions.py"], regions)

    passed = len(rows) == 9 and all(r["passed"] for r in rows) and before == hashes()
    report = dict(passed=passed, lean_checked=False, full_conjecture=False,
                  scope="Two plane wheel payments, cubic and irregular cores, exceptional regions",
                  cwd=str(DIR.relative_to(ROOT)), source_sha256=before, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
