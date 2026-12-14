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
    expect(len([r for r in rows if '_private.' in r[2]]) == 1568, "private declarations")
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
                         ("sumset", "sumset-comparator")]:
        comp = read(stem + "-result.json")
        expect(comp["source_hashes"] == report["source_hashes"], stem)
        expect(comp["sandbox_enabled"] and comp["passed"] and comp["exit_code"] == 0, stem)
        definitions = ["Erdos64.decagon_arc"] if target == "switch" else []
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
    for name in (read("sumset-comparator-result.json")["theorem_names"] +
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
    packet = read("boundary024.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "packet 024")
    names = ("density/check.py", "charge/check.py", "exits/check.py")
    checks = [["python3", "research/boundary024/" + name] for name in names]
    expect([c["argv"] for c in packet["commands"]] == checks, "024 inventory")
    expect(all(c["exit_code"] == 0 for c in packet["commands"]), "024 exits")
    density, charge, exits = (c["log"] for c in packet["commands"])
    expect(density.startswith((ROOT / "research/boundary024/density/counts.txt").read_text()),
           "contact census")
    expect("edges 10 costs 0 0 0 0" in density and "edges 7 costs 0 1 161 788" in density,
           "local obstruction")
    expect("turns with both witnesses 88 missing with 33 and 34 11" in density, "control")
    expect(charge.splitlines() == ["states 396 transitions 8295",
                                  "feasible starts 65 minimum score 0",
                                  "verified 2861 U >= 729 n"], "integer certificate")
    expect("pairs 561 forbidden return lengths 5854" in exits and
           exits.strip().endswith("minimum order 1666"), "extension")
    expect((HERE / "five.log").read_text().strip() ==
           "verified 25 simple core cycles, lengths 4h-4 or 8h-8 for every h >= 5", "packet 022")
    expect((HERE / "five-face.log").read_text().strip() ==
           "degrees [(2, 18), (3, 8)] cycles [(10, 8), (12, 4), (14, 3), (18, 8), (20, 5), (26, 1)] "
           "ten-cycles through a-p-q-b 5", "packet 023")
    new = read("boundary025.json")
    hashes(ROOT, new["source_sha256"])
    expect(new["passed"] and not new["lean_checked"] and not new["graph_classification"], "025")
    names = ("census/run.py", "charge/verify.py", "surgery/check.py",
             "control/check.py", "overlap/check.py", "overlap/prefix.py")
    checks = [["python3", "research/boundary025/" + name] for name in names]
    checks[1].extend(["research/boundary025/census/cores.txt",
                      "research/boundary025/census/extensions.txt"])
    expect([c["argv"] for c in new["commands"]] == checks, "025 inventory")
    expect(all(c["exit_code"] == 0 for c in new["commands"]), "025 exits")
    cores, bounds, star, control, overlap, prefix = (c["log"] for c in new["commands"])
    expect("round 2 cores 66" in cores and "two missing turns at a single center in all 66" in cores,
           "four-miss obstruction")
    expect(bounds.splitlines() == ["states 396 transitions 6485",
                                   "feasible starts 60 minimum score 0",
                                   "tight profiles 22 minimum score 0",
                                   "verified 46 U >= 15 n"], "weighted bound")
    expect("145" in star and "28" in star, "star repairs")
    expect("384" in control, "all two-pair repairs")
    expect("[(10, 17), (11, 70), (12, 85)]" in overlap and "542" in prefix, "paired returns")
    for number, inventory in [
            ("026", ["check.py", "squares/check.py", "long/check.py"]),
            ("027", ["projection/check.py", "pair/check.py", "clusters/check.py",
                     "ports/check.py", "isolated/check.py", "tail/check.py", "rim/check.py"])]:
        packet = read("boundary" + number + ".json")
        hashes(ROOT, packet["source_sha256"])
        expect(packet["passed"] and not packet["lean_checked"] and
               not packet["graph_classification"], number)
        checks = [["python3", f"research/boundary{number}/" + name] for name in inventory]
        expect([c["argv"] for c in packet["commands"]] == checks, number)
        expect(all(c["exit_code"] == 0 for c in packet["commands"]), number)
    projection, pairs, clusters, ports, short, tail, rim = (c["log"] for c in packet["commands"])
    expect("82944" in projection, "four faces")
    expect("27648 without direct witness 2" in clusters, "fans")
    expect("diamond placements 18" in ports and "5: 36864" in ports, "diamond exits")
    expect(len(tail.strip().splitlines()) == 26 and
           "order 34 fixed 3 detour limit 15" in tail, "length sets")
    expect("compatible contacts at edges 1 and 2 0" in rim and
           "no cover" in rim and "tested nonalternating face words 646" in rim and
           "girth-nine local control" in rim, "triple contacts")
    packet = read("boundary028.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "028")
    names = ["weights/check.py", "four/check.py", "theta/check.py", "diamond/check.py",
             "incidence/check.py", "lifts/check.py", "triple/check.py",
             "incidence/segments.py", "multi/check.py"]
    checks = [["python3", "research/boundary028/" + name] for name in names]
    expect([c["argv"] for c in packet["commands"]] == checks, "028 inventory")
    expect(all(c["exit_code"] == 0 for c in packet["commands"]), "028 exits")
    weights, four, theta, diamond, residues, lifts, triple, segments, multi = (
        c["log"] for c in packet["commands"])
    expect("rim masks 24468 rooted triples 1851" in weights, "hub certificate")
    expect("simultaneous completions 0" in four, "four-edge overlap")
    expect("intersecting pairs [(0, 1), (1, 78)]" in theta, "six detours")
    expect(diamond.count("survivors []") == 4 and "survivors [(0, 1)]" in diamond, "small blocks")
    expect("6 positions 54 states, minimum residues 4" in residues, "widths")
    expect(lifts.splitlines() == [
        f"order {m} patterns {n} extra tests {k}"
        for m, n, k in [(5, 2176, 381), (6, 13760, 219), (7, 83200, 0), (8, 567680, 192)]
    ], "short balanced circuits")
    expect("total 23 63 94 117 125 145 0" in triple, "alternating runs")
    expect("order 35 closed sets" in segments and "ten exception counts passed" in segments,
           "chain lengths")
    expect("possible opposite turns 3" in multi and "control 10 vertices 50" in multi,
           "heavy edges")
    packet = read("boundary029.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and packet["lifts_match"] and not packet["lean_checked"] and
           not packet["graph_classification"], "029")
    names = ["lifts/check.cpp", "arithmetic/check.py", "small/check.py", "small/triangle.py",
             "small/square.py", "small/control.py", "five/check.py", "pieces/pairs.py",
             "short/control.py", "six/check.py", "exits/centers.py", "exits/check.py",
             "exits/extensions.py", "mixed/check.cpp", "hubs/check.py"]
    checks = []
    for name in names:
        source = "research/boundary029/" + name
        if name.endswith(".cpp"):
            checks.append((name, ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                                  source, "-o", "{tmp}/check"]))
            checks.append((name, ["{tmp}/check"]))
        else:
            checks.append((name, ["python3", "-B", source]))
    expect([(c["check"], c["argv"]) for c in packet["commands"]] == checks, "029 inventory")
    expect(all(c["exit_code"] == 0 for c in packet["commands"]), "029 exits")
    logs = {c["check"]: c["log"] for c in packet["commands"]}
    expect(logs["lifts/check.cpp"] == (ROOT / "research/boundary029/lifts/counts.txt").read_text(),
           "029 tilings")
    expect("('wide requests', 52)" in logs["five/check.py"] and
           "wide partners at untouched runs 0" in logs["five/check.py"], "five faces")
    expect("simultaneous placements rejected 24" in logs["six/check.py"], "six faces")
    expect("size four 39 excluded switches 7 3" in logs["exits/centers.py"], "switch census")
    expect("C 1 1 1 | 1 10 57 108 18 2 0" in logs["mixed/check.cpp"], "mixed turns")
    packet = read("boundary030.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "030")
    names = [
        "segments/check.py", "merged/blocks.py", "regroup/check.py", "ultimate/check.py",
        "medium/check.py", "short/check.cpp", "short/cross.cpp", "short/iso.py",
        "doubles/check.py", "doubles/rings.py", "higher/check.py", "long/check.py",
        "lengths/check.cpp", "lengths/seven.py", "selection/check.cpp", "selection/control.py",
        "chains/check.py",
    ]
    checks = []
    for name in names:
        source = "research/boundary030/" + name
        if name.endswith(".cpp"):
            checks.append((name, ["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic",
                                  source, "-o", "{tmp}/check"]))
            checks.append((name, ["{tmp}/check"]))
        else:
            checks.append((name, ["python3", "-B", source]))
    expect([(c["check"], c["argv"]) for c in packet["commands"]] == checks, "030 inventory")
    expect(all(c["exit_code"] == 0 for c in packet["commands"]), "030 exits")
    logs = {c["check"]: c["log"] for c in packet["commands"]}
    expect(len(packet["source_sha256"]) == 106, "030 hashes")
    expect("D shapes 119 crossed return sets 507 54" in logs["merged/blocks.py"], "double links")
    expect("D types 119 40-cycle cases 89 remaining 30 raw 300" in logs["higher/check.py"], "D reduction")
    expect("D triangles and squares passed" in logs["regroup/check.py"], "short circuits")
    expect("pairs 9386520 triples 3179480 quadruples 2310880" in logs["ultimate/check.py"], "medium orders")
    expect("last grouping singles 13742 pairs 5982160 triples 16800960" in logs["segments/check.py"],
           "long circuits")
    expect("six-ring geometries 64 cores 26 extensions 0" in logs["chains/check.py"], "ring test")
    expect("intervals 25 vertices checked 200 normalized rate below -1/100" in logs["selection/control.py"],
           "selection control")
    packet = read("boundary031.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "031")
    tests = {
        "segments/check.py": "last grouping singles 16450 pairs 19161500 triples 10649760",
        "squares/check.py": "squares with simultaneous detours 541752",
        "medium/doubles.py": "orders 6-8 pairs 22191490 triples 45718960 quadruples 10929632",
        "medium/signatures.py": "including chordless 7324 two-detour tests passed 4904",
        "chains/spans.py": "crossing placements rejected 28160",
        "short/check.py": "order 4 cores 73515 valid 13 passing 0",
        "flexible/check.py": "No triangle through E and a different type survives.",
        "higher/check.py": "D squares 1 products 22086 5484 detours 60",
        "all_e/check.py": "trials 23863894 full 66560 detours 0",
        "doubles/classify.py": "EE 112858 13384 89565728 24969",
        "medium/profiles.py": "local choices OTBPRSVWXUQ plain 1142 retained 201",
        "chains/four.py": "two-rail tests 10752 residuals 16 survivors 0",
    }
    expect(len(packet["source_sha256"]) == 80, "031 hashes")
    expect([c["check"] for c in packet["commands"]] == list(tests), "031 inventory")
    for c in packet["commands"]:
        name = c["check"]
        expect(c["argv"] == ["python3", "-B", "research/boundary031/" + name], name)
        expect(c["exit_code"] == 0 and tests[name] in c["log"], name)
    packet = read("boundary032.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "032")
    tests = {
        "mixed/verify.py": ["triangle patterns 504 surviving 8", "extra site tests 32 passed",
                            "simultaneous placements rejected 24"],
        "spans/check.py": ["protected circuit rows verified 34"],
        "control/check.py": ["intervals 25 vertices checked 200 normalized rate below -1/100"],
        "parallel/check.py": ["protected exceptions through 49 [3, 4, 5, 6, 7]", "6 3 1500 18 852"],
        "rings/check.py": ["near cases 312 single-endpoint exceptions 6", "far masks checked 48432",
                           "odd return masks checked 2976", "small pairs checked 198 extra detour cases 6"],
        "returns/check.py": ["missed pairs [(11, 2), (23, 4)] bridge placements 16",
                             "four-face bridge, tested hulls [10, 3, 20, 10, 34, 8, 70, 24, 104, 20, 212, 56]"],
    }
    expect(len(packet["source_sha256"]) == 87, "032 hashes")
    expect([c["check"] for c in packet["commands"]] == list(tests), "032 inventory")
    for c in packet["commands"]:
        name = c["check"]
        argv = ["python3", "-B", "research/boundary032/" + name]
        if name == "spans/check.py":
            argv.append("--independent")
        expect(c["argv"] == argv, name)
        expect(c["exit_code"] == 0 and all(t in c["log"] for t in tests[name]), name)
    packet = read("boundary033.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "033 scope")
    tests = {
        "exits/check.py": ["rejected 64", "rejected 32", "protected lengths 16 to 29"],
        "lengths/check.py": ["closed masks 10248", "translations 303162",
                             "translations 423074", "translations 577590"],
        "lengths/eight.py": ["order-eight translations 212349 109475"],
        "lengths/seven.py": ["seven unit joins 588245 first misses 37 second tests 236",
                             "order-seven translations 252710 115799"],
        "lengths/medium.py": ["two detours 155617", "one detour 25761"],
        "short/verify.py": ["three arms 13 14 1044138", "protected four-arm lengths 14 through 59 passed"],
        "short/ring.py": ["ring order 13 initial misses 1444 glued 2888 exterior 275 survivors 0"],
        "square/verify.py": ["three blocks 796 oriented 1292", "order 11 protected 1 rows 40 eligible 25840"],
        "doubles/check.py": ["bridge 2 possible totals [6, 7, 8, 9, 10, 11, 12]", "omitted path increments passed"],
        "doubles/overlap.cpp": ["wide order 13 initial misses 22822 glued 89688 exterior 2377 survivors 0"],
    }
    expect(len(packet["source_sha256"]) == 100, "033 hashes")
    expect([c["check"] for c in packet["commands"]] == list(tests), "033 inventory")
    for c in packet["commands"]:
        name = c["check"]
        source = "research/boundary033/" + name
        commands = [["python3", "-B", source]]
        if name.endswith(".cpp"):
            commands = [["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", source, "-o", "{tmp}/check"],
                        ["{tmp}/check"]]
        expect([r["argv"] for r in c["runs"]] == commands, name)
        expect(c["exit_code"] == 0 and all(r["exit_code"] == 0 for r in c["runs"]), name)
        expect(all(t in c["runs"][-1]["log"] for t in tests[name]), name)
    packet = read("boundary034.json")
    hashes(ROOT, packet["source_sha256"])
    expect(packet["passed"] and not packet["lean_checked"] and
           not packet["graph_classification"], "034 scope")
    tests = {
        "parity/check.cpp": [
            "d shapes eligible search_calls survivors",
            "3 816 297 84708 0",
            "4 3905 315 24244 0",
            "5 13798 254 67667 0",
            "6 42465 277 185605 0",
            "7 116892 336 393930 0",
            "8 295415 442 692545 0",
            "9 697044 570 1165744 0"
        ],
        "parity/peel.cpp": [
            "columns visits at_most_one_high no_high all_rows_three",
            "0 1 1 1 1",
            "1 1 1 1 1",
            "2 2 2 2 1",
            "3 5 5 5 1",
            "4 24 24 24 0",
            "5 132 132 111 0",
            "6 486 486 195 0",
            "7 1737 1737 153 0",
            "8 3267 891 0 0",
            "9 6534 0 0 0",
            "10 0 0 0 0"
        ]
    }
    expect(len(packet["source_sha256"]) == 6, "034 hashes")
    expect([c["check"] for c in packet["commands"]] == list(tests), "034 inventory")
    for c in packet["commands"]:
        name = c["check"]
        source = "research/boundary034/" + name
        commands = [["g++", "-std=c++17", "-O3", "-Wall", "-Wextra", "-pedantic", source,
                     "-o", "{tmp}/check"], ["{tmp}/check"]]
        expect([r["argv"] for r in c["runs"]] == commands, name)
        expect(c["exit_code"] == 0 and all(r["exit_code"] == 0 for r in c["runs"]), name)
        expect(c["runs"][-1]["log"].splitlines() == tests[name], name)
    expect(len(report["source_hashes"]) == 197 and len(report["proof_modules"]) == 116 and
           len(rows) == 2921, "formal inventory")
    print("Verified 25 comparisons, 2921 declarations, source digests and recorded evidence exits.")
    print("This checks archived reports. Run the verification and replay scripts for fresh proofs and searches.")


if __name__ == "__main__":
    main()
