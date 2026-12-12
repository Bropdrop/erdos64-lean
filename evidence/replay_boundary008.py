#!/usr/bin/env python3
"""Replay the finite controls for simultaneous matching witnesses."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "research/boundary008"


def hashes():
    paths = [Path(__file__).resolve(), *PACKET.rglob("*")]
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths) if p.is_file() and "__pycache__" not in p.parts}


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--output", type=Path, default=ROOT / "verification/current/boundary008.json")
    args = ap.parse_args()
    report = dict(passed=False, lean_checked=False, source_sha256=hashes(), commands=[],
                  scope="Two specified graphs and small integer systems. No graph census or proof of the written reductions.")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    try:
        for script in ("controls/verify.py", "capture_example/verify.py", "layers/check.py"):
            cmd = ["python3", str(PACKET.relative_to(ROOT) / script)]
            start = time.monotonic()
            process = subprocess.run(cmd, cwd=ROOT, env=env, text=True,
                                     stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            report["commands"].append(dict(argv=cmd, exit_code=process.returncode,
                seconds=round(time.monotonic()-start, 3), log=process.stdout))
            print(*cmd, "exit", process.returncode, flush=True)
            if process.returncode:
                print(process.stdout[-4000:])
                raise SystemExit(process.returncode)
        if hashes() != report["source_sha256"]:
            raise ValueError("inputs changed during verification")
        report["passed"] = True
    finally:
        args.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
