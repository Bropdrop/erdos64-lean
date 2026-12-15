# Compatible corridors and theta-subset obstructions

15 December 2026. Research directed by David Boyd (Bropdrop), with AI-assisted
proof development and independent internal review.

**The unrestricted Erdős–Gyárfás conjecture remains open.** This packet contains
new written results, exact graph controls, and reproducible checks. It adds no
Lean formalization and claims no external peer review.

The immediate parent is
[`708d818c6a693c7ad7ed2598b72134890b193f1d`](https://github.com/Bropdrop/erdos64-lean/commit/708d818c6a693c7ad7ed2598b72134890b193f1d),
the partial-theta contraction packet in draft PR #45. The earlier mixed-turn
and disjoint-exception packets, PRs #43 and #44, are ancestors of this branch.
The separate
[five-port and matching continuation](https://github.com/Bropdrop/erdos64-lean/blob/ab43ecf3a9151c041ba03f66c9d13f6bee846841/research/matching_theta_continuation/README.md)
is an explicitly pinned dependency; its files are not silently incorporated.

## 1. One original cycle supports at most two consecutive dyadic scales

Fix a simple cycle C in a finite simple subcubic graph containing no
power-of-two simple cycle. Select t disjoint induced theta(2,3,3) blocks.
Let A_C be the blocks that C visits in one path, B_C those it visits in two
disjoint paths, and d_i the internal path length at a one-path visit.

For a selected contraction subset S, the compressed cyclic walk of C is a
simple dyadic cycle exactly when

```text
S intersect B_C = empty,
|C| - sum(d_i : i in S intersect A_C) = 2^j >= 4.
```

The graph's lack of dyadic cycles forces all the resulting dyadic image
lengths of this fixed C to lie in **{P, 2P} for some power of two P**. They
cannot include P and 4P. Different original cycles may have different P.

Consequently the effective subset family F_C on A_C has no chain of three
members. Writing a=|A_C|, its exact Lubell bound is

```text
sum(1 / binomial(a, |I|) : I in F_C) <= 2.
```

This supplies both a uniform subset-count bound and a sharper probability
polynomial for how many contraction choices one original cycle can explain.
Under the global minimality hypotheses of PR #45, these rows must cover
every nonempty contraction subset. Integrating the resulting inequalities
over the subset-selection probability gives a further exact constraint.
If every cycle in a proposed cover meets all t selected blocks, that cover
needs at least ceil(t/2) distinct original cycles. The last statement
requires this full-contact hypothesis.

**This is a new necessary condition, not a contradiction:** there is not yet
a bound on the total available cycle rows in a cubic graph.

Full statement, proof, covering formulas, and contraction descendants:
[THETA_SUBSET_COVER.md](descent/THETA_SUBSET_COVER.md).
Independent review: [TWO_SCALE_REVIEW.md](audit/TWO_SCALE_REVIEW.md).

### Actual graph controls

The verifier constructs the original graphs and independently enumerates
their simple cycles and all simplified quotient cycles. These are subcubic
controls with positive degree deficit, not minimum-degree-three
counterexamples.

| Original graph | What it establishes |
| --- | --- |
| 16 vertices, 20 edges | One original C12 becomes C8 under either single theta contraction and C4 under both. Two consecutive scales and the two-block subset bound are attained. |
| 41 vertices, 46 edges | Separate contractions have C16 and C32 witnesses, but the joint contraction has no dyadic cycle. Singleton witnesses need not be compatible. |
| 26 vertices, 32 edges | Every singleton contraction and the full contraction have dyadic cycles; every two-block contraction does not. Checking singletons and the full set is insufficient. The effective Lubell bound 2 is attained. |

## 2. Joining two obstructed pentagons recovers a compatible corridor

Work with disjoint induced pentagon and theta(2,3,3) blocks in a finite
simple cubic graph containing no power-of-two simple cycle.

A pentagon with three theta-facing ports may have no adjacent pair facing
distinct theta blocks. Its obstruction has only one form up to symmetry:
ports 0 and 1 face theta X, port 3 faces theta Y, and the unused ports 2 and 4
can each reach either X or Y by an adjacent pentagon turn.

An actual link between two such pentagons therefore gives a corridor with
two adjacent turns and distinct theta endpoints. A matching in the graph B
of these obstructed pentagons selects mutually compatible corridors. Since
B has maximum degree two,

```text
nu(B) = (|V(B)| - o(B))/2,
```

where o(B) counts odd-order components, including isolated vertices. This
strengthens the contact-sensitive theta boundary inequality without
assuming that each three-contact pentagon works alone.

For the **restricted spanning case in which every single-pentagon cluster
has this obstructed three-contact form**, the result yields

```text
29|F| >= 11n + 30h + 3(t mod 5),
|F| >= ceil(11n/29).
```

Here F is the set of edges on no pentagon, t is the theta-cluster count, and h
counts components of the effective theta graph, including isolated theta
vertices. The general all-scale coefficient remains 3/8; 11/29 is not a
universal improvement.

Full contact-sensitive inequality and proof:
[BAD_THREE_CORRIDOR_PACKING.md](balance/BAD_THREE_CORRIDOR_PACKING.md).

## 3. Small spanning cluster quotients are excluded

Suppose G is a globally smallest counterexample among **all** nonempty
finite simple graphs of minimum degree at least three. Assume additionally
that G is cubic and has a spanning partition into induced pentagons and
theta(2,3,3) blocks. With P pentagons and T thetas, this packet proves

```text
P + T >= 10,
T >= 3,
|V(G)| = 5P + 7T >= 56.
```

The proof combines the exact mixed-lifting exceptions with two elementary
square lemmas. Every minimum-degree-three simple graph on at most eight
vertices has a square. A high-degree vertex in a small quotient must share
a square with every other specified vertex, conflicting with the unique
theta required on a residual quotient square.

This is a restricted structural exclusion, with no claim of a new global
counterexample-size record or a reduction of all graphs to this partition.
Full proof and dependencies:
[SMALL_CLUSTER_QUOTIENTS.md](root/SMALL_CLUSTER_QUOTIENTS.md).

## 4. Audited 3/8 bound and exact remainder/deficit refinements

The preceding PR #44 proved that exceptional deterministic C circuits are
vertex-disjoint, improving the effective theta-link bound to

```text
q + s <= 2(t-h) + floor(t/5).
```

This packet independently reviews the actual host splices, replays its
source verifier, and constructs 2,904 additional host-routing checks.
The review accepts the proof with two explicit scope clarifications:
boundary equalities require induced blocks and count all actual inter-block
links, and a pentagon corridor contains at least one pentagon.

For finite simple triangle-free cubic graphs avoiding every dyadic cycle,
retaining the floor remainder gives

```text
24|F| >= 9n + 12r + 20h + 2(t mod 5),
|F| >= ceil(3n/8),
```

where r counts vertices outside the pentagon clusters. The audited 3/8
coefficient supersedes the earlier 13/36 coefficient under these all-scale
hypotheses. The matching coefficient 5/26 is unchanged.

For a subcubic graph, the new deficit form subtracts
17D_T + 12D_P + 7D_R from the right-hand side, with deficits measured on
theta vertices, single-pentagon vertices, and outside vertices respectively.

See [PR44_REVIEW.md](audit/PR44_REVIEW.md) and
[THETA_CORRIDOR_DEFICIT_EXTENSION.md](audit/THETA_CORRIDOR_DEFICIT_EXTENSION.md).
The inherited density argument explicitly depends on Yeo's properly colored
cycle separator theorem; the exact mixed-turn induction is computer-assisted.

## 5. A saturated control for the balance criterion

A 30-vertex cubic graph with six induced pentagons and quotient K6 has no
C3, C4, or C8, yet no simple quotient cycle satisfies both conditions of
the sufficient balance criterion. Its 197 quotient cycles are completely
classified. It does have an explicitly checked C16.

Thus cubic degree saturation plus these short-cycle exclusions cannot force
that sufficient criterion. The control does not challenge exact sumset
lifting, does not contain a theta, and does not meet the all-scale
counterexample hypotheses.

Construction and proof:
[SATURATED_BALANCE_CONTROL.md](balance/SATURATED_BALANCE_CONTROL.md).

## Verification and reproduction

All six programs below were executed successfully on this packet's exact
source contents. They use the Python standard library. Run from this
directory. Receipts and recorded replay summaries are preserved with the source.
The two copied parent verifiers retain their original source hashes.

```sh
python3 -I descent/verify_theta_subset_cover.py
python3 -I balance/verify_bad_three_and_balance_control.py
python3 -I root/verify_small_quotients.py
python3 -I audit/verify_pr44_splices.py
python3 -I audit/pr44_verify.py
python3 -I parents/mixed_turn_verify.py
```

| Check | Observed extent |
| --- | --- |
| Theta-subset controls | 10 local spectra, 15 four-port pairings, 20 disjoint path pairs, 119 original cycles, 16 quotients, 768 cycle/subset comparisons |
| Obstructed pentagon corridors and balance control | 240 local assignments, 30 obstructed assignments, 36 endpoint-choice cases, 22 path/cycle matching checks, all 197 K6 quotient cycles |
| Small quotient corroboration | 1,885 minimum-degree-three graphs of orders 4–6, 28,136 prescribed vertex pairs, all 19,355 labeled cubic graphs of order 8 |
| Independent PR #44 host splices | 2,904 actual host configurations: 120 single-intersection, 1,392 BB, 1,392 BD |
| Pinned PR #44 verifier | 10 local spectra, 201 arithmetic profiles, 19,776 switch cases, 3,240 pentagon-contact cases |
| Pinned PR #43 verifier | 50 induction bases, 240 transitions, 20 local pairs, 376,607 profiles; three recorded exceptional profiles |

The universal conclusions use the written proofs and stated induction
dependencies. Finite controls and corroborating enumeration are not being
substituted for an unbounded proof. PR #45's large profile sweep was not
replayed in this continuation; its contraction argument and hypotheses were
reviewed as the explicitly pinned parent input.

See [REVIEW.md](REVIEW.md) and the exact file hashes in
[verification_manifest.json](verification_manifest.json).

## Remaining proof obligation

Global minimality forces every nonempty theta-contraction subset to have a
dyadic quotient witness. We now know exactly how each original cycle can
cover those subsets and that its effective family meets any subset chain
at most twice. The missing step is a graph-wide restriction, using cubic degree
saturation and cycle overlaps, that makes the required combined coverage
impossible. The present controls explain why checking a few subsets or
bounding each cycle separately does not suffice.

A universal spanning pentagon/theta reduction is also unproved. Vertices
outside the clusters, unbounded primitive cores, and the unrestricted
mixed-degree case remain live obligations.
