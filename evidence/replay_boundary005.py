#!/usr/bin/env python3
"""Replay the new finite evidence. Use --full to generate missing large trees."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import time

ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "research/boundary005"


def hashes():
    paths = [Path(__file__).resolve(), *PACKET.rglob("*")]
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(paths) if p.is_file() and "__pycache__" not in p.parts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", action="store_true",
                        help="check all K4 degrees through 20 and all three cap-64 trees")
    parser.add_argument("--k4-cache", type=Path, help="directory of gzip checkpoints")
    parser.add_argument("--bipartite-checkpoint", type=Path, help="directory of raw packing trees")
    parser.add_argument("--output", type=Path, default=ROOT / "verification/current/boundary005.json")
    args = parser.parse_args()
    report = {"passed": False, "lean_checked": False, "full": args.full,
              "scope": "Finite certificates and regression checks. The coverage proofs require separate mathematical review.",
              "source_sha256": hashes(), "commands": []}
    args.output.parent.mkdir(parents=True, exist_ok=True)

    def run(script, *options):
        cmd = ["python3", str(PACKET.relative_to(ROOT) / script), *map(str, options)]
        env = os.environ.copy()
        env.pop("PYTHONOPTIMIZE", None)
        start = time.monotonic()
        result = subprocess.run(cmd, cwd=ROOT, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True)
        report["commands"].append({"argv": cmd, "exit_code": result.returncode,
                                   "seconds": round(time.monotonic()-start, 3),
                                   "log": result.stdout})
        print(*cmd, "exit", result.returncode, flush=True)
        if result.returncode:
            print(result.stdout[-4000:])
            raise SystemExit(result.returncode)

    try:
        run("generalized_dihedral/check_examples.py")
        run("generalized_dihedral/check_interpolation.py")
        run("general/verify.py")
        run("thirteen/test_checker.py")
        run("thirteen/replay.py")
        run("thirteen/second_check.py")
        run("bipartite/replay36.py")
        run("bipartite/replay.py")
        if args.full:
            k4 = ["--cache", args.k4_cache.resolve()] if args.k4_cache else []
            bp = ["--checkpoint", args.bipartite_checkpoint.resolve()] if args.bipartite_checkpoint else []
            run("thirteen/replay.py", "--through", 20, *k4)
            run("bipartite/replay.py", "--cap", 64, *bp)
        if hashes() != report["source_sha256"]:
            raise SystemExit("Sources changed during the check")
        report["passed"] = True
    finally:
        args.output.write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    main()
