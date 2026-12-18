"""Reproduce the choice of trees from Devine's extracted public certificate.

This is a partial check. With --list-only, only validate the planned rows.
Use upstream replay.py 64 for the complete native check.
"""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys


def choose(rows):
    first = {min((r for r in rows if r[0] == c), key=lambda r: r[3])[4]
             for c in range(35, 64)}
    return {tuple(r[:3]) for r in rows if r[0] <= 34 or r[3] <= 50_000 or r[4] in first}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory", type=Path)
    p.add_argument("--jobs", type=int, default=4)
    p.add_argument("--list-only", action="store_true")
    p.add_argument("--receipts", type=Path, help="record checked rows after a successful replay")
    args = p.parse_args()
    if args.list_only and args.receipts:
        p.error("A plan cannot produce checked receipts")
    root = args.directory.resolve()
    if args.jobs < 1:
        p.error("--jobs must be positive")
    if sha256((root / "replay.py").read_bytes()).hexdigest() != (
            "580939a136456af5219d9860cb30c235f4251b4c2b22ec61ca83356c9918742d"):
        raise ValueError("Expected Devine's pinned driver")
    sys.path.insert(0, str(root))
    import replay
    rows = json.loads((root / "bound64.json").read_text())["roots"]
    selected = choose(rows)
    lines = []
    for cap, name in [(33, "base33"), (64, "bound64")]:
        report = json.loads((root / (name + ".json")).read_text())
        data = report["roots"]
        if [tuple(r[:3]) for r in data] != list(replay.expected(cap)):
            raise ValueError("Unexpected tree list")
        for c, d, s, n, _, k in data:
            if cap == 33 or (c, d, s) in selected:
                lines.append(f"{name} {c} {d} {s} {n} {k}\n")
    digest = sha256("".join(lines).encode()).hexdigest()
    if digest != "c86eb021531891e661ad37d7158c6f596f355ab0fd4a3e0932040689ed788d47":
        raise ValueError("Row identifiers or counts differ from the local replay")
    if args.list_only:
        print("Selection only. No replay.", len(lines), digest)
        return
    base = replay.scan(33)
    normal = [t for t in replay.scan(64) if t.root in selected]
    replay.run_readers(base + normal, args.jobs)
    if args.receipts:
        args.receipts.write_bytes("".join(lines).encode("ascii"))
    print("Partial replay passed.", len(base), len(normal), digest)


if __name__ == "__main__":
    main()
