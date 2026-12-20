# A sibling-preserving matching cannot be completed

Take two nonempty finite disjoint families of cherries, meaning
disjoint two-edge
paths with their ends called leaves and their middle called a parent.
Join the two leaf sets by two edge-disjoint perfect matchings. Suppose
**one** matching sends every pair of siblings to a pair of siblings.
The other matching can be arbitrary.

**Theorem.** The resulting graph contains a simple cycle whose length
is a power of two. Only the parents, leaves and matching edges are
used. This applies to any two complete binary trees of equal height
at least one with such a cubic repair at the leaves. No bound on the
number of leaves is needed.

This uses the [packet 010 hexagon method](../boundary010/hexagon/README.md),
including the arithmetic of the two choices at each hexagon. The
distinction is that every hexagon here can have two opposite corners
of degree two. There is just one available exit at each prescribed
distance one or two. The rule below sometimes takes two consecutive
distance-one exits to avoid an immediate return.

## A graph of hexagons

Use the first matching to label the two copies of each leaf by
A_x and B_x. Siblings on either side have labels x and s(x), where
s is a fixed-point-free involution. The second matching joins
A_x to B_g(x), for a permutation g without fixed points. For each
sibling pair the two parent paths and the two first-matching edges
form a hexagon. These hexagons are vertex-disjoint. Contract them,
retaining the second edges as directed arcs from their A to their
B ends. Traversing an arc forward uses g on indices, backward uses
its inverse.

We can exclude three immediate successes, valid also with g inverted
by exchanging the two sides.

* If g(x)=s(x), the second edge and the first edge at s(x) close
  the two-edge path through the A parent to a square.
* A two-cycle of the permutation gives a square in the two matchings.
* If g sends a sibling pair onto a sibling pair, the two arcs between
  the distinct hexagons give an eight-cycle. In the source hexagon
  join the A leaves by their two-edge path, and in the target join
  the B leaves by the other four-edge path around its hexagon.

Thus the contracted graph has no loop. Two distinct arcs may still
connect the same hexagons in opposite directions.

## Walking until the first repetition

Start with any forward arc and record its two hexagons. At a subsequent
arrival let x be the index of the leaf reached, and h be g or its
inverse according to the current direction. There are two moves.

* A straight move uses the other side at index x and continues to
  h(x), keeping direction h.
* A turn uses the same side at index s(x) and goes to h⁻¹(s(x)),
  changing direction to h⁻¹.

Write F(x,h) for the equality h²(x)=s(x). Take a straight move if
F(x,h) holds or if the preceding move was a turn. Otherwise turn.
Treat the initial arc as preceded by a straight move.

There are no consecutive turns and never three consecutive straight
moves. Indeed two consecutive straight moves require F at the second.
But F(x,h) and F(h(x),h) together imply h(s(x))=s(h(x)), excluded
by the sibling-pair test.

No move returns immediately to the preceding hexagon. For a turn
such a return would send a pair of siblings onto a pair of siblings.
For a straight move from x the previous leaf index along the incoming
arc was y=h⁻¹(x). A return means h(x)=y, the excluded two-cycle,
or h(x)=s(y), namely F(y,h). If the straight move was chosen by
F(x,h), the latter is impossible by the preceding paragraph.
Otherwise the previous move was a turn at some z in direction h⁻¹.
Then y=s(z) and F(y,h) says h²(s(z))=z, equivalently F(z,h⁻¹).
That turn could not have been taken.

Stop at the first repeated hexagon. Between its two visits is a
simple contracted cycle with p ≥ 3 arcs. The p−1 internal transitions
follow the rule, while the last connection at the repeated hexagon
is free. If none of the internal transitions is a turn, then p=3
and the second straight move required F. Starting this cycle at
index y, it reaches h³(y) in the same sibling pair. A return to y
would imply h⁴(y)=h(y)=s(h²(y)) by F at h²(y). This gives an
excluded sibling arc. Thus it reaches s(y). The two short straight
moves cost one each and the closing path between opposite sides
of different indices costs three. With the three arcs this gives
an eight-cycle.

## Lifting a cycle with a turn

At any hexagon on the cycle the two incident arcs meet distinct
leaves. The two possible paths within that hexagon have lengths

| Connection | Number | Lengths |
|---|---|---|
| Opposite sides, same index | a | 1, 5 |
| Same side, different indices | b | 2, 4 |
| Opposite sides, different indices | c | 3, 3 |

Only the free closing connection can be of the third type, so c ≤ 1.
The second type changes direction, hence b is even and now b ≥ 2.
All choices give simple cycles, since the hexagons are disjoint and
each is used once. Counting the p=a+b+c arcs gives every even length
from

    L = 2a+3b+4c      through      U = 6a+5b+4c .

Indeed the b independent increments of two fill all even gaps
between the choices of increments of four.

If c=0, separation of turns along the internal transitions gives
b ≤ a+2 including the closing connection. Thus U−2L=2a−b ≥ −2.
If c=1, all b turns are internal, so a ≥ b−1. When b ≥ 4 this gives
U−2L=2a−b−4 ≥ −2. When b=2 the same holds for a ≥ 2. The remaining
case a=1,b=2,c=1 has interval [12,20] containing sixteen.
In every other case the least power of two at least L is at most
2L−2, since L is even. This proves the theorem.

This does not treat arbitrary pairs of matchings that preserve no
common sibling labeling. It also does not cover the long intermediate
paths in [RIGID.md](RIGID.md) without further hypotheses.

## Independent checks

Run `python3 -I check_cherries.py`. For 2,4,6,8 leaves per side the
program tests all 1,9,265,14833 derangements respectively. It also
tests 1,000 seeded examples at each of 10,16,32,64,128 leaves per
side after discarding the three immediate cases. It constructs the
actual cycle, checks all vertices distinct, checks every edge
including the closing edge and verifies the power length. This is
a finite test of the written argument, not a Lean formalization.
