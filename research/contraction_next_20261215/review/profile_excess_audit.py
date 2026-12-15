"""Independent arithmetic audit of the third-terminal profile integration.

No profile calculator is imported. Forbidden paths are detected by testing
actual completed lengths for being powers of two. The third distance is
searched within the triangle-and-sum interval using binary search.
"""
from bisect import bisect_left, bisect_right
from collections import Counter
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SOURCE = ROOT / "research/twelve_blocks/family_analysis.json"
TARGET = HERE.parent / "profiles/profile_excess.json"


def is_power(value):
    return value >= 4 and value & (value - 1) == 0


def forbidden(length, spectrum):
    return any(is_power(length + ell + 2) for ell in spectrum)


def pair_data(n, d, spectrum, mode):
    if forbidden(d, spectrum) or (mode == "same_part" and d % 2):
        return None
    absent = lambda ell: (ell >= n or forbidden(ell, spectrum)
                           or (mode != "general" and (ell - d) % 2))
    g3 = all(absent(d + step) for step in (1, 2, 3))
    g5 = g3 and absent(d + 4) and absent(d + 5)
    if 3 * n + 24 < 7 * d + 15:
        return None
    if g3 and n + 12 < 3 * d + 7:
        return None
    if g5 and 2 * n + 30 < 7 * d + 17:
        return None
    return g3, g5


def thresholds(spectra, lower, mode):
    prior = None
    for n in range(max(14, lower), 130, 2):
        data = [
            {d: flags for d in range(1, n)
             if (flags := pair_data(n, d, spec, mode)) is not None}
            for spec in spectra
        ]
        values = [sorted(row) for row in data]
        for a in values[0]:
            for b in values[1]:
                bottom = max(1, abs(a - b))
                top = min(a + b, n + 1 - a - b)
                start = bisect_left(values[2], bottom)
                stop = bisect_right(values[2], top)
                for c in values[2][start:stop]:
                    total = a + b + c
                    if mode != "general" and total % 2:
                        continue
                    if prior is None:
                        prior = n
                    ds = (a, b, c)
                    passed = True
                    for pair, d in enumerate(ds):
                        e = sum(ds[j] for j in range(3) if j != pair) - d
                        assert e >= 0
                        if e:
                            extra = 3 if e == 1 else 4
                            if 3 * n + 24 < 7 * d + 15 + extra:
                                passed = False
                                break
                            g3, g5 = data[pair][d]
                            if g3 and n + 12 < 3 * d + 9:
                                passed = False
                                break
                            if g5 and 2 * n + 30 < 7 * d + 22:
                                passed = False
                                break
                    if passed:
                        return prior, n, ds
    raise AssertionError("No arithmetic witness found through order 128")


def main():
    source = json.loads(SOURCE.read_text())
    profiles = {}
    for shape in source["shapes"]:
        for item in shape["interfaces"]:
            pid = item["profile"]
            spectra = tuple(sorted(tuple(sorted(s)) for s in item["internal_path_spectra"]))
            if pid in profiles:
                assert profiles[pid]["spectra"] == spectra
            else:
                profiles[pid] = {"spectra": spectra, "inherited": item}
    assert len(profiles) == 121
    target = json.loads(TARGET.read_text())
    target_rows = {(row["mode"], row["profile"]): row for row in target["records"]}
    modes = {"general": "intermediate_order_bound",
             "bipartite": "bipartite_order_bound",
             "same_part": "same_bipartition_order_bound"}
    records = []
    summary = {}
    for mode, field in modes.items():
        increments = Counter()
        for pid, entry in sorted(profiles.items()):
            before, after, witness = thresholds(entry["spectra"], entry["inherited"][field], mode)
            expected = target_rows[(mode, pid)]
            assert before == expected["previous_geodesic_screen"]["order"], (mode, pid, "prior")
            assert after == expected["third_terminal_screen"]["order"], (mode, pid, "after")
            increments[after - before] += 1
            records.append({"mode": mode, "profile": pid, "before": before,
                            "after": after, "arithmetic_witness": witness})
        summary[mode] = {"profiles": 121,
                         "improved_profiles": 121 - increments[0],
                         "increment_counts": dict(sorted(increments.items()))}
    result = {"status": "PASS", "scope": "Independent verification of the excess-only arithmetic integration; no graph realization claim.",
              "source_sha256": hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
              "target_sha256": hashlib.sha256(TARGET.read_bytes()).hexdigest(),
              "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "baseline_thresholds_verified": len(records),
              "new_thresholds_verified": len(records),
              "summary": summary, "records": records}
    (HERE / "profile_excess_audit.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("status", "baseline_thresholds_verified", "new_thresholds_verified", "summary")}, indent=2))


if __name__ == "__main__":
    main()
