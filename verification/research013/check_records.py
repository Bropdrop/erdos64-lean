#!/usr/bin/env python3
"""Verify that the archived reports match one another and the active proof sources."""
import hashlib
import json
import subprocess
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
    expect(len([r for r in rows if '_private.' in r[2]]) == 1172, "private declarations")
    expect(all(c["exit_code"] == 0 for c in record["commands"]), "recorded exit codes")
    for target, stem in [("abelian", "comparator"), ("affine", "affine-comparator"),
                         ("contraction", "contraction-comparator"), ("paths", "paths-comparator"),
                         ("residual", "residual-comparator"), ("transfer", "transfer-comparator"),
                         ("pentagon", "pentagon-comparator"), ("route", "route-comparator"),
                         ("parity", "parity-comparator"), ("descent", "descent-comparator")]:
        comp = read(stem + "-result.json")
        expect(comp["source_hashes"] == report["source_hashes"], stem)
        expect(comp["sandbox_enabled"] and comp["passed"] and comp["exit_code"] == 0, stem)
        expect(not comp["sources_changed_during_check"] and not comp["definition_names"], stem)
        expected = {"abelian": ["Erdos64.K4Cover.exists_short_cycle_of_abelian"],
                    "affine": ["Erdos64.K4Cover.exists_short_cycle_of_affine"],
                    "contraction": ["Erdos64.contraction_invariants"],
                    "paths": ["Erdos64.path_invariants", "Erdos64.Separator.complete_connected"],
                    "residual": ["Erdos64.AdmissibleMatching.ordinary_capture",
                                 "Erdos64.AdmissibleMatching.escape_of_not_joint",
                                 "Erdos64.cubic_residual",
                                 "Erdos64.two_terminal_residual",
                                 "Erdos64.AdmissibleMatching.even_after_deletion"],
                    "transfer": ["Erdos64.TurnExpansion.exists_isCycle",
                                 "Erdos64.DetourExpansion.exists_isCycle",
                                 "Erdos64.triangle_transfer",
                                 "Erdos64.triangle_reduction",
                                 "Erdos64.triangle_terminal_path"],
                    "pentagon": ["Erdos64.PentagonSystem.linked", "Erdos64.pentagon_cover",
                                 "Erdos64.pentagon_terminal_path"],
                    "route": ["Erdos64.RouteRing.realize", "Erdos64.RouteRing.target",
                              "Erdos64.RouteRing.force", "Erdos64.RouteRing.terminal"],
                    "parity": ["Erdos64.parity_selection", "Erdos64.parity_reduction",
                               "Erdos64.parity_terminal_path"],
                    "descent": ["Erdos64.dyadic_subset", "Erdos64.full_residues",
                                "Erdos64.half_residue", "Erdos64.DetourRing.choose_arcs",
                                "Erdos64.DetourRing.descend", "Erdos64.DetourRing.three",
                                "Erdos64.DetourRing.raise_power", "Erdos64.DetourRing.three_or_double",
                                "Erdos64.DetourRing.force"]}[target]
        expect(comp["theorem_names"] == expected, stem)
        expect(set(comp["permitted_axioms"]) == allowed, stem)
        hashes(HERE, {stem + ".log": comp["log_sha256"]})
        log = (HERE / (stem + ".log")).read_text()
        for kernel in ("Lean default", "nanoda", "con-ron"):
            expect(kernel + " kernel accepts the solution" in log, (stem, kernel))
    audit_log = (HERE / "axiom-audit.log").read_text()
    for name in read("descent-comparator-result.json")["theorem_names"]:
        expect(f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" in audit_log, name)
    packet = read("boundary005.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and packet["full"] and len(packet["commands"]) == 10, "packet 005")
    for cmd in packet["commands"]:
        expect(cmd["exit_code"] == 0, cmd["argv"])
    expect(read("replay004.json")["passed"] and read("preservation.log")["passed"], "packet 004")
    packet = read("boundary006.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and packet["rebuild"] and len(packet["commands"]) == 5, "packet 006")
    for cmd in packet["commands"]:
        expect(cmd["exit_code"] == 0, cmd["argv"])
    packet = read("boundary007.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and packet["full"] and len(packet["commands"]) == 4, "packet 007")
    for cmd in packet["commands"]:
        expect(cmd["exit_code"] == 0, cmd["argv"])
    for cap, command in [(40, packet["commands"][2]), (44, packet["commands"][3])]:
        cert = json.loads((ROOT / f"research/boundary007/finite/cap{cap}.json").read_text())
        expect(set(cert["roots"]) == {"1", "2"}, cap)
        for r in cert["roots"].values():
            expect(r["checked"] in command["log"].splitlines(), r["checked"])
    packet = read("boundary008.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"], "packet 008")
    expect([row["argv"] for row in packet["commands"]] ==
           [["python3", "research/boundary008/" + script] for script in
            ("controls/verify.py", "capture_example/verify.py", "layers/check.py")], "008 scripts")
    for cmd in packet["commands"]:
        expect(cmd["exit_code"] == 0, cmd["argv"])
    packet = read("boundary010.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "packet 010")
    names = ("patch/check", "shell/mixed", "patch/singleton", "patch/pair",
             "shell/hub", "hexagon/check", "shell/local", "shell/switches")
    expected_checks = [["python3", f"research/boundary010/{name}.py"] for name in names]
    expect([c["argv"] for c in packet["commands"]] == expected_checks, "010 inventory")
    for cmd in packet["commands"]:
        run = subprocess.run(cmd["argv"], check=True, cwd=ROOT, text=True, stdout=subprocess.PIPE)
        expect(run.stdout == cmd["log"] and cmd["exit_code"] == 0, cmd["argv"])
    packet = read("boundary011.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "packet 011")
    names = ("trees/joint", "irreducible", "orientations", "twelve",
             "reroute/check", "reroute/swaps", "reroute/high")
    expected_checks = [["python3", f"research/boundary011/{name}.py"] for name in names]
    expect([c["argv"] for c in packet["commands"]] == expected_checks, "011 inventory")
    for cmd in packet["commands"]:
        run = subprocess.run(cmd["argv"], check=True, cwd=ROOT, text=True, stdout=subprocess.PIPE)
        expect(run.stdout == cmd["log"] and cmd["exit_code"] == 0, cmd["argv"])
    packet = read("boundary012.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "packet 012")
    names = ("contacts/check", "block/check", "bridges/lines")
    expected_checks = [["python3", f"research/boundary012/{name}.py"] for name in names]
    expect([c["argv"] for c in packet["commands"]] == expected_checks, "012 inventory")
    for cmd in packet["commands"]:
        run = subprocess.run(cmd["argv"], check=True, cwd=ROOT, text=True, stdout=subprocess.PIPE)
        expect(run.stdout == cmd["log"] and cmd["exit_code"] == 0, cmd["argv"])
    expect(len(record["commands"]) == 21, "command count")
    run = subprocess.run(["python3", "verification/research009/check_quotients.py"],
                         cwd=ROOT, check=True, stdout=subprocess.PIPE)
    expect(run.stdout == (HERE / "quotients.log").read_bytes(), "direct quotient enumeration")
    expect(len(report["source_hashes"]) == 135, "shared Lean inputs")
    expect(len(report["proof_modules"]) == 99 and len(rows) == 2476, "final scope")
    print(f"Checked records for {len(rows)} declarations, ten comparisons and packets 004–008 and 010–012.")


if __name__ == "__main__":
    main()
