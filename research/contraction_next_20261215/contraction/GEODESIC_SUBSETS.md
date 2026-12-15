# Contracting every edge subset of an isometric tree

15 December 2026. Continuation from commit
`165ef1f1e3543958fa788124c3afb914328c7195`.

This note proves a stronger all-scale necessary condition on a globally
minimum-order Erdős–Gyárfás counterexample. Along an isometric tree, the
contraction obstruction applies to **every nonempty edge subset**, not only
matchings. For a path, the exact compatibility condition can be expressed by
interval gaps, giving a sharper finite witness test and a weighted covering
inequality. Two explicit controls identify what these conclusions do not prove.

The result has independent mathematical review from the next-review agent.
It is a written proof with exact supporting checks, not a Lean formalization
or a solution of the unrestricted conjecture. Historical Lean statements are
used only as contextual comparisons; no historical Lean rebuild was performed.

## 1. Hypotheses and notation

Let G be a nonempty finite simple graph of minimum degree at least three,
containing no simple cycle of length `2^k` for `k >= 2`. Assume that no smaller
graph with these properties exists, where order is compared against **all**
finite simple graphs of minimum degree at least three, including mixed-degree
graphs.

Let T be a nontrivial isometric tree in G: for every pair of its vertices,
their tree distance equals their distance in G. Assume no edge of T belongs
to a triangle of G. Triangle-free G is a sufficient but unnecessary extra
assumption. Write

\[
 d=|E(T)|,\qquad
 g(L)=L-2^{\lfloor\log_2 L\rfloor}\quad(L\ge4).
\]

A cycle and a path are always simple. All lengths count edges.

## 2. A metric lemma for every cycle

**Lemma 1.** If T is an isometric tree in any graph G and C is a simple cycle,
then

\[
 |E(C)\cap E(T)|\le |E(C)\setminus E(T)|.                 \tag{1}
\]

No degree or cycle-exclusion hypothesis is needed for this lemma.

**Proof.** Split the cycle at every vertex belonging to T, including isolated
contacts that use no tree edge. Each resulting portion is either one tree edge
or a connector whose internal vertices are outside T. Replace each connector
by the unique tree path between its endpoints. Isometry says this replacement
does not increase its length. The replacements give a closed walk in T.

A closed walk in a tree traverses each edge an even number of times: deleting
that edge divides the tree into two parts and the walk crosses between them
an even number of times. Each edge of C that belongs to T occurs once among
the original tree-edge portions, since C is simple. It must therefore occur
at least once more in a replacement connector. Thus the sum of connector tree
distances is at least `|E(C) intersect E(T)|`. The sum of their actual lengths
is `|E(C) minus E(T)|`, and is at least as large. This proves (1). If C has
fewer than two tree contacts, the assertion is immediate. QED.

**Path refinement.** If T is a path Q, number its vertices by integers and let
h be the span between the smallest and largest contact positions of C. Then

\[
 2h\le |C|.                                             \tag{2}
\]

Indeed, the projected closed walk must traverse every path edge between its
extreme contacts at least twice. As before, the projection cannot be longer
than C. This retains a penalty for unused gaps between contacts, which is lost
if one records only the number of used path edges.

## 3. Every selected forest gives a valid smaller graph

**Lemma 2.** For every nonempty subset S of E(T), simultaneously contract every
component of the selected forest `(V(T),S)`. The resulting simple graph G/S has
minimum degree at least three and exactly `|V(G)|-|S|` vertices.

**Proof.** Isometry implies that T is induced. Also every vertex outside T has
at most one neighbor in T. Two contacts at tree distance one would put a
selected-tree edge in a triangle; distance two would give a forbidden C4; and
distance at least three would give a two-edge shortcut, violating isometry.

The contraction blocks are connected subtrees of T and singleton vertices
outside T. There cannot be two original edges between two distinct subtree
blocks: those edges and the paths inside the two blocks would give a cycle
in T. There cannot be two edges from an outside singleton to one subtree
block, by the unique-contact observation. No other parallel-edge case is
possible. The only loops removed are the selected forest edges themselves.

For a subtree block U on k vertices, its degree after contraction is therefore

\[
 \sum_{v\in U}\deg_G(v)-2(k-1)\ge 3k-2(k-1)=k+2\ge3.
\]

Outside singleton degrees are unchanged. Since S is a forest, contraction
removes exactly |S| vertices. This is a strict reduction because S is nonempty.
QED.

This argument does not require S to be a matching. Adjacent selected edges
are allowed. For a path Q, its selected components are intervals.

## 4. The full-subset contraction theorem

**Theorem 3.** Under the hypotheses of Section 1, for every nonempty
`S subset E(T)` there is a simple cycle C such that

\[
 0<|S\cap E(C)|=g(|C|).                                 \tag{3}
\]

In addition, every selected component meets C in an empty set, one vertex,
or exactly one path. There is no selected component containing two separated
pieces of C.

**Proof.** By Lemma 2 and global minimum order, G/S has a simple cycle of dyadic
length `P >= 4`. Lift its edges to the original graph. At each visited
contraction block, join the incoming and outgoing endpoints by their unique
tree path. The path may have length zero if the endpoints coincide. Distinct
quotient vertices correspond to disjoint blocks and the quotient cycle visits
each only once, so the result is a simple cycle C in G.

The inserted edges are exactly the selected edges used by C. With
`s=|S intersect E(C)|` and `L=|C|`, we therefore have

\[
 L=P+s.
\]

Lemma 1 gives

\[
 s\le |E(C)\cap E(T)|\le L/2=(P+s)/2,
\]

so `s <= P`. Equality `s=0` would make C a P-cycle; equality `s=P` would make
C a 2P-cycle. Both contradict dyadic freeness. Hence

\[
 0<s<P,\qquad P<L<2P.
\]

Thus P is the largest power of two below L and `s=g(L)`. The way C was lifted
also gives the stated component compatibility. QED.

The existing matching theorem in `docs/CONTRACTION.md` works for arbitrary
admissible matchings throughout G. Theorem 3 extends the selection domain to
all edge subsets of one isometric tree. Neither theorem subsumes the other
without its additional structural assumptions.

## 5. Exact compatibility on a path

Specialize to an isometric path Q with edges indexed `0,...,d-1`. Let C be a
cycle of G. Record its path contacts including isolated contacts. The
components of the intersection graph `C intersect Q`, ordered along Q, are
paths or single vertices. Put

\[
 A=E(C)\cap E(Q).
\]

Between each two successive contact components there is a nonempty interval
`B_j` of Q edges not used by C. Call these the gap intervals. The sets A and
all the `B_j` are pairwise disjoint. Intervals outside the extreme contacts
are not gap intervals and impose no condition.

**Lemma 4.** The image of C after contracting S is a simple cycle precisely
when

\[
 B_j\not\subseteq S\quad\text{for every gap interval }B_j. \tag{4}
\]

The image then has length `|C|-|A intersect S|`.

**Proof.** If every edge of a gap is selected, its two distinct contact
components merge into one quotient vertex. The projected cyclic walk visits
that vertex in separated places, so it is not simple. Conversely, if each
gap retains an unselected edge, every selected interval contains contacts
from at most one C-intersection component. Its intersection with C is
therefore an interval subpath, possibly a singleton. Contracting these
disjoint subpaths leaves a simple cycle. The length drops exactly by the
number of selected cycle edges. The metric bound gives at most half the
cycle edges selected; when C is a triangle, no Q edge belongs to C by the
triangle restriction. Thus no eligible original cycle collapses below three
vertices. QED.

In particular, a candidate signature

\[
 \sigma(C)=(r,A,\{B_j\}),\qquad r=g(|C|)>0,
\]

with preceding power at least four, witnesses S if and only if

\[
 |A\cap S|=r,\qquad B_j\not\subseteq S\text{ for every }j. \tag{5}
\]

This is an exact characterization of which original cycles project to a
dyadic simple cycle. It is stronger than the raw hyperplane equation
`|A intersect S|=r`. A one-edge gap is the familiar selected-chord obstruction;
longer gaps are additional obstructions created by adjacent contractions.

For a path witness whose contact span is h, equations (2) and (3) also imply

\[
 2h\le P+r.
\]

The dimension here is the whole geodesic length d, not merely the size of
an alternating matching on it.

## 6. Joint witness obligations

### 6.1. At least d distinct rows, with representatives across all subset sizes

For an isometric tree T with d edges, every nonempty subset S must be covered
by a witness row `(r,A)` satisfying `|S intersect A|=r>0`. There must be at
least d distinct such rows, and hence at least d distinct witnessing cycles.
The cycle lengths need not be distinct.

For completeness, suppose there were m<d rows. Form

\[
 F(x_1,\ldots,x_d)=\prod_{i=1}^{m}
 \left(r_i-\sum_{e\in A_i}x_e\right).
\]

This polynomial has degree at most m, is nonzero at zero, and vanishes at
every other point of the Boolean cube. The alternating sum of a polynomial
of degree below d over that cube is zero: every monomial misses a variable,
and its terms cancel in that coordinate. For F only its nonzero value at
zero survives, a contradiction.

There is also a selection of d distinct rows, one witnessed on a subset of
each size `1,...,d`. To see this, take any collection J of subset sizes. If
the rows witnessed at those sizes numbered fewer than |J|, add the `d-|J|`
hyperplanes `sum_e x_e=j` for omitted nonzero sizes j. Fewer than d
positive-target hyperplanes would cover every nonzero Boolean point, again
impossible. This is Hall's condition for distinct representatives.

The Boolean covering argument is already present for matching cuts in
`docs/CONTRACTION.md`. The new ingredient here is that all subsets of T are
legitimate contractions, with the exact component compatibility retained.

### 6.2. A weighted bound retaining the gap obstructions

For a path Q, select each of its d edges independently with probability p,
where `0<p<1`. For a signature `(r,A,{B_j})`, put `a=|A|` and `b_j=|B_j|`.
Because A and the gaps are disjoint, its exact witness probability is

\[
 f_\sigma(p)=
 \binom{a}{r}p^r(1-p)^{a-r}\prod_j(1-p^{b_j}),             \tag{6}
\]

with value zero if r>a. Coordinates outside these sets are unrestricted.

Every nonempty selection must have a witness. Consequently, after deleting
duplicate signatures,

\[
 \boxed{\quad\sum_\sigma f_\sigma(p)\ge1-(1-p)^d
 \quad\text{for every }0<p<1.\quad}                       \tag{7}
\]

This is the union bound applied to the exact witness events. It provides a
usable necessary test when a complete family of possible signatures is
available. No completeness or upper bound on that family is asserted here.

As p approaches one, signatures with a nonempty gap or with r<a contribute
zero. Thus full contraction requires a witness using all its contacted Q
edges and having a single contact component, recovering the earlier
single-geodesic witness condition.

## 7. A nine-vertex control: raw rows can falsely pass

Take a theta graph with u-v branch lengths 1,4,5. Explicitly let

- the first branch be `u-v`;
- the second be `u-a-b-c-v`;
- the third be `u-d-e-f-g-v`.

Its only cycle lengths are 5,6,9, so it has no dyadic cycle. It is simple and
subcubic. Let `Q=a-u-v`; this is a length-two geodesic, and neither of its
edges lies in a triangle. Write its edges as e1=`a-u` and e2=`u-v`.

| Original cycle | Excess over preceding power | Used Q edges | Gap |
|---|---:|---|---|
| C5 from the 1- and 4-branches | 1 | e1,e2 | none |
| C6 from the 1- and 5-branches | 2 | e2 | none relevant |
| C9 from the 4- and 5-branches | 1 | e1 | e2 |

The raw rows `(1,{e1,e2})` and `(1,{e1})` cover all three nonempty subsets of
`{e1,e2}`. Nevertheless, when both edges are contracted, the quotient has
only C3 and C5 sharing the merged vertex. It has no dyadic cycle.

The apparent C9 witness fails because its gap e2 is selected. Its image is a
closed walk of length eight, consisting of the triangle and five-cycle, not
a simple eight-cycle. This is an exact small example showing that raw
hyperplane coverage can pass while the actual contraction condition fails.

This graph has minimum degree two, not three, and is not an Erdős–Gyárfás
counterexample. Its role is to demonstrate strictness of the compatibility
condition and catch an invalid lift.

## 8. A sharp dyadic-free control for the full geodesic cube

There is also an obstruction to obtaining a contradiction solely from the
full-subset witness conditions on one geodesic: they can all coexist in a
simple subcubic dyadic-free graph. The degree deficit is the explicit escape.

Fix d>=2 and a power of two P>=4d. Take a separate u-v path Q of length d.
In parallel build a series chain of `r=d-1` **vertex-disjoint C5 gadgets**.
In gadget j choose two junctions `a_j,b_j` whose two arcs have lengths two
and three. Join successive gadgets by one bridge `b_j-a_(j+1)`.

Join u to a_1 by a path of length `P+4-4d`, and join b_r to v by one edge.
These connecting paths have no other intersections. The C5 gadgets are not
attached individually along Q; Q meets the entire chain only at its endpoints
through the two common connecting paths.

The shortest route outside Q has length

\[
 (P+4-4d)+2(d-1)+(d-2)+1=P+1-d.
\]

Choosing j-1 long gadget arcs gives an outside route of length `P+j-d`, for
each j from one through d. Therefore every cycle containing Q has length
in `{P+1,...,P+d}`, and every such length occurs. Every cycle avoiding Q is
one local C5, because the outside graph is a chain of cycle blocks joined
by bridges. These are all cycles.

The graph has no dyadic cycle: five is not a power of two and
`P<P+j<2P`. It has

\[
 N=P+2d-1,\qquad m=P+3d-2,\qquad D=3N-2m=P+1.
\]

Exactly `2d-2` vertices have degree three; the other `P+1` have degree two.
It is 2-connected: begin with Q and the route using all short arcs, a simple
cycle, and add the long gadget arcs as ears. Adding a path between two
distinct existing vertices with new internal vertices preserves
2-connectivity.

Q is geodesic, since the only alternative u-v route has length at least
`P+1-d>d`. The same inequality prevents shortcuts between any two vertices
of Q.

For every nonempty selected edge set S of Q, put `j=|S|`. Choose the outer
cycle of length P+j. It contains every Q edge, so contracting S gives a
simple P-cycle. Every selected interval is traversed contiguously; there
are no gap obstructions.

The relevant distinct rows and signatures are exactly

\[
 (j,E(Q),\varnothing),\qquad j=1,\ldots,d.
\]

Thus the d-row bound is sharp, even within simple subcubic 2-connected
dyadic-free graphs. The weighted bound (7) is sharp as well:

\[
 \sum_{j=1}^{d}\binom dj p^j(1-p)^{d-j}=1-(1-p)^d.
\]

This graph is not a minimum-degree-three counterexample: its deficit is
P+1, which grows with d. It shows that witness coverage on one geodesic,
even with exact interval compatibility and all dyadic exclusions, does not
by itself supply the desired contradiction. Global degree saturation or
compatibility across different isometric trees must supply further input.

## 9. Reproduction and scope

Run from the repository root:

```sh
python3 -I research/contraction_next_20261215/contraction/verify_geodesic_subsets.py
```

The standard-library checker constructs the controls from exact adjacency
lists and enumerates their simple cycles. It verifies every nonempty selected
subset for the displayed short geodesics, compares the path-gap test with
actual cycle projection, and independently enumerates the quotient cycles.
Additional geodesics through the C5 chains exercise nonempty interval gaps.
The theta graph also checks all seven subsets of an isometric three-edge
star, a branched instance of the tree theorem.

For every signature it checks the weighted-count formula at probabilities
1/2, 1/3, and 2/3 using integer arithmetic. The complete receipt is
`geodesic_subset_checks.json`, including the verifier's SHA-256 digest.

The substantive new conclusion is Theorem 3 and its exact compatibility
version. The controls are not substitutes for a counterexample, and neither
the raw row count nor the probability inequality has been shown to fail in
an actual globally minimum counterexample. No unrestricted contradiction
has been obtained.
