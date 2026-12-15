"""Integrate the third-terminal excess inequalities with all 121 B12 profiles.

This calculation excludes orders; it does not construct graphs at a surviving
order. It compares against the exact preceding parity-aware geodesic screen.
The new tests use the actual three distances, never Steiner tree distances.
"""

from itertools import product
from pathlib import Path
from collections import Counter
import hashlib
import importlib.util
import json


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = ROOT / "research/twelve_blocks/family_analysis.json"
OLD_SCRIPT = ROOT / "research/global_gap_20261215/profile_bounds.py"
spec = importlib.util.spec_from_file_location("preceding_profile_bounds", OLD_SCRIPT)
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)


def gap_flags(n, distance, forbidden, bipartite):
    def absent(length):
        return (length >= n or length in forbidden
                or (bipartite and (length-distance) % 2 == 1))
    return (all(absent(distance+j) for j in range(1, 4)),
            all(absent(distance+j) for j in range(1, 6)))


def passes_excess(n, deficit, distances, forbidden, bipartite):
    total = sum(distances)
    for index, d in enumerate(distances):
        excess = total-2*d
        assert excess >= 0
        correction = 0 if excess == 0 else (3 if excess == 1 else 4)
        if 3*n+4*deficit < 7*d+15+correction:
            return False
        gap3, gap5 = gap_flags(n, d, forbidden[index], bipartite)
        if gap3 and n+2*deficit < 3*d+7+(2 if excess else 0):
            return False
        if gap5 and 2*n+5*deficit < 7*d+17+(5 if excess else 0):
            return False
    return True


def first_not_excluded(spectra, start, mode):
    for n in range(max(14, start), 130, 2):
        forbidden = [old.forbidden_lengths(s, n+4) for s in spectra]
        candidates = [
            [d for d in range(1, n)
             if d not in forbidden[i]
             and (mode != "same_part" or d % 2 == 0)
             and old.pair_passes(n, 6, d, forbidden[i], True, mode != "general")]
            for i in range(3)
        ]
        for distances in product(*candidates):
            total = sum(distances)
            if 2*max(distances) > total or total > n+1:
                continue
            if mode != "general" and total % 2:
                continue
            if passes_excess(n, 6, distances, forbidden, mode != "general"):
                return {"order": n, "distance_triple_not_excluded": list(distances)}
    raise RuntimeError("No arithmetic witness below ceiling")


def main():
    data = json.loads(SOURCE.read_text())
    profiles = {}
    for shape in data["shapes"]:
        for interface in shape["interfaces"]:
            spectra = sorted(interface["internal_path_spectra"])
            pid = interface["profile"]
            if pid in profiles:
                assert profiles[pid]["spectra"] == spectra
                continue
            profiles[pid] = {"spectra": spectra, "shape": shape["shape"],
                             "terminals": interface["terminals"], "inherited": interface}
    assert len(profiles) == 121
    modes = {"general": "intermediate_order_bound",
             "bipartite": "bipartite_order_bound",
             "same_part": "same_bipartition_order_bound"}
    records, summary = [], {}
    for mode, field in modes.items():
        changed, hist = [], Counter()
        for pid, item in sorted(profiles.items()):
            previous = old.first_not_excluded(item["spectra"], item["inherited"][field], mode, True)
            strengthened = first_not_excluded(item["spectra"], previous["order"], mode)
            assert strengthened["order"] >= previous["order"]
            row = {"profile": pid, "mode": mode, "example_shape": item["shape"],
                   "example_terminals": item["terminals"], "spectra_sorted": item["spectra"],
                   "previous_geodesic_screen": previous, "third_terminal_screen": strengthened}
            records.append(row)
            if strengthened["order"] > previous["order"]:
                changed.append({"profile": pid, "before": previous["order"],
                                "after": strengthened["order"]})
                hist[str(strengthened["order"]-previous["order"])] += 1
        summary[mode] = {"profiles": len(profiles), "improved_profiles": len(changed),
                         "increments": dict(hist), "improvements": changed}
    result = {"status": "PASS", "scope": "Necessary arithmetic conditions only; even D6 neighbors of order at least14. No realization claim.",
              "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              "preceding_script_sha256": hashlib.sha256(OLD_SCRIPT.read_bytes()).hexdigest(),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "summary": summary, "records": records}
    (HERE/"profile_excess.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"status": "PASS", "summary": summary}, indent=2))


if __name__ == "__main__":
    main()
