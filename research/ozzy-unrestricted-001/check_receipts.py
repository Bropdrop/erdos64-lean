"""Audit the order-64 receipt census. No search, downloads or upstream code execution."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys


# SHA-256 of the original JSON and its six-field projection in root order.
REPORTS = {
    "base33": (
        "e64553776751f9099e3263a7ce1132e2756801dbdfc46eb8e742bfe0575daff1",
        "4cffd8593cb612a207f8b2ed482e296fd7e317b981999ec0ce084931ff5946b0",
    ),
    "bound64": (
        "52fb3f9d7176b49d587b64043d9b690c35f52ee1f59ac25e85bf01291fbecb3c",
        "a5e403f5059ae7f0481fbe0de09ec02c798709b49dcaebf3af75389dba162dc1",
    ),
}
INITIAL = "c86eb021531891e661ad37d7158c6f596f355ab0fd4a3e0932040689ed788d47"
CENSUS = "cd78a22306104ee9002b4418e4fd6ab2ff6733108445a93e401dd1eb466d232b"
READER = "c7d2dda5928209d180f6b105fee0f4d189523342370d2e4617962a3f20770885"
LOG = "c250c6204821aac8251a247071a5f070e622a3e16a3a146597600ebb2a3f02a2"
ROWS = "6a54e59d74ce75301f6aa1393fad0cc9c1da33bb28d813e5d56cd396c1905ba7"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def pinned(path, digest):
    data = path.read_bytes()
    require(sha256(data).hexdigest() == digest, f"SHA-256 mismatch for {path}")
    return data


def expected(name):
    """Root set from the published short-rim, short-ear and bare-rim rules."""
    omit = {4, 8, 16, 32, 64}
    cap = 33 if name == "base33" else 64
    rims = set(range(23, cap + 1)) - omit
    roots = {(c, d, s) for c in rims for d in (1, 2) if c + d - 1 <= cap
             for s in range(2, c // 2 + 1) if omit.isdisjoint({s + d, c - s + d})}
    if cap == 33:
        roots.update((c, 0, 0) for c in set(range(3, 23)) - omit)
    else:
        roots.update((c, 3, 0) for c in rims if 2 * c <= cap)
    return sorted(roots)


def receipt(name, row):
    c, d, s, n, _, largest = row
    return f"{name} {c} {d} {s} {n} {largest}\n".encode("ascii")


def census(raw, directory):
    lines = raw.splitlines(keepends=True)
    require(len(lines) == 1536, "expected 1,536 receipt lines")
    seen = {name: {} for name in REPORTS}
    counts = []
    for i, line in enumerate(lines):
        name, c, d, s, n, k = line.decode("ascii").split()
        require(name == ("base33" if i < 194 else "bound64"), f"wrong class on line {i+1}")
        key = int(c), int(d), int(s)
        require(key not in seen[name], f"duplicate {name} root {key}")
        seen[name][key] = line
        counts.append(int(n))
    require(sum(counts[:194]) == 51_564_905, "auxiliary total")
    require(sum(counts[194:599]) == 25_758_415, "initial ordinary total")
    require(sum(counts[599:]) == 18_942_969_865, "resumed ordinary total")
    require(sum(counts[194:]) == 18_968_728_280, "ordinary total")
    require(sum(counts) == 19_020_293_185, "overall total")

    reports = {}
    for name, (digest, projection) in REPORTS.items():
        roots = expected(name)
        require(sorted(seen[name]) == roots, f"{name} root set")
        ordered = b"".join(seen[name][root] for root in roots)
        require(sha256(ordered).hexdigest() == projection, f"{name} per-root receipt mismatch")
        if directory:
            report = json.loads(pinned(directory / (name + ".json"), digest))
            rows = report["roots"]
            require([tuple(row[:3]) for row in rows] == roots, f"{name} report roots")
            require(sum(row[3] for row in rows) == report["decisions"], f"{name} report total")
            require(b"".join(receipt(name, row) for row in rows) == ordered, f"{name} report rows")
            reports[name] = rows
    require(sha256(b"".join(lines[:599])).hexdigest() == INITIAL, "initial subset or order")
    require(sha256(raw).hexdigest() == CENSUS, "receipt order or bytes changed")
    return reports


def compare_run(work, ordinary, raw):
    """Rebuild the compact evidence from this particular run, including pass order."""
    rebuilt = bytearray(pinned(work / "receipts.txt", INITIAL))
    pinned(work / "cert/check_bound", READER)
    state = work / "resume64"
    log = pinned(state / "log", LOG).decode("ascii").splitlines()
    require(log[-1] == "All remaining ordinary readers passed", "missing completion marker")
    starts, passes = {}, {}
    restarted = []
    for line in log[:-1]:
        if line.startswith("{"):
            snapshot = json.loads(line)
            require(snapshot["reader"] == READER and snapshot["new"] == len(passes), "status")
            continue
        event, stamp, index, detail = line.split(maxsplit=3)
        i = int(index)
        require(0 <= i < len(ordinary) and i not in passes, f"invalid or repeated index {i}")
        if event == "start":
            require(json.loads(detail) == ordinary[i][:4], f"start row {i}")
            if i in starts:
                restarted.append(i)
            starts[i] = float(stamp)
        else:
            require(event == "passed" and i in starts, f"unexpected event for {i}")
            passes[i] = float(stamp)
    require(restarted == [1042, 1043, 1044, 1045], "restart history")
    require(len(passes) == 937 and starts.keys() == passes.keys(), "incomplete pass log")
    files = sorted(state.glob("row*.json"))
    require([p.name for p in files] == [f"row-{i:04}.json" for i in sorted(passes)], "row files")
    require(sha256(b"".join(p.read_bytes() for p in files)).hexdigest() == ROWS, "row file hash")
    for i, end in passes.items():
        entry = json.loads((state / f"row-{i:04}.json").read_bytes())
        require(entry["index"] == i and entry["passed"] is True and entry["reader"] == READER
                and entry["row"] == ordinary[i] and entry["start"] == starts[i]
                and entry["end"] == end >= starts[i], f"inconsistent receipt for {i}")
        rebuilt.extend(receipt("bound64", entry["row"]))
    require(raw == rebuilt, "receipt census differs from run")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?", default=Path(__file__).with_name("receipts64.txt"))
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--cert", type=Path, help="also compare the two original JSON reports")
    source.add_argument("--work", type=Path, help="also compare this run's reports, reader, log and files")
    args = parser.parse_args()
    raw = args.file.read_bytes()
    reports = census(raw, args.work / "cert" if args.work else args.cert)
    if args.work:
        compare_run(args.work, reports["bound64"], raw)
        print("Original receipts, reader hash, restart log and 937 pass records agree.")
    if reports:
        print("Both original JSON reports agree with all six receipt fields.")
    print("Receipt census only, no tree replay. Auxiliary 194 / 51,564,905 decisions.")
    print("Ordinary 405 + 937 = 1,342 / 18,968,728,280 decisions.")
    print("Combined 1,536 roots / 19,020,293,185 decisions.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, IndexError) as exc:
        sys.exit(f"Receipt check failed. {exc}")
