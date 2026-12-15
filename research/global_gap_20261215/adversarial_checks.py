#!/usr/bin/env python3
"""Small exact audits supporting ADVERSARIAL.md; no large-graph census.

Checks all signed contact sequences for a four-vertex outside path and
explicitly verifies the mixed eight-cycles. Also checks the finite-word
permutation construction and the generator parity count at radii 1..9.
The enormous Cayley groups/graphs are deliberately not enumerated.
"""

from collections import deque
from itertools import combinations, product
import json
from pathlib import Path


def normalize_contacts(a):
    """Translation/reflection normal form, keeping outside-path order."""
    return min(tuple(sign * (v - a[0]) for v in a) for sign in (-1, 1))


def contact_audit():
    survivors = []
    normal_forms = set()
    for gaps in product((-3, -2, 2, 3), repeat=3):
        a = [0]
        for gap in gaps:
            a.append(a[-1] + gap)
        if len(set(a)) != 4:
            continue
        if any(
            abs(a[i] - a[j]) > j - i + 2
            or abs(a[i] - a[j]) + j - i + 2 == 8
            for i in range(4)
            for j in range(i + 1, 4)
        ):
            continue
        survivors.append(a)
        normal_forms.add(normalize_contacts(a))

    assert normal_forms == {(0, -3, -1, -4), (0, -2, 1, -1)}
    witnesses = [
        ((0, 3, 1, 4),
         (('p', 4), ('p', 3), ('x', 1), ('x', 0),
          ('p', 0), ('p', 1), ('x', 2), ('x', 3))),
        ((0, 2, -1, 1),
         (('p', -1), ('p', 0), ('x', 0), ('x', 1),
          ('p', 2), ('p', 1), ('x', 3), ('x', 2))),
    ]
    for a, cycle in witnesses:
        edges = set()

        def edge(u, v):
            edges.add(frozenset((u, v)))

        for i in range(min(a), max(a)):
            edge(('p', i), ('p', i + 1))
        for i in range(3):
            edge(('x', i), ('x', i + 1))
        for i, at in enumerate(a):
            edge(('x', i), ('p', at))
        assert len(cycle) == len(set(cycle)) == 8
        assert all(frozenset((cycle[i], cycle[(i + 1) % 8])) in edges
                   for i in range(8))

    return {
        'signed_gap_sequences_checked': 4 ** 3,
        'surviving_contact_sequences': survivors,
        'translation_reflection_classes': sorted(normal_forms),
        'explicit_C8_witnesses': [
            {'contacts': a, 'cycle_vertices': cycle} for a, cycle in witnesses
        ],
    }


def endpoint_star_audit():
    """Audit a Y-star meeting an end of the X-path with contacts 0,3,1."""
    reports = []
    for endpoint in (0, 1):
        candidates = [at for at in range(endpoint - 3, endpoint + 4)
                      if at not in (0, 1, 3)]
        for a, b in combinations(candidates, 2):
            if max(endpoint, a, b) - min(endpoint, a, b) > 3:
                continue
            positions = (0, 3, 1, a, b)
            pmin, pmax = min(positions), max(positions)
            graph = {('p', i): set() for i in range(pmin, pmax + 1)}
            graph.update({('x', i): set() for i in range(5)})
            graph[('y', 0)] = set()

            def edge(u, v):
                graph[u].add(v)
                graph[v].add(u)

            for i in range(pmin, pmax):
                edge(('p', i), ('p', i + 1))
            for i, at in enumerate(positions):
                edge(('x', i), ('p', at))
            edge(('x', 0), ('x', 1))
            edge(('x', 1), ('x', 2))
            for i in (0 if endpoint == 0 else 2, 3, 4):
                edge(('y', 0), ('x', i))

            shortcuts = []
            for i in range(pmin, pmax + 1):
                start = ('p', i)
                distances = {start: 0}
                queue = deque([start])
                while queue:
                    u = queue.popleft()
                    for v in sorted(graph[u]):
                        if v not in distances:
                            distances[v] = distances[u] + 1
                            queue.append(v)
                shortcuts.extend((i, j, distances[('p', j)])
                                 for j in range(i + 1, pmax + 1)
                                 if distances[('p', j)] < j - i)

            cycles = []

            def find_cycle(path):
                if cycles:
                    return
                if len(path) == 8:
                    if path[0] in graph[path[-1]]:
                        cycles.append(path)
                    return
                for v in sorted(graph[path[-1]]):
                    if v not in path:
                        find_cycle(path + [v])

            for v in sorted(graph):
                find_cycle([v])
                if cycles:
                    break
            assert shortcuts or cycles
            reports.append({
                'X3_endpoint_contact': endpoint,
                'other_Y_star_contacts': (a, b),
                'geodesy_violations': shortcuts,
                'C8_witness': cycles[0] if cycles else None,
            })
    assert len(reports) == 7
    return reports


def five_gap_layer_audit():
    """Check the local configurations in the five-length gap extension."""
    reports = []
    for a, b in ((-5, -5), (-5, 5), (5, 5)):
        parents = (0, a, b)
        graph = {}

        def edge(u, v):
            graph.setdefault(u, set()).add(v)
            graph.setdefault(v, set()).add(u)

        for at in range(min(parents), max(parents)):
            edge(('p', at), ('p', at + 1))
        for at in set(parents):
            edge(('p', at), ('x', at))
        for i, at in enumerate(parents):
            edge(('x', at), ('y', i))
        edge(('y', 0), ('y', 1))
        edge(('y', 0), ('y', 2))
        if a == b:
            cycle = [('x', a), ('y', 1), ('y', 0), ('y', 2)]
            assert len(set(cycle)) == 4
            assert all(cycle[(i + 1) % 4] in graph[cycle[i]] for i in range(4))
            reports.append({'neighbor_contacts': (a, b), 'C4_witness': cycle})
        else:
            path = [('p', a), ('x', a), ('y', 1), ('y', 0),
                    ('y', 2), ('x', b), ('p', b)]
            assert len(set(path)) == len(path) == 7
            assert all(path[i + 1] in graph[path[i]] for i in range(6))
            assert abs(a - b) == 10 > 6
            reports.append({'neighbor_contacts': (a, b),
                            'P_segment_length': 10,
                            'shortcut_length': 6,
                            'shortcut': path})

    possible_z_triples = []
    for a, b in combinations(range(-6, 7), 2):
        triple = (0, a, b)
        if len(set(triple)) == 3 and all(abs(triple[i] - triple[j]) == 6
                                        for i in range(3) for j in range(i + 1, 3)):
            possible_z_triples.append(triple)
    assert not possible_z_triples
    return {'Y_vertex_two_Y_neighbors': reports,
            'normalized_three_distinct_Z_parent_contacts_at_pairwise_distance_6':
                possible_z_triples}


def word_ball(radius):
    words = [()]
    for word in words:
        if len(word) < radius:
            words.extend(word + (i,) for i in range(3)
                         if not word or word[-1] != i)
    return words


def generator_audit(radius):
    words = word_ball(radius)
    index = {word: i for i, word in enumerate(words)}
    assert len(words) == 3 * 2 ** radius - 2
    permutations = []
    transposition_counts = []
    for letter in range(3):
        permutation = []
        for word in words:
            if word and word[-1] == letter:
                target = word[:-1]
            elif len(word) < radius:
                target = word + (letter,)
            else:
                target = word
            permutation.append(index[target])
        assert sorted(permutation) == list(range(len(words)))
        assert all(permutation[permutation[i]] == i for i in range(len(words)))
        count = sum(i < target for i, target in enumerate(permutation))
        assert count == 2 ** radius - 1
        transposition_counts.append(count)
        permutations.append(permutation)

    assert len({tuple(p) for p in permutations}) == 3
    root = index[()]
    for word in words[1:]:
        current = root
        for letter in word:
            current = permutations[letter][current]
        assert current == index[word] != root
    return {
        'radius': radius,
        'word_ball_order': len(words),
        'reduced_words_checked': len(words) - 1,
        'generator_transposition_counts': transposition_counts,
        'all_generators_odd': all(count % 2 == 1 for count in transposition_counts),
    }


def main():
    result = {
        'scope': ('Exact small local audits only. Does not materialize the '
                  'large Cayley graphs or assert the absence of every '
                  'power-of-two cycle in any finite graph.'),
        'contact_audit': contact_audit(),
        'three_vertex_component_endpoint_star_audit': endpoint_star_audit(),
        'five_gap_layer_audit': five_gap_layer_audit(),
        'finite_word_generator_audit': [generator_audit(r) for r in range(1, 10)],
    }
    path = Path(__file__).with_suffix('.json')
    path.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
