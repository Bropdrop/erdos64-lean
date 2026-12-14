#!/usr/bin/env python3
"""Check the new replay and unchanged active inputs of the packet 025 archive."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
PREVIOUS = HERE.parent / "research025"


def check(ok, subject):
    if not ok:
        raise ValueError(subject)


def read(path):
    return json.loads(path.read_text())


def hashes(base, entries):
    for name, expected in entries.items():
        check(hashlib.sha256((base / name).read_bytes()).hexdigest() == expected, name)


def main():
    record = read(HERE / "RECORD.json")
    hashes(ROOT, record["sha256"])
    old = read(PREVIOUS / "RECORD.json")
    hashes(PREVIOUS, old["log_and_report_sha256"])
    changed = {"README.md", "research/README.md", "docs/CONTINUATION.md",
               ".github/workflows/ordered.yml"}
    # The old archive retains its exact documentation and CI hashes at
    # its own revision. The new manifest supplies their current hashes.
    check(changed <= record["sha256"].keys(), "documentation and CI coverage")
    hashes(ROOT, {k: v for k, v in old["additional_source_sha256"].items() if k not in changed})
    report = read(PREVIOUS / "result.json")
    hashes(ROOT, report["source_hashes"])
    check(report["passed"] and report["audited_declarations"] == 2665, "audit")
    files = list(PREVIOUS.glob("*comparator-result.json"))
    check(len(files) == 15, "comparison count")
    for file in files:
        run = read(file)
        check(run["passed"] and run["exit_code"] == 0 and run["sandbox_enabled"]
              and run["source_hashes"] == report["source_hashes"], file)
    for packet in ("024", "025", "026"):
        base = HERE if packet == "026" else PREVIOUS
        replay = read(base / ("boundary" + packet + ".json"))
        hashes(ROOT, replay["source_sha256"])
        check(replay["passed"] and not replay["lean_checked"] and
              all(row["exit_code"] == 0 for row in replay["commands"]), packet)
    check([row["argv"] for row in replay["commands"]] ==
          [["python3", "research/boundary026/" + name] for name in
           ("check.py", "squares/check.py", "long/check.py")], "replay inventory")
    main_log, small, large = (row["log"] for row in replay["commands"])
    check("patterns 512" in main_log and "order 7 even patterns 8192 requiring detour 0" in small
          and "eight free switches 131072" in large, "finite checks")
    print("Verified packet 026 digests and exits, packet 025 archive and active proof inputs.")


if __name__ == "__main__":
    main()
