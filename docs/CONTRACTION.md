# Simultaneous contractions in the full minimum-degree problem

This branch begins at `e7881308bf74d375198f9098f63f085a9deff232`.
The [Lean theorem](../Erdos64/Contraction.lean) is
`Erdos64.contraction_invariants`. The
[comparator target](../ContractionChallenge.lean) restates all five
claims using only Mathlib, with the exact cycle and edge-count
definitions. These are **necessary conditions** on a hypothetical
smallest counterexample. The full conjecture remains open here.

Let $G$ be a nonempty finite simple graph of minimum degree at least
three with no simple cycle of length $2^k$ for $k\ge2$. Assume no smaller
such graph exists. The comparison is by number of vertices against
**all** such graphs, including irregular and disconnected ones. Write
$g(L)=L-2^{\lfloor\log_2 L\rfloor}$ for $L\ge4$.
For a simple cycle $C$ we write $|C|$ for its edge count.

## One matching against all cycles

A matching $M$ is admissible when it is nonempty and no selected edge
belongs to a triangle. The encoding in Lean is the involution $f$ that
exchanges the endpoints of each selected edge and fixes other vertices.

**Claim 4.** For every admissible $M$ some simple cycle $C$ in $G$
satisfies
$$
 |C|\ge4,\qquad |M\cap E(C)|=g(|C|)>0 .
$$
The [stronger enumerated conclusion](../Erdos64/MatchingObstruction.lean)
also forbids a chord of $C$ in $M$.

1. Contract all selected edges. Two different edges between the same
   two blocks could share an endpoint only by a triangle containing a
   selected edge. If they have four endpoints, they give a C4 with the
   two selected edges. Thus degrees at singletons stay put. A contracted
   pair has degree the sum of its two degrees minus two, at least four.
   The [quotient](../Erdos64/MatchingQuotient.lean) is smaller and has
   a Mathlib simple cycle of power-of-two length $P\ge4$.
2. Choose the actual edge above each successive quotient edge. In
   every visited block keep the incoming endpoint, then append the
   outgoing endpoint precisely when it differs. Consecutive endpoints
   within a block are joined by its selected edge. The edges between
   blocks are the chosen original edges, including the return. Disjoint
   blocks and distinct quotient vertices give distinct positions before
   return. The [enumeration](../Erdos64/PairRing.lean) and
   [count](../Erdos64/MatchingLift.lean) show that exactly $P$ steps
   are outside the matching. Neither endpoint of an extra matching
   chord can be identified with a different visited block.
3. The lifted length $L$ is between $P$ and $2P$, inclusive. Equality
   at either end contradicts dyadic freeness. Thus $P$ is exactly the
   lower power at $L$, and the number inserted is $L-P$. The
   [edge-count proof](../Erdos64/CycleCut.lean) realizes **all**
   matching counts on the same Mathlib walk using its set of undirected
   edges. No orientation or closing-step adjustment is implicit.

The single-edge case is the contraction argument of
[Ducoffe and Dumitru, Lemma 2.1](https://arxiv.org/abs/2609.28594).
The full result uses no external graph census or order bound.

## One selection across the even witnesses

If the matching is a cut, the cycle crosses it evenly. Hence $L$ is
even and the excess is at least two. In particular one must still
exclude even lengths such as 6, 10, 12, 14, 18 and so on, with their
respective intersection counts. A [shortest cycle](../Erdos64/MatchingBoundary.lean)
all of whose vertices are cubic supplies a matching cut. An outside
vertex adjacent to two of its vertices would shorten the cycle if its
length is at least five. For a triangle such an attachment gives C4.
Each cycle vertex has just one exit. This also works with high vertices
off the cycle.

**Claim 5.** Let $M_1,\dots,M_d$ be nonempty cuts, with disjoint edge
sets and with their entire union a matching. For each even cycle form
its row
$$
 R(C)=(g(|C|), |E(C)\cap M_1|,\ldots,|E(C)\cap M_d|).
$$
For **each** size $j=1,\dots,d$ one can select a $j$-element index
set $S_j$ and a simple even cycle witnessing its union, such that
**all $d$ rows are distinct**. The sets need not be nested. This is
a constraint on the joint behavior of the cycles, beyond the existence
of a witness for each cut separately.

Here is the selection argument implemented in Lean.

* The symmetric difference of the chosen sides has precisely the union
  of their cut edges since each edge crosses at most one cut. Thus a
  nonempty selection is a matching cut. For binary coordinates $x_i$
  recording selection, each witness row $(r,w)$ satisfies
  $r>0$ and $\sum_i w_i x_i=r$.
* To block every nonzero binary point requires at least $d$ distinct
  positive-target equations. Otherwise the product of their affine
  differences has degree below $d$, is nonzero at zero and vanishes
  on the rest of the cube. Its alternating sum over the cube vanishes,
  since every monomial misses some variable. Only the value at zero
  survives, a contradiction. [CutPacking](../Erdos64/CutPacking.lean)
  proves this form of the Boolean hyperplane bound directly by finite
  differences. The bound is the classical Alon–Füredi phenomenon.
* For any collection $J$ of sizes, retain only witness rows that occur
  at those sizes. Cover omitted sizes with the $d-|J|$ equations
  $\sum_i x_i=j$ for $j\notin J$. The preceding bound gives at least
  $|J|$ retained rows. This is Hall's condition.
  [LayerSelection](../Erdos64/LayerSelection.lean) applies Mathlib's
  finite marriage theorem. The representative cycles must be different,
  because a single cycle has only one row.

Conversely if some collection of sizes has a complete list of fewer
rows than sizes, [CutFamily.escape](../Erdos64/SimultaneousCuts.lean)
supplies a **single** nonempty selection defeating every witness.
The cycle in the stronger obstruction must also avoid selected chords.
To defeat even the raw intersection equation, it suffices to make the
list complete without filtering chords. No shortage is asserted
unconditionally. See [packet 006](../research/boundary006/README.md)
for the packing theorem, tests of both outcomes, and failure of any
fixed cutoff to justify that inference.

## Paths and neighborhoods

**Claims 1 and 2.** Any two distinct vertices $a,b$ have a simple
path of power-of-two length, allowing length two. A power at least
four can be required when **every common neighbor has degree at least
four**, including when there is no common neighbor.

[Identify the two vertices](../Erdos64/PairIdentification.lean).
They have at most one common neighbor by C4-freeness. If they are
adjacent the merged degree is at least $3+3-2-1=3$, and otherwise it
is at least five. Only a common neighbor can lose degree, and the
stronger hypothesis leaves its degree at least three. A dyadic cycle
in the smaller simple graph must visit the merged vertex and use
attachments to different preimages, since otherwise it was already a
cycle in $G$. Opening it yields the required simple path. In the
remaining case there is a length-two path through a cubic common
neighbor. Thus at most three unordered pairs per cubic vertex need
the shorter allowance, regardless of the maximum degree.

**Claim 3.** Through every vertex $v$ there is a simple cycle of
length $2^k+2$ with $k\ge2$ on which $v$ has no chord. Contract
$N[v]$. An outside vertex has at most one neighbor inside, or there
is a C4. Neighbors of $v$ span a matching and isolated vertices,
again by C4-freeness. Each therefore has an exterior neighbor,
distinct for different neighbors of $v$. The quotient still has
minimum degree three. Its forced cycle uses two different attachment
points in the neighborhood. Join them via $v$ for the two extra
steps. All other vertices are outside the closed neighborhood.
The [Lean proof](../Erdos64/StarContraction.lean) roots the walk at
$v$ and checks the precise range of nonadjacency. The
[many-center version](../research/boundary006/STARS.md) is written.

## Where the argument stops

Contracting a matching proves that **every** admissible matching in
a minimum counterexample is blocked. Proving the contrary under those
same assumptions would settle the problem. Restating that goal as a
selection condition does not supply the needed bound. The main open
step is to use dyadic freeness at *all* scales to limit which rows
can coexist. In particular, two internally disjoint simple paths of
the same dyadic length at least two between the same endpoints would
give the forbidden simple cycle. Counting paths independently discards
this simultaneous restriction.
