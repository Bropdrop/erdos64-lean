#!/usr/bin/env python3
"""Replay the local finite parts of packet 047 with exact output comparison."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary047"
CHECKS = [("tree/check.cpp", "c++20", 36), ("surface/check.cpp", "c++17", 18),
          ("angles/small.cpp", "c++17", 47)]
EXAMPLES = ["plane/README.md", "plane/ADJACENT.md", "surface/SEVEN.md"]
SOURCES = [src for src, _, _ in CHECKS]
SOURCES += [str(Path(src).with_name("counts.txt")) for src in SOURCES]
SOURCES += ["shore/check.py", "shore/counts.txt"]
SOURCES += EXAMPLES + ["surface/rules.h", "plane/pentagon.py", "plane/PENTAGON.md"]


def hashes():
    paths = [Path(__file__).resolve()] + [DIR / f for f in SOURCES]
    return {str(p.relative_to(ROOT)): sha256(p.read_bytes()).hexdigest() for p in paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary047.json")
    args = parser.parse_args()
    before = hashes()
    rows = []

    def run(argv, expected):
        actual = [arg.replace("{tmp}", tmp) for arg in argv]
        proc = subprocess.run(actual, cwd=DIR, stdin=subprocess.DEVNULL,
                              stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        passed = proc.returncode == 0 and proc.stdout == expected
        print(*argv[:3], "exit", proc.returncode, "passed", passed, flush=True)
        rows.append(dict(argv=argv, exit_code=proc.returncode, log=proc.stdout, passed=passed))
        if not passed:
            print(proc.stdout)
        return passed

    with tempfile.TemporaryDirectory() as tmp:
        for src, standard, size in CHECKS:
            output = (DIR / src).with_name("counts.txt").read_text()
            if len(output.splitlines()) != size:
                raise SystemExit(f"Incomplete expected output for {src}")
            binary = "{tmp}/" + Path(src).parent.name
            if run(["g++", "-std=" + standard, "-O3", "-Wall", "-Wextra", "-pedantic",
                    src, "-o", binary], ""):
                run([binary], output)
        counts = (DIR / "plane/PENTAGON.md").read_text().split("pentagon.py\n")[1].split("~~~")[0]
        if len(counts.splitlines()) != 6 or sum(int(x.split()[-1]) for x in counts.splitlines()) != 1404:
            raise SystemExit("Missing pentagon tests")
        run(["python3", "-I", "plane/pentagon.py"], counts)
        shore = (DIR / "shore/counts.txt").read_text()
        if len(shore.splitlines()) != 4:
            raise SystemExit("Missing shore control")
        run(["python3", "-I", "shore/check.py"], shore)
        for name in EXAMPLES:
            code = (DIR / name).read_text().split("~~~python\n")[1].split("~~~")[0]
            if "assert " not in code:
                raise SystemExit(f"Missing local verification in {name}")
            run(["python3", "-I", "-c", code], "")

    passed = len(rows) == 11 and all(r["passed"] for r in rows) and before == hashes()
    report = dict(passed=passed, lean_checked=False, full_conjecture=False,
                  scope="Two width closures, strict charges, marked wheels, pentagons and local checks",
                  cwd=str(DIR.relative_to(ROOT)), source_sha256=before, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
