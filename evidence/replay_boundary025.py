#!/usr/bin/env python3
"""Check the radius-two obstruction, weighted count and simultaneous path tests."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary025"
CHECKS = (("census/run.py",),
          ("charge/verify.py", "research/boundary025/census/cores.txt",
           "research/boundary025/census/extensions.txt"),
          ("surgery/check.py",), ("control/check.py",),
          ("overlap/check.py",), ("overlap/prefix.py",))


def sources():
    files = [Path(__file__).resolve(), ROOT / "ExitChallenge.lean",
             ROOT / "Erdos64/JointExit.lean", ROOT / "research/boundary023/README.md",
             ROOT / "research/boundary022/general/README.md", ROOT / "docs/TERMINAL_SELECTION.md"]
    previous = ROOT / "research/boundary024"
    files += sorted(previous.rglob("*.md"))
    files += [previous / "density/control.txt", ROOT / "evidence/replay_boundary024.py"]
    files += sorted(p for p in DIR.rglob("*") if p.suffix in {".py", ".cpp", ".md", ".txt"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary025.json")
    args = parser.parse_args()
    if ({check[0] for check in CHECKS} | {"adjacent/check.py"}) != {str(p.relative_to(DIR)) for p in DIR.rglob("*.py")}:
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
                  scope="Four-miss cores, neighboring faces, 46 U >= 15 n, star repairs and paired returns",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
