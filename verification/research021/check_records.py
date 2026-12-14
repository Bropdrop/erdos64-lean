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
    expect(len([r for r in rows if '_private.' in r[2]]) == 1239, "private declarations")
    expect(all(c["exit_code"] == 0 for c in record["commands"]), "recorded exit codes")
    for target, stem in [("abelian", "comparator"), ("affine", "affine-comparator"),
                         ("contraction", "contraction-comparator"), ("paths", "paths-comparator"),
                         ("residual", "residual-comparator"), ("transfer", "transfer-comparator"),
                         ("pentagon", "pentagon-comparator"), ("route", "route-comparator"),
                         ("parity", "parity-comparator"), ("descent", "descent-comparator"),
                         ("contact", "contact-comparator"), ("turn", "turn-comparator"),
                         ("barrier", "barrier-comparator")]:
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
                                "Erdos64.DetourRing.force"],
                    "contact": ["Erdos64.contact_star_path", "Erdos64.contact_split_paths",
                                "Erdos64.triangle_contact_pair", "Erdos64.triangle_contact_at"],
                    "turn": ["Erdos64.pentagon_turn_counts", "Erdos64.pentagon_turn_cycle"],
                    "barrier": ["Erdos64.exterior_barrier", "Erdos64.exterior_packing"]}[target]
        expect(comp["theorem_names"] == expected, stem)
        expect(set(comp["permitted_axioms"]) == allowed, stem)
        hashes(HERE, {stem + ".log": comp["log_sha256"]})
        log = (HERE / (stem + ".log")).read_text()
        for kernel in ("Lean default", "nanoda", "con-ron"):
            expect(kernel + " kernel accepts the solution" in log, (stem, kernel))
    audit_log = (HERE / "axiom-audit.log").read_text()
    for name in read("barrier-comparator-result.json")["theorem_names"]:
        expect(f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" in audit_log, name)
    packet = read("boundary017.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "packet 017")
    expect(len(packet["commands"]) == 7 and
           packet["commands"][-1]["argv"] == ["python3", "research/boundary017/cuts/check.py"] and
           all(c["exit_code"] == 0 for c in packet["commands"]), "017 deficit bound")
    expect(read("replay004.json")["passed"] and read("preservation.log")["passed"], "packet 004")
    packet = read("boundary020.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "packet 020")
    names = ("control/check.py", "four/check.py", "four/small.py", "four/words.py", "four/seventeen.py")
    checks = [["python3", "research/boundary020/" + name] for name in names]
    expect([c["argv"] for c in packet["commands"]] == checks, "020 inventory")
    expect(all(c["exit_code"] == 0 for c in packet["commands"]), "020 exits")
    cases = [line.split() for line in packet["commands"][3]["log"].splitlines()]
    expect([(int(r[1]), int(r[3])) for r in cases] ==
           [(n, d) for n in range(6, 17) for d in range(3, n//2 + 1)], "word inventory")
    expect(sum(int(r[5]) for r in cases) == 439900, "normalized words")
    expect(sum(int(r[7]) for r in cases) == 438998, "alternating words")
    packet = read("boundary021.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "packet 021")
    names = ("words/check.py", "returns/check.py", "surround/tree.py", "exterior/check.py",
             "reduce/check.py", "reduce/adjacent.py")
    checks = [["python3", "research/boundary021/" + name] +
              (["--regenerate"] if name.startswith("reduce/") else []) for name in names]
    expect([c["argv"] for c in packet["commands"]] == checks, "021 inventory")
    expect(all(c["exit_code"] == 0 for c in packet["commands"]), "021 exits")
    cases = [line.split() for line in packet["commands"][0]["log"].splitlines()]
    expect([(int(r[1]), int(r[3])) for r in cases] == [(17, d) for d in range(3, 9)], "17 inventory")
    expect(sum(int(r[5]) for r in cases) == 1446478, "17 words")
    expect(sum(int(r[7]) for r in cases) == 1445543, "17 alternating")
    expect((HERE / "five.log").read_text().strip() ==
           "verified 25 simple core cycles, lengths 4h-4 or 8h-8 for every h >= 5", "packet 022")
    expect((HERE / "five-face.log").read_text().strip() ==
           "degrees [(2, 18), (3, 8)] cycles [(10, 8), (12, 4), (14, 3), (18, 8), (20, 5), (26, 1)] "
           "ten-cycles through a-p-q-b 5", "packet 023")
    expect(len(report["source_hashes"]) == 149 and len(report["proof_modules"]) == 104 and
           len(rows) == 2563, "formal inventory")
    print("Verified 13 comparisons, 2563 declarations, source digests and recorded evidence exits.")
    print("This checks archived reports. Run the verification and replay scripts for fresh proofs and searches.")


if __name__ == "__main__":
    main()
