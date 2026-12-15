"""Apply all-order geodesic/gap inequalities to the certified B12 profiles.

This is a necessary-condition calculation, not a graph-existence search.
The inherited three-terminal bounds remain in force. A retained distance
triple is only an arithmetic witness that these inequalities do not exclude
that order. All lengths are numbers of edges.
"""

from itertools import product
from pathlib import Path
import hashlib
import json


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "twelve_blocks" / "family_analysis.json"


def forbidden_lengths(spectrum, maximum):
    offsets = [length + 2 for length in spectrum]
    result = set()
    power = 4
    while power <= maximum + max(offsets):
        result.update(power - offset for offset in offsets
                      if 1 <= power - offset <= maximum)
        power *= 2
    return result


def pair_passes(n, deficit, distance, forbidden, strengthen, bipartite=False):
    if not strengthen:
        return True
    if 3 * n + 4 * deficit < 7 * distance + 15:
        return False
    # A finite n-vertex graph has no simple path longer than n-1.
    absent = lambda length: (length >= n or length in forbidden
                             or (bipartite and (length - distance) % 2 == 1))
    if all(absent(distance + j) for j in range(1, 4)):
        if n + 2 * deficit < 3 * distance + 7:
            return False
    if all(absent(distance + j) for j in range(1, 6)):
        if 2 * n + 5 * deficit < 7 * distance + 17:
            return False
    return True


def first_not_excluded(spectra, old_lower_bound, mode, strengthen, maximum=128):
    deficit = 6
    for n in range(max(14, old_lower_bound), maximum + 1, 2):
        forb = [forbidden_lengths(spec, n + 4) for spec in spectra]
        candidates = []
        for i in range(3):
            candidates.append([
                d for d in range(1, n)
                if d not in forb[i]
                and (mode != "same_part" or d % 2 == 0)
                and pair_passes(n, deficit, d, forb[i], strengthen,
                                bipartite=mode != "general")
            ])
        for ds in product(*candidates):
            total = sum(ds)
            if 2 * max(ds) > total:
                continue
            if mode != "general" and total % 2:
                continue
            # Cyclic three-terminal theorem: N + D >= sum(distances) + 5.
            if n + deficit < total + 5:
                continue
            return {"order": n, "distance_triple_not_excluded": list(ds)}
    raise RuntimeError("Increase search ceiling; no arithmetic witness found")


def main():
    source = json.loads(SOURCE.read_text())
    by_id = {}
    for shape in source["shapes"]:
        for interface in shape["interfaces"]:
            spectra = sorted(interface["internal_path_spectra"])
            identifier = interface["profile"]
            if identifier in by_id:
                assert by_id[identifier]["spectra"] == spectra
                continue
            by_id[identifier] = {
                "spectra": spectra,
                "example_shape": shape["shape"],
                "example_terminals": interface["terminals"],
                "inherited": interface,
            }
    assert len(by_id) == 121

    modes = {
        "general": "intermediate_order_bound",
        "bipartite": "bipartite_order_bound",
        "same_part": "same_bipartition_order_bound",
    }
    records = []
    summary = {}
    for mode, old_field in modes.items():
        improvements = []
        for identifier, entry in sorted(by_id.items()):
            old = entry["inherited"][old_field]
            baseline = first_not_excluded(entry["spectra"], old, mode, False)
            strengthened = first_not_excluded(entry["spectra"], old, mode, True)
            assert strengthened["order"] >= baseline["order"] >= max(14, old)
            row = {
                "profile": identifier, "mode": mode,
                "example_shape": entry["example_shape"],
                "example_terminals": entry["example_terminals"],
                "pair_spectra_sorted": entry["spectra"],
                "inherited_order_lower_bound": old,
                "baseline_arithmetic_screen": baseline,
                "new_arithmetic_screen": strengthened,
            }
            records.append(row)
            if strengthened["order"] > baseline["order"]:
                improvements.append({
                    "profile": identifier,
                    "old_screen": baseline["order"],
                    "new_screen": strengthened["order"],
                })
        summary[mode] = {"profile_count": len(by_id),
                         "improved_count": len(improvements),
                         "improvements": improvements}

    # Explicit scale applications, with D=6 and even N.
    even_ceiling = lambda numerator, denominator: 2 * ((numerator + 2 * denominator - 1) // (2 * denominator))
    scale_rows = []
    for power in (32, 64, 128):
        for offset in (13, 9):
            d = power - offset
            scale_rows.append({"profile": "B12-10 strong pair", "power": power,
                               "distance": d, "gap": 3,
                               "geodesic_order_bound": even_ceiling(7 * d - 9, 3),
                               "gap_order_bound": even_ceiling(3 * d - 5, 1)})
        d = power - 14
        scale_rows.append({"profile": "crossing offsets contain 5..13", "power": power,
                           "distance": d, "gap": 5,
                           "geodesic_order_bound": even_ceiling(7 * d - 9, 3),
                           "gap_order_bound": even_ceiling(7 * d - 13, 2)})

    output = {
        "status": "PASS",
        "scope": "Arithmetic exclusions for larger intermediate blocks (even N>=14, D=6); retained triples are not graph constructions.",
        "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "summary": summary,
        "scale_applications": scale_rows,
        "records": records,
    }
    (HERE / "profile_bounds.json").write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps({"status": output["status"], "summary": summary,
                      "scale_applications": scale_rows}, indent=2))


if __name__ == "__main__":
    main()
