# Counting several choices through a region on a separator

Let H be a finite simple dyadic-free graph, where a dyadic cycle has
length a power of two at least four. Let X have t ≥ 3 vertices, and
let K₁,…,Kₛ be nonempty disjoint sets outside X. Assume the two-deficit
bound D(t), meaning that every nonempty simple graph of order at most
t with total positive deficit from degree three at most two contains
a dyadic cycle. All hypotheses hold for any proper X of this size in
a packet 048 minimum. The Kᵢ need not be connected.

At level j ≥ 1 let Rᵢⱼ be the simple graph on X consisting of pairs
joined by a simple path of length 2ʲ whose interior lies in Kᵢ.
Count a nonempty Rᵢⱼ once and give it a second count if it contains
an odd cycle. Then for every level

    Σᵢ ( [Rᵢⱼ nonempty] + [Rᵢⱼ nonbipartite] ) ≤ 2t − 3.         (1)

The bound is 2t − 4 if two positions have no available pair between
them at this level. It is also 2t − 4 for every t ≥ 5.

## Proof

At a fixed level, from every nonempty Rᵢⱼ offer the choices of
selecting nothing or one edge. For an ordinary count offer just one
edge. For a double count offer the edges of one odd cycle. Each set
of choices includes the empty choice. No edge is offered by two
regions, since equal paths in length between the same two positions
would give a dyadic cycle by disjoint interiors.

Any joint selection yields a simple graph Q on X. A dyadic cycle in
Q would lift, multiplying its length by 2ʲ, since each region is used
at most once. In particular Q contains no nonempty subgraph of
deficit at most two by D(t).

For a choice of region i put xᵢᵥ = 1 if the selected edge has end v,
and zero otherwise. Over F₂ put Lᵥ = Σᵢ xᵢᵥ and Bᵥ = Σ_{i<k} xᵢᵥ xₖᵥ.
At all positions except two use the factor 1 + Lᵥ + Bᵥ, which
vanishes at selected degree one or two. Omit the factor at a,
and use 1 + Lᵦ at a different position b, forcing even degree there.
The product is nonzero only for the all-empty selection. Indeed,
discard isolates. All active vertices except a and b have degree at
least three, and active b has degree at least two. If a has degree
one, peel it, losing at most one more unit at its neighbor. A
nonempty graph remains since a single edge could not have passed
the other endpoint's factor. In all cases a nonempty selection
would yield a nonempty graph of deficit at most two.

The sum of the product over all choices is therefore one.
Each ordinary region has two states, so a monomial omitting it
sums to zero. A double region has an even number of states, and
each xᵢᵥ is one on zero or two states, so a monomial using fewer
than two factors from this region also sums to zero. Some term
must therefore have degree at least the left side of (1). The
product has degree at most 2t − 3, proving (1).

If ab is not offered, omit both factors at a,b. Peel any leaves
among those two positions. They cannot touch each other, and
each costs at most one deficit at some other vertex. The result
again has deficit at most two and is nonempty. This gives 2t − 4.

## Ruling out equality from five positions on

Suppose t ≥ 5 and equality holds in (1). The offers must cover the
complete graph, by the omitted-pair argument. Color each offered
edge by its region. There are s₁ singleton colors and r colors
forming odd cycles of lengths k₁,…,kᵣ. No square has four different
colors, since that would lift to a dyadic cycle. Thus

    s₁ + 2r = 2t − 3,     s₁ + Σ kᵢ = binom(t,2),
    3 binom(t,4) ≤ Σ kᵢ(t + kᵢ − 6).

Indeed each k-cycle has k adjacent edge pairs, each in t − 3
squares. It also has k(k − 3)/2 disjoint edge pairs, each in two
squares. The inequality follows by counting all squares via a
repeated color. Since kᵢ ≤ t, the right hand side is at most
(2t − 6) binom(t,2), giving t ≤ 10.

The singleton edges cannot contain a simple three-edge path.
Closing one with any edge would give four colors. Nor can they
contain a triangle. Each outside vertex must have equal colors
on the edges to any two vertices of that triangle, by using the
two-edge singleton path between them. This would give three edges
of one color at one position, impossible. The singleton graph
is therefore a forest of stars. Each vertex has singleton degree
of parity t − 1, as all other colors contribute even degree there.
Since s₁ is odd the forest has a leaf, ruling out odd t.

For t = 6,8,10 every singleton degree is odd, giving s₁ ≥ t/2.
Since s₁ is odd, at t = 8,10 one has s₁ ≥ 5. Also kᵢ ≤ t − 1.
Thus the right hand side of the square inequality is at most
(2t − 7)(binom(t,2) − 5), giving 207 < 210 at eight and 520 < 630
at ten. At six, the square count requires 45 ≤ 5(15 − s₁), leaving
s₁ = 3 or 5. The first value requires three odd cycle lengths
summing to twelve, impossible. Thus s₁ = 5.

A forest with five edges on six vertices is connected, so the
singleton edges form one star. For any leaf the edges to the other
four leaves must all have the same color, again by the two-edge
singleton path between each pair of those four leaves. This is
impossible and proves the improvement.

## Consequence of the return lemma

Assume each Kᵢ has exactly three edges to its exterior, all going to
X, and all vertices of Kᵢ have degree at least three in H. Assume
D(|Kᵢ|+1), automatic in the same minimum. By the boundary-edge
deletion lemma in DEVINE.md every two of the three incidences support
a return in Kᵢ by deleting the third. The three exterior ends are
distinct and their three pairs all occur. Put
L = floor(log₂(1+maxᵢ |Kᵢ|)). A region either contributes at two
or more distinct levels, or contributes a triangle at its only level.
Consequently

    2s ≤ (2t − 3)L,   improved to 2s ≤ (2t − 4)L for t ≥ 5.

This argument also works for arbitrary disjoint regions with a
triangle in the union of their return graphs over all levels. It
does not assume that paths from one region are simultaneously usable.
An odd cycle in that union likewise suffices for both bounds.
Packet 041 levels counts a uniform choice of disjoint paths and
also treats adjacent cost options for fixed pairs. Here the alternatives
from one region may change both endpoints and intersect one another.

A direct triangle requirement for arbitrary larger cuts would fail.
For example take K a five-cycle, and attach each vertex to its own
distinct outside leaf. R at level two is a five-cycle on the leaves
and all other levels are empty. The odd-cycle count still applies.
This is a local test, not an example of the forbidden global minimum.

## Independent test

Run `python3 -I check_packing.py`. The test enumerates all labelled
systems of singleton and odd-cycle offers on three through six
positions, up to permutation of the regions and ignoring empty
offers. It rejects exactly the systems admitting a square using
four distinct regions. Each actual collection reduces to a surviving
system with unchanged score. The test also checks D(t) on these
orders directly (orders one and two cost at least three deficit).
It does not classify which offer systems occur inside a global minimum.

| t | Systems tried | No four-color square | Largest score |
|---|---:|---:|---:|
| 3 | 9 | 9 | 3 |
| 4 | 96 | 86 | 5 |
| 5 | 2934 | 1661 | 6 |
| 6 | 306288 | 59424 | 8 |

The bound 2t − 3 is sharp at t = 4. On positions 0,1,2,3 take one
new center adjacent to 0,1,2 and three other new vertices subdividing
the edges from 3 to 0,1,2 respectively. Take each new vertex as one
region. All cycles have length six, and at level one the score is
2 + 1 + 1 + 1 = 5. The test checks the full cycle spectrum.
