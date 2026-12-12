#!/usr/bin/env python3
"""Verify that the archived reports match one another and the active proof sources."""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def expect(test, subject):
    if not test:
        raise ValueError(f"record mismatch for {subject}")


def read(name):
    return json.loads((HERE / name).read_text())


def hashes(base, entries):
    for name, digest in entries.items():
        expect(hashlib.sha256((base / name).read_bytes()).hexdigest() == digest, name)


def main():
    record = read("RECORD.json")
    hashes(HERE, record["log_and_report_sha256"])
    hashes(ROOT, record["additional_source_sha256"])
    report = read("result.json")
    hashes(ROOT, report["source_hashes"])
    expect(report["passed"] and len(report["commands"]) == 4, "Lean run")
    for row in report["commands"]:
        expect(row["exit_code"] == 0, row["label"])
        hashes(HERE, {row["label"] + ".log": row["log_sha256"]})
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    expect(set(report["allowed_axioms"]) == allowed, "foundations")
    rows = [line.split("|") for line in (HERE / "axiom-audit.log").read_text().splitlines()
            if line.startswith("AUDIT_DECL|")]
    expect({r[1] for r in rows} == set(report["proof_modules"]), "owned modules")
    expect(len(rows) == len({r[2] for r in rows}) == report["audited_declarations"], "audit count")
    for _, _, decl, deps in rows:
        expect(set(filter(None, deps.split(","))) <= allowed, decl)
    for target, stem in [("abelian", "comparator"), ("affine", "affine-comparator")]:
        comp = read(stem + "-result.json")
        expect(comp["source_hashes"] == report["source_hashes"], stem)
        expect(comp["sandbox_enabled"] and comp["passed"] and comp["exit_code"] == 0, stem)
        expect(not comp["sources_changed_during_check"] and not comp["definition_names"], stem)
        expect(comp["theorem_names"] == ["Erdos64.K4Cover.exists_short_cycle_of_" + target], stem)
        expect(set(comp["permitted_axioms"]) == allowed, stem)
        hashes(HERE, {stem + ".log": comp["log_sha256"]})
        log = (HERE / (stem + ".log")).read_text()
        for kernel in ("Lean default", "nanoda", "con-ron"):
            expect(kernel + " kernel accepts the solution" in log, (stem, kernel))
    packet = read("boundary005.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and packet["full"] and len(packet["commands"]) == 10, "packet 005")
    for cmd in packet["commands"]:
        expect(cmd["exit_code"] == 0, cmd["argv"])
    expect(read("replay004.json")["passed"] and read("preservation.log")["passed"], "packet 004")
    print(f"Records and active inputs match for {len(rows)} declarations, both targets and packet 005.")


if __name__ == "__main__":
    main()
