#!/usr/bin/env python3
"""Replay the circuit and exterior tests, rebuilding both short-return certificates."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary021"
CHECKS = (("words/check.py",), ("returns/check.py",), ("surround/tree.py",),
          ("exterior/check.py",), ("reduce/check.py", "--regenerate"),
          ("reduce/adjacent.py", "--regenerate"))


def sources():
    files = [Path(__file__).resolve(), ROOT / "BarrierChallenge.lean",
             ROOT / "Erdos64/ExteriorBarrier.lean", ROOT / "research/boundary017/cuts/README.md",
             ROOT / "research/boundary020/four/words.py",
             ROOT / "research/boundary020/four/seventeen.py"]
    files += sorted(p for p in DIR.rglob("*") if p.suffix in {".py", ".cpp", ".gz"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary021.json")
    args = parser.parse_args()
    if {check[0] for check in CHECKS} != {str(p.relative_to(DIR)) for p in DIR.rglob("*.py")}:
        raise SystemExit("Checker inventory differs from the packet")
    hashes = sources()
    rows = []
    for name, *opts in CHECKS:
        command = ["python3", str((DIR / name).relative_to(ROOT)), *opts]
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, cwd=ROOT)
        rows.append(dict(argv=command, exit_code=result.returncode, log=result.stdout))
        print(*command, "exit", result.returncode, flush=True)
        if result.returncode:
            print(result.stdout)
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="17-link words, split trees, return costs and two 92-vertex extension tests",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
