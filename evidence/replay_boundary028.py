#!/usr/bin/env python3
"""Replay the finite calculations for global selection and ten-cycle intersections."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary028"


def sources():
    files = [Path(__file__).resolve(), ROOT / "Erdos64/FaceSelection.lean"]
    for folder in (DIR, ROOT / "research/boundary027", ROOT / "research/boundary023",
                   ROOT / "research/boundary022/general"):
        files += sorted(p for p in folder.rglob("*") if p.suffix in {".md", ".py", ".txt"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary028.json")
    args = parser.parse_args()
    checks = ["weights/check.py", "four/check.py", "theta/check.py",
              "diamond/check.py", "incidence/check.py", "lifts/check.py",
              "triple/check.py", "incidence/segments.py", "multi/check.py"]
    if set(checks) != {str(p.relative_to(DIR)) for p in DIR.rglob("*.py")}:
        raise SystemExit("Unexpected packet 028 inventory")
    hashes = sources()
    rows = []
    for check in checks:
        command = ["python3", str((DIR / check).relative_to(ROOT))]
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, cwd=ROOT)
        rows.append(dict(argv=command, exit_code=result.returncode, log=result.stdout))
        print(*command, "exit", result.returncode, flush=True)
        if result.returncode:
            print(result.stdout)
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Selection inequality and necessity of an exact three-edge intersection",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
