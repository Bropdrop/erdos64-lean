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
    expect(len([r for r in rows if '_private.' in r[2]]) == 1867, "private declarations")
    expect(all(c["exit_code"] == 0 for c in record["commands"]), "recorded exit codes")
    for target, stem in [("abelian", "comparator"), ("affine", "affine-comparator"),
                         ("contraction", "contraction-comparator"), ("paths", "paths-comparator"),
                         ("residual", "residual-comparator"), ("transfer", "transfer-comparator"),
                         ("pentagon", "pentagon-comparator"), ("route", "route-comparator"),
                         ("parity", "parity-comparator"), ("descent", "descent-comparator"),
                         ("contact", "contact-comparator"), ("turn", "turn-comparator"),
                         ("barrier", "barrier-comparator"), ("fan", "fan-comparator"),
                         ("exit", "exit-comparator"), ("switch", "switch-comparator"),
                         ("selection", "selection-comparator"), ("joins", "joins-comparator"),
                         ("residues", "residues-comparator"), ("marks", "marks-comparator"),
                         ("return", "return-comparator"), ("identity", "identity-comparator"),
                         ("series", "series-comparator"), ("spacing", "spacing-comparator"),
                         ("sumset", "sumset-comparator"), ("chain", "chain-comparator"),
                         ("bridge", "bridge-comparator"),
                         ("crossing", "crossing-comparator"),
                         ("collapse", "collapse-comparator"),
                         ("placement", "placement-comparator"),
                         ("boundary", "boundary-comparator"),
                         ("cap", "cap-comparator"),
                         ("block", "block-comparator"),
                         ("passage", "passage-comparator"),
                         ("circuit", "circuit-comparator"),
                         ("exterior", "exterior-comparator"),
                         ("shifted", "shifted-comparator"),
                         ("minor", "minor-comparator"),
                         ("terminal", "terminal-comparator"),
                         ("links", "links-comparator")]:
        comp = read(stem + "-result.json")
        expect(comp["source_hashes"] == report["source_hashes"], stem)
        expect(comp["sandbox_enabled"] and comp["passed"] and comp["exit_code"] == 0, stem)
        definitions = ["Erdos64.decagon_arc"] if target == "switch" else []
        if target in ("cap", "block", "passage", "shifted"):
            definitions = ["Erdos64.HasDyadicCycle"]
        if target == "links":
            definitions = ["Erdos64.pathCapacity"]
        if target == "terminal":
            definitions = ["Erdos64.HasDyadicCycle", "Erdos64.activeComponents", "Erdos64.pathCapacity"]
        if target == "minor":
            definitions = ["Erdos64.HasDyadicCycle", "Erdos64.minorRoutes"]
        if target == "exterior":
            definitions = ["Erdos64.regionCount", "Erdos64.exteriorBlocked", "Erdos64.exteriorMeets",
                           "Erdos64.exteriorTwo", "Erdos64.exteriorForbidden", "Erdos64.exteriorGraphB"]
        if target == "circuit":
            definitions = ["Erdos64.HasDyadicCycle", "Erdos64.circuitLower",
                           "Erdos64.circuitUpper", "Erdos64.circuitCharge"]
        if target in ("collapse", "boundary"):
            definitions = ["Erdos64.HasDyadicCycle", "Erdos64.degreeDeficit", "Erdos64.OneDeficitBound"]
        if target == "return":
            definitions = ["Erdos64.mark_return"]
        if target == "residues":
            definitions = ["Erdos64.odd_join", "Erdos64.joined_length"]
        if target == "joins":
            definitions = ["Erdos64.odd_join"]
        if target == "selection":
            definitions = ["Erdos64.faceGaps", "Erdos64.faceExcess", "Erdos64.uniqueTurns"]
        expect(not comp["sources_changed_during_check"] and comp["definition_names"] == definitions, stem)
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
                    "barrier": ["Erdos64.exterior_barrier", "Erdos64.exterior_packing"],
                    "fan": ["Erdos64.forced_overlap"],
                    "exit": ["Erdos64.joint_exit"],
                    "selection": ["Erdos64.face_selection", "Erdos64.face_obstruction"],
                    "placement": ["Erdos64.placement_sums", "Erdos64.placement_subset", "Erdos64.placement"],
                    "links": ["Erdos64.link_chain_dist", "Erdos64.link_chain_path",
                              "Erdos64.link_chain_packing", "Erdos64.link_chain_capacity",
                              "Erdos64.link_minor_path", "Erdos64.link_minor_packing",
                              "Erdos64.link_minor_capacity"],
                    "terminal": ["Erdos64.terminal_component_cycle", "Erdos64.terminal_component_dyadic",
                                 "Erdos64.terminal_path_packing", "Erdos64.terminal_many_components"],
                    "minor": ["Erdos64.minor_two", "Erdos64.minor_three",
                              "Erdos64.minor_two_dyadic", "Erdos64.minor_three_dyadic",
                              "Erdos64.minor_routes"],
                    "shifted": ["Erdos64.shifted_recombine", "Erdos64.shifted_conflict",
                                "Erdos64.shifted_dyadic", "Erdos64.shifted_cycles"],
                    "exterior": ["Erdos64.exterior_test", "Erdos64.exterior_crossing",
                                 "Erdos64.exterior_domination", "Erdos64.exterior_single_pair",
                                 "Erdos64.exterior_B", "Erdos64.exterior_B_spectrum",
                                 "Erdos64.exterior_B_safe"],
                    "circuit": ["Erdos64.circuit_reaches", "Erdos64.circuit_costs",
                                "Erdos64.circuit_dyadic", "Erdos64.circuit_cost_ge_three",
                                "Erdos64.circuit_joins"],
                    "passage": ["Erdos64.passage_scale", "Erdos64.passage_scale_dyadic"],
                    "block": ["Erdos64.block_costs", "Erdos64.block_dyadic"],
                    "cap": ["Erdos64.cap_placement", "Erdos64.cap_dyadic"],
                    "boundary": ["Erdos64.boundary_lift", "Erdos64.boundary_deficit", "Erdos64.boundary_edges"],
                    "collapse": ["Erdos64.collapse_contacts"],
                    "crossing": ["Erdos64.two_bridges", "Erdos64.two_bridges_complement",
                                 "Erdos64.contact_tree", "Erdos64.crossing_eight",
                                 "Erdos64.mixed_interval_bound"],
                    "bridge": ["Erdos64.bridge_returns", "Erdos64.bridge_cycles",
                               "Erdos64.bridge_cycle_identity"],
                    "chain": ["Erdos64.interval_chain_cycle", "Erdos64.interval_chain_dyadic",
                              "Erdos64.interval_chain_gaps"],
                    "sumset": ["Erdos64.terminal_sumset_seed", "Erdos64.terminal_sumset",
                               "Erdos64.terminal_sumset_cycles"],
                    "series": ["Erdos64.terminal_series", "Erdos64.terminal_series_cycle"],
                    "spacing": ["Erdos64.dyadic_spacing", "Erdos64.dyadic_spacing_cycle"],
                    "identity": ["Erdos64.terminal_identity"],
                    "return": ["Erdos64.double_return", "Erdos64.decagon_returns"],
                    "marks": ["Erdos64.independent_marks", "Erdos64.three_mark_detours"],
                    "residues": ["Erdos64.odd_joins_residues"],
                    "joins": ["Erdos64.odd_joins_six"],
                    "switch": ["Erdos64.decagon_four", "Erdos64.decagon_eight"]}[target]
        expect(comp["theorem_names"] == expected, stem)
        expect(set(comp["permitted_axioms"]) == allowed, stem)
        hashes(HERE, {stem + ".log": comp["log_sha256"]})
        log = (HERE / (stem + ".log")).read_text()
        for kernel in ("Lean default", "nanoda", "con-ron"):
            expect(kernel + " kernel accepts the solution" in log, (stem, kernel))
    audit_log = (HERE / "axiom-audit.log").read_text()
    expect("'Erdos64.dyadic_spacing' depends on axioms: [propext, Quot.sound]" in audit_log, "spacing")
    for name in read("exterior-comparator-result.json")["theorem_names"]:
        deps = {"Erdos64.exterior_single_pair": {"propext"},
                "Erdos64.exterior_B": {"propext", "Quot.sound"}}.get(name, allowed)
        records = [r for r in rows if r[1] == "Erdos64.ExteriorTest" and r[2] == name]
        expect(len(records) == 1 and set(records[0][3].split(",")) == deps, name)
    for helper in ("circuit_entry", "circuit_order"):
        matches = [r for r in rows if r[1] == "Erdos64.CircuitCosts" and r[2].endswith("." + helper)]
        expect(len(matches) == 1 and set(matches[0][3].split(",")) == allowed, helper)
    for name in (read("links-comparator-result.json")["theorem_names"] +
                 read("terminal-comparator-result.json")["theorem_names"] +
                 read("minor-comparator-result.json")["theorem_names"] +
                 read("shifted-comparator-result.json")["theorem_names"] +
                 read("circuit-comparator-result.json")["theorem_names"] +
                 read("passage-comparator-result.json")["theorem_names"] +
                 read("block-comparator-result.json")["theorem_names"] +
                 read("cap-comparator-result.json")["theorem_names"] +
                 read("boundary-comparator-result.json")["theorem_names"] +
                 read("placement-comparator-result.json")["theorem_names"] +
                 read("collapse-comparator-result.json")["theorem_names"] +
                 read("crossing-comparator-result.json")["theorem_names"] +
                 read("bridge-comparator-result.json")["theorem_names"] +
                 read("chain-comparator-result.json")["theorem_names"] +
                 read("sumset-comparator-result.json")["theorem_names"] +
                 read("series-comparator-result.json")["theorem_names"] +
                 read("spacing-comparator-result.json")["theorem_names"][1:] +
                 read("identity-comparator-result.json")["theorem_names"] +
                 read("return-comparator-result.json")["theorem_names"] +
                 read("marks-comparator-result.json")["theorem_names"] +
                 read("residues-comparator-result.json")["theorem_names"] +
                 read("joins-comparator-result.json")["theorem_names"] +
                 read("exit-comparator-result.json")["theorem_names"] +
                 read("selection-comparator-result.json")["theorem_names"]):
        expect(f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]" in audit_log, name)
    for name in read("switch-comparator-result.json")["theorem_names"]:
        expect(f"'{name}' depends on axioms: [propext, Quot.sound]" in audit_log, name)
    expect(read("replay004.json")["passed"] and read("preservation.log")["passed"], "packet 004")
    expect(len(record["commands"]) == 53, "command count")
    expect((HERE / "four049.log").read_text().strip() ==
           "FOUR.md verified 40 trails across five rooted cases", "four-mark trail table")
    expect(record["commands"][-5]["command"] ==
           "python3 -I research/boundary049/ports/verify_four.py", "four-mark check")
    expect(record["commands"][-5]["input_revision"] == record["baseline"],
           "four-mark source")
    expect((HERE / "six050.log").read_text().splitlines() == [
        "5 marks: 1196 labeled hypergraphs, 22 representatives, 990 masks checked",
        "6 marks: 151660 labeled hypergraphs, 289 representatives, 15606 masks checked"
    ], "six-mark coverage and trails")
    expect(record["commands"][-4]["command"] ==
           "python3 -I research/boundary050/ports/verify.py", "six-mark check")
    expect(record["commands"][-4]["input_revision"] == record["baseline"],
           "six-mark source")
    expect((HERE / "rings050.log").read_text().splitlines() == [
        "40 vertices, 60 edges, six rings", "simple cycles 24473",
        "counts meeting 1 through 6 rings 6 131 1014 5746 17576 0", "squares 16"
    ], "four-link control")
    expect(record["commands"][-3]["command"] ==
           "python3 -I research/boundary050/joins/check_four.py", "four-link command")
    expect(record["commands"][-3]["input_revision"] == record["baseline"],
           "four-link source")
    expect((HERE / "orders051.log").read_text().splitlines() == [
        "Verified 12 two-split, 9 opposite-arc, 10 straddling and 3 other orders."
    ], "orders051.log coverage")
    expect(record["commands"][-2]["command"] ==
           "python3 -I research/boundary051/tree/check_orders.py", "orders051.log command")
    expect(record["commands"][-2]["input_revision"] == record["research_revision"],
           "orders051.log source")
    expect((HERE / "rooted051.log").read_text().splitlines() == [
        "4 marks, root 4, 0 labeled, 0 representatives, 0 masks",
        "4 marks, root 5, 0 labeled, 0 representatives, 0 masks",
        "5 marks, root 4, 26 labeled, 5 representatives, 45 masks",
        "5 marks, root 5, 72 labeled, 5 representatives, 125 masks",
        "6 marks, root 4, 815 labeled, 19 representatives, 171 masks",
        "6 marks, root 5, 3230 labeled, 39 representatives, 975 masks",
        "7 marks, root 4, 91275 labeled, 183 representatives, 1647 masks",
        "7 marks, root 5, 423870 labeled, 675 representatives, 16875 masks",
        "8 marks, root 4, 21696185 labeled, 4803 representatives, 43227 masks",
        "8 marks, root 5, 94337040 labeled, 19603 representatives, 490075 masks"
    ], "rooted051.log coverage")
    expect(record["commands"][-1]["command"] ==
           "python3 -I research/boundary051/cert/verify.py", "rooted051.log command")
    expect(record["commands"][-1]["input_revision"] == record["research_revision"],
           "rooted051.log source")
    replay = read("boundary042.json")
    hashes(ROOT, replay["source_sha256"])
    expect(replay["passed"] and len(replay["commands"]) == 8, "fresh packet 042")
    for cmd in replay["commands"]:
        expect(cmd["exit_code"] == 0 and cmd["passed"], cmd["argv"])
    expect((HERE / "piece043.log").read_text().startswith(
        "order 433, 73 cycles, no power of two\n"), "wheel subdivision")
    finite = read("boundary045.json")
    hashes(ROOT, finite["source_sha256"])
    expect(finite["passed"] and len(finite["commands"]) == 4, "fresh packet 045")
    for cmd in finite["commands"]:
        expect(cmd["exit_code"] == 0 and cmd["passed"], cmd["argv"])
    expect(finite["commands"][0]["log"] ==
           (ROOT / "research/boundary045/average/strict.txt").read_text(), "strict table")
    expect(finite["commands"][3]["log"] in
           (ROOT / "research/boundary045/inflate/README.md").read_text(), "marked wheels")
    fresh = read("boundary046.json")
    hashes(ROOT, fresh["source_sha256"])
    expect(fresh["passed"] and len(fresh["commands"]) == 9, "fresh packet 046")
    for cmd in fresh["commands"]:
        expect(cmd["exit_code"] == 0 and cmd["passed"], cmd["argv"])
    packet_dir = ROOT / "research/boundary046"
    wheel = (packet_dir / "wheel/README.md").read_text().split("```text\n")[1].split("```")[0]
    expect(fresh["commands"][1]["log"] == wheel and len(wheel.splitlines()) == 18, "cubic wheel")
    for idx, path in [(3, "gaps/counts.txt"), (5, "small/counts.txt"),
                      (7, "obstruction/counts.txt"), (8, "obstruction/regions.txt")]:
        expect(fresh["commands"][idx]["log"] == (packet_dir / path).read_text(), path)
    new = read("boundary047.json")
    hashes(ROOT, new["source_sha256"])
    expect(new["passed"] and len(new["commands"]) == 11, "fresh packet 047")
    for cmd in new["commands"]:
        expect(cmd["exit_code"] == 0 and cmd["passed"], cmd["argv"])
    packet_dir = ROOT / "research/boundary047"
    for idx, directory in [(1, "tree"), (3, "surface"), (5, "angles"), (7, "shore")]:
        expect(new["commands"][idx]["log"] == (packet_dir / directory / "counts.txt").read_text(), directory)
    pentagon = (packet_dir / "plane/PENTAGON.md").read_text().split("pentagon.py\n")[1].split("~~~")[0]
    expect(new["commands"][6]["log"] == pentagon, "pentagons")
    for idx, file in enumerate(["plane/README.md", "plane/ADJACENT.md", "surface/SEVEN.md"], 8):
        snippet = (packet_dir / file).read_text().split("~~~python\n")[1].split("~~~")[0]
        expect(new["commands"][idx]["argv"] == ["python3", "-I", "-c", snippet], file)
    prior = HERE.parent / "research035"
    archive = json.loads((prior / "RECORD.json").read_text())
    for k in range(24, 35):
        filename = f"boundary{k:03d}.json"
        hashes(prior, {filename: archive["log_and_report_sha256"][filename]})
        packet = json.loads((prior / filename).read_text())
        hashes(ROOT, packet["source_sha256"])
        expect(packet["passed"], filename)
    expect(len(report["source_hashes"]) == 259 and len(report["proof_modules"]) == 133 and
           len(rows) == 3295, "formal inventory")
    print("Verified 40 comparisons, 3295 declarations, source digests and recorded evidence exits.")
    print("This checks archived reports. Run the verification and replay scripts for fresh proofs and searches.")


if __name__ == "__main__":
    main()
