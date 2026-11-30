#!/usr/bin/env python3
"""Replay packet004 in a temporary copy, preserving every archived input byte."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Optional destination for this new replay report.")
    args = parser.parse_args()
    preservation = subprocess.run(
        [sys.executable, str(ROOT / "evidence/verify_preservation.py")],
        check=True, capture_output=True, text=True,
    )
    assert json.loads(preservation.stdout)["passed"]
    with tempfile.TemporaryDirectory(prefix="erdos64-boundary004-") as directory:
        working = Path(directory) / "packet"
        shutil.copytree(ROOT / "research/boundary004", working)
        replay = subprocess.run(
            [sys.executable, str(working / "verify_all.py")],
            cwd=working, capture_output=True, text=True,
        )
        if replay.returncode:
            sys.stdout.write(replay.stdout)
            sys.stderr.write(replay.stderr)
            raise SystemExit(replay.returncode)
        report = json.loads((working / "REPLAY_RESULT.json").read_text())
        assert report["passed"] and report["lean_checked"] is False
        report["execution_note"] = (
            "Executed in a disposable copy. Absolute paths in child output are temporary "
            "execution context; frozen source and historical records were not changed."
        )
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "passed": True,
        "checks": [row["check"] for row in report["checks"]],
        "lean_checked": False,
        "frozen_evidence_unchanged": True,
    }, indent=2))


if __name__ == "__main__":
    main()
