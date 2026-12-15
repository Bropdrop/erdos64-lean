# Terminal exclusion, pentagon matchings, and weak dyadic lifting

15 December 2026. Continuation from
`4696c97cfa0b290c6fe934330e6041e975c2ad94` on
`research/geodesic-subsets-terminal-excess`. The separate lifting investigation
also reads packet 095 at `dd79b204e603f8a3fa81b15d5c46cb3663b9bb22`.

**Status: partial mathematical results, with written proofs and exact checks.**
The unrestricted Erdős–Gyárfás conjecture remains unresolved in this work.
No new Lean formalization, external peer review, or merge into main is claimed.
Historical results are used only within the explicit dependencies below.

## 1. The next terminal boundary is excluded

Let G be a finite connected simple subcubic graph with no C3, C4, or C8.
Let three distinct terminals have degree at most two. Suppose every simple
path between every terminal pair has length in

    H = {7} union {12,13,14,...}.

Put N=|V(G)| and D=sum_v(3-deg_G(v)). This continuation proves

    D<=7  =>  N+D>=38.

The parent packet had proved N+D>=36 and reduced equality to a minimum
terminal-connecting tree with arms (3,4,9). We exclude that remaining shape
at equality. Its sixteen possible contact sites have a complete explicit
contact-edge graph. Equality would require at least twelve distinct outside
vertices, each on an outside cycle. Only the nine sites on the long arm can
support such cycles. This is the contradiction.

The proof uses minimum Steiner size to rule out shortcuts. It does not assume
that the entire tripod is isometric. Its local checker considers all 120
pairs of contacts for two-edge ears and all 120 for three-edge ears.

For the already certified homogeneous B12-10 interface, the resulting bounds
are:

| Configuration | Parent bound | This continuation |
| --- | ---: | ---: |
| Intermediate neighbor, D=6 | 30 | 32 |
| Whole expanded terminal tail, D=5 | 31 | 33 |
| B12-10 with two homogeneous expanded tails | 74 | 78 |

These rows retain the inherited interface, spectrum, and bypass hypotheses.
They do not assert that every counterexample contains this configuration.

There is also a stronger theorem for the particular minimum-tree shape
(3,4,9), at arbitrary graph order:

    3N+5D >= 134+4D_X+6D_Y >=134.

Here X is the set of outside neighbors of the tree and Y the remaining
vertices. The simultaneous contact graph has at most six edges. Degree
counting then proves the inequality. This gives N>=36 for D=6 and N>=37 for
D=5 **when that tree shape occurs**. These fixed-shape bounds cannot replace
the general 32/33 bounds, because other tree shapes become available.

Proofs: [STEINER_349_EXCLUSION.md](neighbors/STEINER_349_EXCLUSION.md) and
[FIXED_349_BOUND.md](neighbors/FIXED_349_BOUND.md).

## 2. Pentagon clusters give a large matching outside all pentagons

For every finite simple subcubic C3/C4/C8-free graph, each component of the
union of five-cycles is either a single five-cycle or two five-cycles sharing
a two-edge path. The latter is a seven-vertex theta with branch lengths
2,3,3. No third pentagon meets it. Distinct clusters are vertex-disjoint and
induced.

Let F contain precisely the edges lying on no pentagon. For a cubic graph
on n vertices, let a count its single-pentagon clusters. Then

    |E(F)| >= ceil(5n/14),
    matching_number(F) >= ceil((5n+10a)/26) >= ceil(5n/26).

A matching consists of edges with pairwise disjoint endpoints. Thus the
second inequality supplies many separately contractible edges, not merely
many edge incidences concentrated at a few vertices.

The matching proof uses a maximum matching and the absence of augmenting
paths of length one or three. Its weighted form for any triangle-free graph
of maximum degree three is

    26 matching_number(F) >= 7 n_1(F)+6 n_2(F)+5 n_3(F).

Keeping degree deficit gives an extension that also applies to the subcubic
blocks in the terminal program. If N is the order and D its total cubic
deficit, then

    |E(F)| >= max(0, ceil((5N-7D)/14)),
    matching_number(F) >= max(0, ceil((5N+10a-7D)/26)).

The complete proof handles isolated vertices explicitly.

### Sharp controls and literature boundary

The coefficients 5/14 and 5/26 are attained by explicit connected cubic
C3/C4/C8-free graphs:

| Control | Order | Edges in F | Maximum matching in F | Equality |
| --- | ---: | ---: | ---: | --- |
| Theta gadgets on the five-dimensional cube | 224 | 80 | 80 | 80=5n/14 |
| Theta gadgets on a finite point/triple incidence system | 130 | 75 | 25 | 25=5n/26 |

Both graphs contain explicit verified C16 witnesses. They are sharpness
controls for the stated hypotheses, not counterexamples to Erdős–Gyárfás.
The deficit coefficient 7 is already necessary for a lone pentagon or theta.

The related MathLab preprint, *Power-of-two cycles in Petersen covers and
sparse graphs*, Theorem 9.3, already studies this pentagon-union question.
Its list includes a triangle-containing alternative despite its triangle-free
hypothesis, and retains that impossible alternative in obtaining 3n/14.
We credit that prior result, remove the redundant alternative, independently
prove the precise classification, and derive the stronger edge and matching
counts with sharp controls. We make no historical-priority claim and do not
claim that this observation refutes the preprint's theorem.

### What this forces in a globally minimal counterexample

Suppose an actual minimum-order counterexample is cubic and triangle-free,
with minimality taken among **all** finite simple minimum-degree-three graphs.
Contracting an edge of F preserves simplicity and minimum degree at least
three. The smaller quotient must contain a dyadic cycle. Its lift in the
original graph uses the contracted edge and has length 2^k+1. The value five
is impossible because that edge belongs to no pentagon. Hence every edge of
F requires a witness cycle of length 9,17,33,... .

This applies to at least ceil(5n/14) edges and to a matching of at least
ceil(5n/26) edges. Witnesses may coincide, and this result does not establish
their simultaneous compatibility or prove that the globally minimal graph
is cubic and triangle-free.

Proof, controls, and attribution: [PENTAGON_CLUSTERS.md](pentagons/PENTAGON_CLUSTERS.md).

## 3. Classify the actual weaker cycle-lifting requirement

The descent method only needs quotient cycles of power-of-two length to lift
to power-of-two length. Packet 095 imposed the stronger condition on every
cycle in its main rigidity theorems. This continuation treats the weaker
requirement directly.

### K3,3: two explicit nonuniform families, at every scale

Represent edge lengths by a positive integer 3-by-3 matrix W. Let R_ij be
the sum on the square omitting row i and column j. Only these nine squares
are dyadic quotient cycles. Up to row/column permutations and transposition,
every solution has one of the forms

    R = [ a b b ]         a<=b,c<=M,
        [ c M M ]
        [ c M M ]

or

    R = [ a a r ]         r<a<=t<M,
        [ t M M ]
        [ t M M ].

All parameters are powers of two at least four. The inverse formula

    W = (J/2-I) R (J/2-I)

gives all positive integer weightings in these two families. The proof is
analytic and has no maximum exponent. The 2,440 bounded profiles checked in
the verifier are corroboration, not the basis for the unlimited conclusion.

### K4,4 and larger complete bipartite quotients: rigidity

If positive integer weights on K4,4 make every four-cycle and every eight-cycle
have power-of-two total weight, then every edge has the same power-of-two
weight. No condition on six-cycles is used. The result extends to K_m,n for
m,n>=4 by restriction to K4,4 subgraphs.

The proof uses complementary Hamiltonian cycles, which force their weights
to take at most two values. A complete normalized linear-algebra certificate
shows that a real 4-by-4 matrix with this property consists of row/column
potentials plus at most one exceptional edge. The finite reduction has nine
coordinates, so exactly 512 sign choices cover **all real weights** after
normalization. All 32 surviving vectors are signed single-edge gauges.
An analytic positivity and square-sum argument eliminates the exceptional
edge and forces uniform dyadic weights.

Two independently implemented checks agree. One generates alternating cycles
by permutations; the other examines all 12,870 eight-edge subsets, checks
degree two and connectivity, and recovers the same 72 Hamiltonian cycles.
Both independently verify the nine-dimensional rank and complete 512-sign
exhaustion with exact rational arithmetic.

A topological K4,4 needs degree-four branch vertices. This rigidity result
constrains the mixed-degree lifting route; the K3,3 classification is the part
compatible with a cubic host. Neither result constructs the required
topological model in an arbitrary hypothetical counterexample.

Proof and exact certificate: [WEAK_DYADIC_LIFTING.md](lifting/WEAK_DYADIC_LIFTING.md).

## 4. Verification and preservation

The packet contains written proofs, internal independent reviews, standard-
library checkers, exact JSON receipts, and explicit graph controls. It is
preserved on a separate research branch. The parent result and all source
files used are pinned in `verification_manifest.json`.

From this directory run:

    python3 -I neighbors/check_shape_349.py
    python3 neighbors/explore_contacts.py
    python3 -I neighbors/check_contact_budget.py
    python3 -I pentagons/verify_pentagon_clusters.py
    python3 -I pentagons/verify_deficit_extension.py
    python3 -I lifting/verify_square_lifting.py
    python3 -I lifting/audit_k44_two_levels.py

The component checker loads the adjacent ear checker as its explicit local
dependency; the other checkers are standalone standard-library programs.
The contact-budget checker exhausts all 131,072 subsets of the seventeen
possible contact edges and retains 892 relaxed states, all with at most six
edges. It does not assert that every retained state occurs in a larger graph.

The detailed internal review is [REVIEW.md](REVIEW.md). The evidence boundary
remains explicit: the K4,4 finite lemma is part of its proof; the other finite
enumerations support the written arguments or verify sharpness examples.
None of this is a new Lean proof or external peer review.

## 5. The remaining theorem obligation

The numerical terminal bounds exclude more local configurations. The pentagon
matching creates a quantified set of longer singleton-contraction obligations.
The lifting results identify the permitted weights on two specified quotient
families. These are distinct advances, and none supplies the missing universal
reduction.

The most direct next global question is whether the compatible contraction
witnesses required across the large matching outside all pentagons can coexist
with degree saturation and the exclusions at every dyadic scale. Any proposed
argument must handle witnesses that share vertices and edges, and must retain
the mixed-degree comparison class. A different route may force a compatible
K3,3 model with weights in the classified families, but existence has not been
established. The primitive cubic and unrestricted mixed-degree cases remain
unclosed.
