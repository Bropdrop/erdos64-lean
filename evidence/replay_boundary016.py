#!/usr/bin/env python3
"""Replay the two-terminal search, stationary states, chains and uniform pivots."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research" / "boundary016"
CHECKS = ("finite/check.py", "finite/reference.py", "chain/check.py", "stationary/check.py",
          "uniform/window.py", "uniform/eleven.py")


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources():
    paths = [Path(__file__).resolve(),
             ROOT / "research/boundary014/forest/check.py",
             ROOT / "research/boundary014/forest/README.md",
             ROOT / "research/boundary014/orders/README.md",
             ROOT / "research/boundary014/orders/check.py",
             ROOT / "research/boundary013/README.md",
             ROOT / "research/boundary015/LOCAL.md",
             ROOT / "research/boundary015/DENSITY.md",
             ROOT / "research/boundary015/RETURNS.md",
             ROOT / "research/boundary015/forest/README.md",
             ROOT / "research/boundary015/forest/check.py",
             ROOT / "docs/TERMINAL_SELECTION.md"] + sorted(
        p for p in DIR.rglob("*") if p.suffix in {".py", ".md", ".cpp", ".txt"})
    return {str(p.relative_to(ROOT)): digest(p) for p in paths}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary016.json")
    args = parser.parse_args()
    if set(CHECKS) != {str(p.relative_to(DIR)) for p in DIR.rglob("*.py")}:
        raise SystemExit("Checker inventory differs from the packet")
    hashes = sources()
    rows = []
    for name in CHECKS:
        command = ["python3", str((DIR / name).relative_to(ROOT))]
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, cwd=ROOT)
        rows.append(dict(argv=command, exit_code=result.returncode, log=result.stdout))
        print(*command, "exit", result.returncode, flush=True)
        if result.returncode:
            print(result.stdout)
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Total deficit at most two through 23, chain and stationary states, uniform turns",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
