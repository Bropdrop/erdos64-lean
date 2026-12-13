#!/usr/bin/env python3
"""Check contact controls, local path alternatives and pentagon turn sums."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research" / "boundary019"
CHECKS = ("control/check.py", "control/high.py", "turn/check.py",
          "many/longer.py", "many/scales.py")
DEPENDENCIES = ("boundary018/control.py",)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources():
    paths = [Path(__file__).resolve(),
             ROOT / "ContactChallenge.lean",
             ROOT / "research/boundary018/README.md",
             ROOT / "research/boundary018/TRIPLES.md",
             ROOT / "research/boundary018/control.py",
             ROOT / "research/boundary017/cuts/README.md",
             ROOT / "research/boundary014/orders/README.md",
             ROOT / "research/boundary011/POLYNOMIAL.md",
             ROOT / "research/boundary004/gadgets/interval_theorem.txt",
             ROOT / "docs/TERMINAL_SELECTION.md"] + sorted(
        p for p in DIR.rglob("*") if p.suffix in {".py", ".md", ".cpp", ".txt"})
    return {str(p.relative_to(ROOT)): digest(p) for p in paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary019.json")
    args = parser.parse_args()
    if set(CHECKS) != {str(p.relative_to(DIR)) for p in DIR.rglob("*.py")}:
        raise SystemExit("Checker inventory differs from the packet")
    hashes = sources()
    rows = []
    for path in [DIR.parent / dep for dep in DEPENDENCIES] + [DIR / name for name in CHECKS]:
        command = ["python3", str(path.relative_to(ROOT))]
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, cwd=ROOT)
        rows.append(dict(argv=command, exit_code=result.returncode, log=result.stdout))
        print(*command, "exit", result.returncode, flush=True)
        if result.returncode:
            print(result.stdout)
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Local extensions of the 59-vertex control, path alternatives and finite turn sums",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
