# A sharp obstruction to joining two-terminal pieces along a K₄ subdivision

All graphs are finite and simple. Lengths count edges, and a dyadic
cycle is a simple cycle of length a power of two at least four.

## Result

Let B be a graph. For each edge e choose an integer w(e) ≥ 4. Suppose
we can replace e by a simple path of **each** integer length in

    [w(e), 2w(e) − 1].

The choices must combine into a simple cycle whenever the base edges
form one. For example, it suffices that edge replacements have private
interiors disjoint from the base vertices.

**If B contains any subdivision of K₄ using at most 20 edges in total,
some simple cycle lifts to a dyadic cycle.** The bound 20 is best
possible for this interval calculation. More generally, if all w(e)
are at least m for a power of two m ≥ 4, the bound is 4m + 4 edges.

### Application to two-terminal constructions

A two-terminal piece has distinct terminals of degree two and all other
vertices of degree at least three. Assume its simple terminal paths
supply all lengths in [d, 2d+1] for some integer d ≥ 2. The piece,
d and the path choice may vary independently at every occurrence.
This is the interval regime of [packet 008](../boundary008/routes/JOINS.md).

Take fresh vertices forming the vertex set of a nonempty simple base
graph B of minimum degree at least three. For each edge put a chain
of k ≥ 1 disjoint pieces between its two ends. Use one edge at each
end of the chain. Internally join consecutive pieces by a single edge
or identify the consecutive terminals. Use each terminal for just
one connection. If t of the k−1 internal connections are edges,
the possible lengths include the full interval from

    w = Σ dᵢ + t + 2     to     2 Σ dᵢ + k + t + 2 = 2w + k − t − 2.

The upper endpoint is at least 2w−1 and w ≥ 4. Hence a base with
**at most 18 vertices** cannot give a counterexample, regardless of
the number or orders of the pieces, or the degrees of the base or
piece interiors. With dᵢ ≥ 14, we have w ≥ 16, so **at most 66
base vertices** suffice. The same local test applies in arbitrarily
large bases with a sufficiently small K₄ subdivision. These counts
bound the base only. The argument uses no finite-order certificate.

Indeed every finite simple graph of minimum degree at least three
contains a subdivision of K₄. Here are details. Pass to a connected
component. If it has a cut vertex, a leaf block is 2-connected and
has all but at most one vertex of degree at least three within the
block. A single bridge cannot be a leaf block by the degree condition.
Starting in that block or in the whole 2-connected component, allow
at most two exceptional vertices, adjacent if there are two. At a
separating pair u,v choose a component of its deletion containing no
exceptional vertex. This exists since any surviving exceptions lie
together. Keep it with u,v and add uv if missing. This is a smaller
2-connected graph with only u,v possibly exceptional. To see
2-connectivity, paths after any one vertex deletion in the old graph
can shortcut excursions through omitted components via uv. If one
of u,v was deleted no excursion is needed. The new edge, if needed,
can be realized by a path through an omitted component because both
u and v touch each component. Hence a subdivision in the smaller
graph lifts. Each step retains at least one nonexceptional vertex of
degree at least three, so terminates at a 3-connected graph of order
at least four. Delete one vertex and take a cycle in the remainder,
which has minimum degree at least two. Three disjoint paths from the
deleted vertex to distinct points of that cycle, internally disjoint
from the cycle, exist by the fan lemma. This gives the subdivision.
A subdivision on n vertices has n+2 edges.

## Proof of the interval obstruction

Write S for the number of edges of the chosen K₄ subdivision, and
assume S ≤ 4m+4. There are four cycles from triangles and three from
quadrilaterals. For each of these seven cycles C write k(C) for its
length in B and W(C) for its sum of edge weights. By independent
path choice all integers from W(C) to 2W(C)−k(C) are available.

Assume no such interval contains a power of two. For each cycle,
let P(C) be the largest power below W(C). Avoiding the next power
2P(C) forces the positive integer error

    δ(C) = W(C) − P(C)       to satisfy       1 ≤ δ(C) < k(C)/2.

Since W(C) ≥ m k(C), each power is strictly above (m−1/2)k(C)
and hence above 2m. Each is therefore a multiple of 4m.

Index the four triangles by the omitted branch vertex i, writing
them as Tᵢ. For distinct i,j their common arm is the path joining
the two remaining branch vertices. Deleting that shared arm from
their union leaves the quadrilateral Qᵢⱼ. Each arm occurs twice
among the triangles and twice among the quadrilaterals. Thus the two
sums of W agree and the two sums of k both equal 2S.

The four triangle errors sum to a number in [4,S−2]. The three
quadrilateral errors sum to a number in [3,S−2]. Their difference
is a multiple of 4m of absolute value at most S−5 < 4m. So the
error sums agree, and so do the power sums. The common error sum
is **even**, since the triangle weights count every arm twice.

Take i minimizing P(Tᵢ). As j ranges over the other three indices,
Qᵢⱼ ranges over all three quadrilaterals. For at least one j,

    P(Qᵢⱼ) > P(Tⱼ) ≥ P(Tᵢ).

Otherwise summing would omit the positive P(Tᵢ) from the equal
power totals. The larger power is at least the sum of the other two.

Let X be the common arm of Tᵢ,Tⱼ, of length x and weight U. Write
y for the length of the opposite arm. The two triangles have total
length S + x − y. Using the power inequality gives

    2mx ≤ 2U = W(Tᵢ) + W(Tⱼ) − W(Qᵢⱼ)
             ≤ δ(Tᵢ) + δ(Tⱼ) − δ(Qᵢⱼ)
             ≤ (S + x − y − 4)/2.

Thus (4m−1)x + y + 4 ≤ S ≤ 4m+4. Since x,y ≥ 1, equality holds
throughout, x = y = 1, S = 4m+4 and δ(Qᵢⱼ) = 1. Also the two
indicated triangle errors sum to 2m+1. The other two quadrilaterals
have total length S+2, so their error sum is at most S/2 = 2m+2.
Consequently the common error sum is at most 2m+3 and, because of
the remaining two positive triangle errors, at least 2m+3. This
is odd, a contradiction.

## Arithmetic control at 21 edges

Name arms by the two triangles using them. For each listed arm use
weight four on every edge except its last, assigning the remainder
of the total there.

| Arm | 01 | 02 | 03 | 12 | 13 | 23 |
|---|---:|---:|---:|---:|---:|---:|
| Length | 1 | 4 | 4 | 4 | 6 | 2 |
| Total weight | 4 | 32 | 32 | 32 | 33 | 65 |

All edge weights are at least four. The seven lifted intervals are

    [68,127]  [129,248]  [69,127]  [133,255]
    [130,248] [134,255]  [129,240].

They all miss powers. This is a limitation of the interval hypothesis
alone. No actual dyadic-free two-terminal pieces with the specified
intervals are supplied, and this subdivision has vertices of degree
two. It is not a counterexample to Erdős–Gyárfás. The test does not
handle arbitrary additional junctions between interiors, missing
interval lengths, or every larger base.

## Independent checks

Run `python3 -I check_chain_k4.py`. The check considers 38,760 ordered
positive arm-length assignments of total at most 20, reducing by branch
vertex permutations to 1,985. It tests 2,481,997 error tuples after
the sum and parity conditions, allowing arbitrary powers consistent
with the necessary shared-arm inequality. None survives. It also
builds the 21-edge control, enumerates all its simple cycles, and
computes the seven exact sumsets by independent integer addition.
The general proof above is written and does not depend on this check.
No Lean formalization or unrestricted resolution is claimed.
