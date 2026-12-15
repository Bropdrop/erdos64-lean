#!/usr/bin/env python3
"""Independent arithmetic audit of profile_bounds.py, without importing it.

Uses direct bit tests for powers of two and triangle intervals for the
third distance, rather than precomputed dyadic complements and a triple
Cartesian product. Also evaluates the additional bipartite parity screen.
No graphs or path spectra are re-enumerated here.
"""

from bisect import bisect_left
from collections import Counter
import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / 'twelve_blocks' / 'family_analysis.json'
TARGET = HERE / 'profile_bounds.json'
MODES = {'general': 'intermediate_order_bound',
         'bipartite': 'bipartite_order_bound',
         'same_part': 'same_bipartition_order_bound'}


def is_power_of_two(value):
    return value > 0 and value & (value - 1) == 0


def forbidden(length, spectrum):
    return any(is_power_of_two(length + local_path + 2)
               for local_path in spectrum)


def distance_survives(n, d, spectrum, new_bounds, parity_absence):
    if forbidden(d, spectrum):
        return False
    if not new_bounds:
        return True
    if 3 * n < 7 * d - 9:
        return False

    absent = [
        d + j > n - 1
        or forbidden(d + j, spectrum)
        or (parity_absence and j % 2 == 1)
        for j in range(1, 6)
    ]
    if all(absent[:3]) and n < 3 * d - 5:
        return False
    if all(absent) and 2 * n < 7 * d - 13:
        return False
    return True


def first_order(spectra, inherited, mode, new_bounds, parity_absence=False):
    floor = max(14, inherited)
    floor += floor % 2
    for n in range(floor, 98, 2):
        allowed = [
            [d for d in range(1, n)
             if (mode != 'same_part' or d % 2 == 0)
             and distance_survives(n, d, spectrum, new_bounds,
                                   parity_absence and mode != 'general')]
            for spectrum in spectra
        ]
        thirds = {
            None: allowed[2],
            0: [d for d in allowed[2] if d % 2 == 0],
            1: [d for d in allowed[2] if d % 2 == 1],
        }
        for a in allowed[0]:
            for b in allowed[1]:
                # Three triangle inequalities and sum(d_i) <= N+1.
                low = max(1, abs(a - b))
                high = min(a + b, n + 1 - a - b, n - 1)
                if low > high:
                    continue
                parity = None if mode == 'general' else (a + b) % 2
                possibilities = thirds[parity]
                at = bisect_left(possibilities, low)
                if at < len(possibilities) and possibilities[at] <= high:
                    return {'order': n, 'distance_triple': [a, b, possibilities[at]]}
    raise AssertionError('No arithmetic witness below audit ceiling')


def main():
    source = json.loads(SOURCE.read_text())
    target = json.loads(TARGET.read_text())
    profiles = {}
    for shape in source['shapes']:
        for interface in shape['interfaces']:
            key = interface['profile']
            data = {'spectra': sorted(interface['internal_path_spectra']),
                    'inherited': {mode: interface[field]
                                  for mode, field in MODES.items()}}
            assert all(bound % 2 == 0 for bound in data['inherited'].values())
            if key in profiles:
                assert profiles[key] == data
            profiles[key] = data
    assert len(profiles) == 121
    target_records = {(r['profile'], r['mode']): r for r in target['records']}
    assert len(target_records) == len(target['records']) == 363
    assert target['source_sha256'] == hashlib.sha256(SOURCE.read_bytes()).hexdigest()

    rows = []
    for key, data in sorted(profiles.items()):
        for mode in MODES:
            inherited = data['inherited'][mode]
            baseline = first_order(data['spectra'], inherited, mode, False)
            original_new = first_order(data['spectra'], inherited, mode, True)
            parity_new = first_order(data['spectra'], inherited, mode, True, True)
            root = target_records[key, mode]
            assert root['pair_spectra_sorted'] == data['spectra']
            assert root['inherited_order_lower_bound'] == inherited
            assert root['baseline_arithmetic_screen']['order'] == baseline['order']
            root_order = root['new_arithmetic_screen']['order']
            assert root_order in (original_new['order'], parity_new['order'])
            rows.append({'profile': key, 'mode': mode,
                         'baseline': baseline,
                         'dyadic_and_order_only': original_new,
                         'including_bipartite_path_parity': parity_new,
                         'target_new_order': root_order})

    summary = {}
    for mode in MODES:
        own = [r for r in rows if r['mode'] == mode]
        original_deltas = Counter(r['dyadic_and_order_only']['order'] - r['baseline']['order']
                                  for r in own)
        parity_deltas = Counter(r['including_bipartite_path_parity']['order'] - r['baseline']['order']
                                for r in own)
        extra_deltas = Counter(r['including_bipartite_path_parity']['order']
                               - r['dyadic_and_order_only']['order'] for r in own)
        summary[mode] = {
            'profiles': len(own),
            'original_improvements': sum(count for delta, count in original_deltas.items() if delta > 0),
            'original_increments': dict(sorted(original_deltas.items())),
            'parity_improvements': sum(count for delta, count in parity_deltas.items() if delta > 0),
            'parity_increments': dict(sorted(parity_deltas.items())),
            'parity_additional_improvements_over_original': sum(
                count for delta, count in extra_deltas.items() if delta > 0),
            'parity_additional_increments': dict(sorted(extra_deltas.items())),
            'max_parity_order': max(r['including_bipartite_path_parity']['order'] for r in own),
        }

    matches_original = all(r['target_new_order'] == r['dyadic_and_order_only']['order']
                           for r in rows)
    matches_parity = all(r['target_new_order'] == r['including_bipartite_path_parity']['order']
                         for r in rows)
    assert matches_original or matches_parity, 'Target mixes the two audited screens'

    report = {
        'status': 'PASS',
        'scope': ('Independent arithmetic thresholds from previously certified spectra; '
                  'no graph enumeration or graph-existence assertion.'),
        'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
        'target_json_sha256': hashlib.sha256(TARGET.read_bytes()).hexdigest(),
        'audit_script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'target_matches_original_screen': matches_original,
        'target_matches_parity_strengthened_screen': matches_parity,
        'summary': summary,
        'records': rows,
    }
    (HERE / 'profile_audit.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps({'status': report['status'],
                      'target_matches_original_screen': matches_original,
                      'target_matches_parity_strengthened_screen': matches_parity,
                      'summary': summary}, indent=2))


if __name__ == '__main__':
    main()
