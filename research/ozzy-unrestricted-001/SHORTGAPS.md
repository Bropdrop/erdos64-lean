# Simultaneous prescriptions at consecutive singletons

Use the two-deficit minimum H with terminals x,y. Assume every
power-length x,y path (allowing two) has the same length P and
that any vertex common to two appears at the same position.
This holds in particular when they are all shortest.
There is at least one by the spanning
lemma. A common neighbor would give a unique path of length two by
square exclusion, contradicting the one-edge avoidance lemma. Thus
x,y have disjoint neighborhoods.

Layer i consists of the vertices appearing at position i from x
on these paths. Include x,y as singleton layers. A gap is
the difference d of consecutive singleton indices. At the two
ends s,t of a gap, the facing degrees count the edges going into
the gap along selected paths.

**Consequences.**

* P is at least 16. The first and last gaps are each at least five.
* A gap of three has equal facing degrees, both at least three.
* If a gap of five has a facing degree of two, its other facing
  degree is at least four. In particular an end gap of five
  requires a singleton of degree at least seven.
* If the maximum degree is four, all gaps are at least six.

## Two edge deletions

Use only the edges of selected paths, directed in increasing layer
order. A gap of one is impossible by one-edge avoidance. In a
longer gap there are two internally vertex-disjoint directed s,t
paths by [the layer lemma](LAYERS.md), since no intermediate layer
is a singleton. They give a 2d-cycle, so d is a nonpower and at least
three. In particular there is an internal singleton, as P is a
power. Every internal singleton has both facing degrees at least
two, hence degree at least four.

Identify x and y to a vertex w and call the result F. There are no
parallel edges. The graph has order n−1 and minimum degree at least
three, with w of degree four. Every dyadic cycle in F opens at w
to a power-length x,y path, since a cycle avoiding w or using two
incidences of just one terminal would exist in H. Thus every such
cycle opens to a selected path. Deleting two different edges at a
vertex of degree at least five costs at most two deficit. This
explains why every internal singleton of degree at least five
has both facing degrees at least three.

More importantly, s and t have **distinct** images in F, since a
gap does not cover the full length. Both images have degree at least
four. Delete any one facing edge at each. The total deficit increases
by at most two, so minimality yields a dyadic cycle, hence a selected
path avoiding both edges. In particular, if the left facing degree
is two, each prescribed left edge must work with at least two
different right edges.

## The two short gaps

At d = 3 each first neighbor of s can be joined to only one last
neighbor at t or there is a square through t. The converse holds
too, so the facing sets match bijectively. The two-deletion rule
excludes degree two.

At d = 5 with left facing degree two let a₁,a₂ be the first
neighbors of s. Each reaches at least two last neighbors of t.
For every possible pair of first and last neighbors choose one
selected route through that pair, writing it s,aᵢ,u,v,b,t.

For a fixed aᵢ all these routes use a single uᵢ. Indeed the two
length-four paths from aᵢ to t for distinct b's must meet internally
to avoid an eight-cycle. They cannot share v since the two b's
would give a square with t and v. Thus u agrees. The representatives
u₁,u₂ are distinct by square exclusion through s. Similarly a
last neighbor b reachable from both rows has one common vertex v_b
on the chosen routes, by the reversed argument. For a b reached
from just one row, define v_b using its one chosen route. These v_b
are distinct across b by square exclusion through t.

The two rows cannot have a common b. If they do, choose another
last neighbor c for row one and e for row two. If c=e there is a
square through u₁,v_b,u₂,v_c. Otherwise there is an eight-cycle

    t,c,v_c,u₁,v_b,u₂,v_e,e,t

Hence there are at least four last
neighbors, proving the claim. The endpoint gaps cannot be three,
since the terminals have degree two. Thus P ≥ 10 and as a power
P ≥ 16. If the endpoint gap is five, its inner singleton has at
least four backward and two forward neighbors (or vice versa),
so the higher-degree rule raises the smaller count to three.

This argument is conditional on a single common length and alignment.
It neither proves that condition nor settles the surviving gaps.

## A bounded check at gap six

Suppose both facing degrees are two. All four pairs can be chosen.
Take one selected route per pair, in row-major order. In a six-edge
gap one can make these four choices without a common interior
vertex. At layer two a common vertex gives a square through s,
and likewise at layer four through t. If all four routes agree in
layer three, change one of them using a selected path through any
other vertex of that layer. Its first and last neighbor pair tells
which route to replace.

Run `python3 -I check_six_gap.py`. The program considers the 15
partitions of four routes independently in each of layers two,
three and four, excluding a single block. It enumerates simple
cycles in the union and rejects all lengths four, eight and sixteen.
Only four patterns survive. Label equal vertices by equal digits
within one layer, assigning fresh digits in order of appearance.

    0012 0012 0123
    0122 0122 0123
    0123 0102 0102
    0123 0121 0121

Thus up to row and column swaps and reversal, one row shares its
route through layer three, the other splits immediately after its
first vertex, and all four paths are distinct at layer four. This
classifies the chosen four paths only. Further edges can occur in
the selected path subgraph or in H.

## Reusing the six-edge gaps

Each of these four patterns offers simple s,t paths of lengths
6,10,14, as checked by the same script. This can also be seen in
the first pattern. Let a denote the first row's shared layer-three
vertex and b the second row's layer-one vertex. They are linked
to each of the two last neighbors by arms of lengths two and four,
respectively. For the ten-edge path go from s to b, along a four-edge
arm to one last neighbor, back in two steps to a, out in two to the
other last neighbor, and on to t. For fourteen start from s to a
in three steps and interchange the two kinds of arms. The other
patterns are relabelings or reversals.

Suppose there are g gaps of length six with both facing degrees
two. Their interiors use disjoint layer intervals, so the choices
combine to give every terminal path length

    P + 4j,   0 ≤ j ≤ 2g.

In particular g < P/8. Otherwise one can choose fourteen at P/8
of those gaps and six at the rest, using selected paths elsewhere.
This gives a path of length 2P contrary to the hypothesis. This
last contradiction rules out such selected path configurations,
without asserting a dyadic cycle in H from a longer terminal path.
