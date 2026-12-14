#!/usr/bin/env python3
"""Replay the wide-chain, ring, selection and control calculations."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[1]
DIR = ROOT / "research/boundary032"
CHECKS = [
    "mixed/verify.py", "spans/check.py", "control/check.py",
    "parallel/check.py", "rings/check.py", "returns/check.py",
]
HELPERS = {"mixed/more.inc"}


def sources():
    files = [Path(__file__).resolve(), ROOT / "Erdos64/DoubleReturn.lean"]
    for folder in (DIR, ROOT / "research/boundary031", ROOT / "research/boundary030",
                   ROOT / "research/boundary029",
                   ROOT / "research/boundary028"):
        files += sorted(p for p in folder.rglob("*") if p.suffix in {".cpp", ".py", ".txt", ".inc"})
    return {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}


def run(check):
    source = str((DIR / check).relative_to(ROOT))
    command = ["python3", "-B", source]
    if check == "spans/check.py":
        command.append("--independent")
    result = subprocess.run(command, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=ROOT)
    print(check, "exit", result.returncode, flush=True)
    if result.returncode:
        print(result.stdout)
    return dict(check=check, argv=command, exit_code=result.returncode, log=result.stdout)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "verification/boundary032.json")
    args = parser.parse_args()
    if set(CHECKS) | HELPERS != {
            str(p.relative_to(DIR)) for p in DIR.rglob("*") if p.suffix in {".py", ".cpp", ".inc"}}:
        raise SystemExit("Unexpected packet 032 inventory")
    hashes = sources()
    with ThreadPoolExecutor(max_workers=3) as pool:
        rows = list(pool.map(run, CHECKS))
    passed = all(row["exit_code"] == 0 for row in rows) and hashes == sources()
    report = dict(passed=passed, lean_checked=False, graph_classification=False,
                  scope="Restrictions on wide paths, rings, their exterior contacts and selections, and finite cutoff controls",
                  source_sha256=hashes, commands=rows)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    if not passed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
