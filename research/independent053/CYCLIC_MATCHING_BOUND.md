# Independent packet 053 — alternating-rim circuit bound

**Status:** New elementary conditional theorem with proof, independently
tested by exhaustive matching enumeration and randomized constructive
lifts. It is **not** a proof of the Erdős–Gyárfás conjecture.
Continuation of \`research/gpt6-multi-root-052\`, independently of
\`research/odd-descent@572ae0e\`.

## 1. Two local circle matchings

Let \`P\` be *any* perfect matching of \`2r\` distinct sites in cyclic
order, with \`r>=1\`. Let \`M0\` join sites (0,1),(2,3),..., and let
\`M1\` join (1,2),(3,4),...,(2r-1,0). They are the two matchings
realized by pairwise disjoint arcs between consecutive chosen sites
of a circle. Write \`c_i\` for the number of components of the
multigraph \`P union M_i\`; parallel edges are retained.

**Lemma (proved):**

    c_0 + c_1 <= r+1,
    min(c_0,c_1) <= floor((r+1)/2).

**Proof.** Contract the \`r\` edges of \`P\` into \`r\` vertices.
The image of \`M_i\` has precisely \`c_i\` connected components
(loops and parallel edges allowed), hence graphic rank \`r-c_i\`.
But the union of \`M0\` and \`M1\` is a circle through all \`2r\`
sites, so its image is connected, with graphic rank \`r-1\`.
Rank subadditivity gives
\`r-1 <= (r-c_0)+(r-c_1)\`. This proves both assertions. QED.

## 2. Simultaneous simple-cycle cover in a cycle-factor graph

Let \`Q\` be a finite simple graph with vertex-disjoint simple
cycles \`C_v\` (the *rings*), and distinct linking edges between
rings, such that each ring site is incident with **at most one**
link. Ignore additional edges not selected. Let \`H\` be the
loopless multigraph obtained by contracting the rings and
retaining the individually labeled links.

Suppose \`H\` has at least two vertices and contains a connected
spanning *even* subgraph \`J\`. Thus every \`d_J(v)\` is positive
and even. Define the degree penalty

    beta(J) = sum_v floor((d_J(v)-2)/4).

**Theorem (proved):** There exist at most \`1+beta(J)\`
pairwise vertex-disjoint simple cycles in \`Q\`, collectively
meeting every ring, using all links of \`J\` exactly once and
using only disjoint arcs on each ring.

**Proof.** Start from any Euler circuit of \`J\`; its turns give
a perfect matching of the selected incident link ends at each
vertex, and all selected edges initially lie in one closed
circuit. Process the quotient vertices in any order, changing
the turns at one vertex \`v\` to one of the two *consecutive*
matchings on its \`d_J(v)=2r\` cyclically ordered link ends.

Before the change, remove every turn at \`v\`. The exposed
trails induce some outside matching \`P\` of the \`2r\` link
ends; their other prescribed transitions stay unchanged.
The changed circuits through \`v\` are precisely the
components of \`P union M_i\`. By the local lemma, one
choice produces at most \`floor((r+1)/2)\` such circuits.
At least one circuit was affected before the change, so
the total number of circuits rises by at most

    floor((r+1)/2)-1 = floor((d_J(v)-2)/4).

Repeat independently at all vertices. The final circuit
count is at most \`1+beta(J)\`. Every local chosen matching
uses disjoint arcs between consecutive selected link sites,
and all links have distinct sites on each factor ring.
Therefore the resulting subgraph of the *original* \`Q\`
has degree exactly two at each used site, and each circuit
lifts to a genuine simple cycle. Every ring is met because
\`J\` is connected and spans \`H\`. QED.

In particular, degrees 2 or 4 incur zero penalty; degrees
6 or 8 incur one; degrees 10 or 12 incur two. No restriction
on the cyclic ordering of contacts is needed.

The result handles **arbitrary total link multiplicities**
in the ambient graph but requires a connected spanning
even selection with controlled \`beta\`. It does not assert
that such a selection always exists or that the lifted
cycles have power-of-two lengths.

## 3. Conditional primitive-core obstruction

Assume the written uniform path-coverage theorem from
packet 048. Along a hypothetical dyadic-free sequence of
primitive cubic graphs \`Q_n\` with \`n\` vertices, **every**
spanning 2-factor and every connected spanning even
subgraph \`J_n\` of its factor quotient must satisfy

    beta(J_n) = Omega(n).

Otherwise, opening each ring of the 2-factor gives one
simple path per ring covering all \`n\` vertices. The
path-coverage bound implies the number of rings is
\`Omega(n)\`. By the theorem above, \`1+beta(J_n)=o(n)\`
would give \`o(n)\` vertex-disjoint simple cycles meeting
all those rings. Opening each cycle yields \`o(n)\`
disjoint paths covering at least \`Omega(n)\` vertices,
contradicting the same path-coverage theorem.

Equivalently, finding one connected spanning even \`J_n\`
with \`beta(J_n)=o(n)\` along a surviving sequence would
close that *asymptotic primitive cubic branch*. It would
not settle finite exceptions, arbitrary-degree transfer,
or the full conjecture.

## 4. Independent checks

An exhaustive Python check of **all outside perfect matchings
on 2, 4, 6, 8, 10, 12 terminals** (11,464 matchings total)
passes the lemma. The maxima of the minimum component counts
are respectively \`1,1,2,2,3,3\`. In the six-terminal
case exactly **three** of the fifteen outside pairings
force two components under both consecutive choices.

A second test constructs 750 connected Eulerian multigraphs
from random cycle unions, with randomly ordered link ends,
then greedily chooses actual disjoint rim arcs at every
vertex. Every lifted selection is a vertex-disjoint union
of simple cycles meeting all factor rings, and every
component count obeys the theorem. The maximum selected
degree in the sample is **28**. The test is not an exhaustive
proof of the global theorem: the proof above is independent.

Local reproducibility files:
- \`cyclic_matching_penalty.py\` and its JSON results;
- \`cyclic_routing_construction.py\` and its JSON results.

## 5. Immediate next question

In the degree-four hypergraph quotient and the sparse-link
block settings of packet 051, find **one** connected spanning
even subgraph \`J\` for which the degree penalty \`beta(J)\`
is sublinear. Alternately classify a minimal structure forcing
\`beta(J)\` to be linear for *every* such \`J\`.
Keep the counterexamples to unconstrained prescribed routing
and the discrepancy between quotient circuits and actual
simple cycles explicit.


## 6. Quantitative multi-junction extension (two-tree core)

Combine this theorem with the separate two-spanning-tree routing lemma
recorded in \`research/independent052/MULTI_ROOT_NOTE.md\`. Suppose the
factor quotient \`H\` has junction set \`R\` and \`H-R\` admits two
edge-disjoint spanning trees. Select exactly two edges from each
junction to the remaining core, with distinct link endpoints.
The first tree and the unique parity join in the second yield
a connected spanning even subgraph \`J\`, using degree two at
each junction. Thus the alternating-rim theorem gives at most

    1 + sum_{w in H-R} max(0, floor((d_H(w)-2)/4))

vertex-disjoint simple cycles meeting every ring. (All core
degrees are at least two because the two trees span them;
the exceptional one-vertex core case uses the nonnegative
part.) The older corollary requiring core degree at most
five is recovered when the sum vanishes.

This allows an *arbitrary number of high-degree junctions* and
some high-degree core vertices, but charges their actual
surplus rather than assuming it is zero. No general bound on
the minimum penalty over the choice of \`R\` is proved.

## 7. A cut-based necessary condition for two-tree failure

For a loopless **globally 4-edge-connected** multigraph \`H\`,
delete a vertex \`r\` of degree \`d\` and put \`K=H-r\`.
For a partition of \`V(K)\` into \`s\` parts, summing their
cut sizes in the original graph gives

    4s <= 2 e_K(partition) + d.

Hence \`e_K(partition) >= 2s-floor(d/2)\`, and the
Nash-Williams/Tutte two-tree partition deficiency is bounded by

    max(0, floor(d/2)-2).

In particular, for \`d<=5\` every partition of \`K\`
has at least \`2(s-1)\` crossing edges, and \`K\` admits
two edge-disjoint spanning trees, with the singleton case
interpreted as two empty trees. For degrees six or seven,
the deficiency is at most one.

The global 4-edge-connectivity hypothesis is crucial; it
cannot be replaced by cut conditions that only separate
marked vertices while leaving degree-three unmarked
pieces free. In primitive cubic factor quotients it holds
because each quotient cut separates complete factor rings.

This partition inequality is an exact potential input for
a future *near-two-tree* routing lemma. It does not by itself
turn a tree-packing deficit into a bounded number of
simple cycles.
