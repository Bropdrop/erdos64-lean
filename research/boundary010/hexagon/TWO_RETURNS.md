# The obstruction without bipartiteness

Take a finite nonempty collection of disjoint hexagons. Suppose every
corner has a link to another hexagon in the collection, except in one
designated hexagon where a single link suffices. Allow parallel links
between hexagons, repeated contacts, arbitrary further edges and
arbitrary degrees. There is no bipartiteness hypothesis.

**Theorem.** Either the graph has a simple dyadic cycle, or the
collection contains a ring of the following form. Use distinct
hexagons arranged cyclically with one specified link between each
consecutive pair. A two-hexagon ring uses two different links. Count
turns by the shorter distance on the hexagon between arrival and
departure. The ring has no coincident contacts and has one of five
profiles.

| Number of hexagons | Distance 1 | Distance 2 | Distance 3 | Minimum length | Maximum length |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 0 | 1 | 6 | 10 |
| 3 | 0 | 2 | 1 | 10 | 14 |
| 6 | 2 | 2 | 2 | 18 | 30 |
| 6 | 1 | 4 | 1 | 18 | 30 |
| 12 | 4 | 6 | 2 | 34 | 62 |

Consequently if there is at most one link per pair and the simple
quotient has no cycles of lengths 3, 6 or 12, the conclusion of
Erdős 64 holds. One can instead forbid just the indicated turns.
The link condition is essential in this proof. For a nonbipartite
graph with a hexagon factor, a third neighbor could be a chord.

## Two odd returns

Use the [alternating path](README.md) starting in the designated
block, prescribing distance two at odd indices and one at even
indices. At the last block take one link from each of the two allowed
exit corners. These corners are distance two apart. Both targets
are on the path by maximality, **including the possibility of the
predecessor**. Either closing link gives a ring, using a different
edge from the incoming one even for an immediate return.

All choices of arcs on a given ring give the same parity. Suppose
there is no dyadic cycle. For a return to any block strictly before
the predecessor the length calculation of the alternating path shows
the lift must be odd. That calculation only needs the parity of the
sum itself. For an immediate return, if the lift is even, distance
two at the endpoint would give a square or an eight-cycle by the
local two-link test. Distance one there forces distance one or three
at the other block, giving a square or the first row of the table.

We may therefore assume both returns give odd lifts. They must
have different targets. Otherwise the two closing distances at that
target from its departure contact have the same parity, as the
other turns have identical weights. So the contacts there are at
even distance from one another. The two links then give a square or
eight-cycle by the same local test.

Write the two indices as $s<u<t$. Take the path from $v_s$ through
$v_u$, then the two closing links via $v_t$ back to $v_s$. This ring
has an **even** lift. Indeed modulo two its length is the sum of the
two return lengths. Common links cancel, and in a hexagon the parity
of an arc is the difference modulo two of the alternating colors at
its ends. At each changed turn this cancels the shared contact, even
when the two remaining contacts coincide. The ring consists of
distinct blocks, so using a simple arc or one corner at each block
produces an actual simple cycle.

## The four remaining profiles

There are $k=u-s-1$ prescribed interior turns in alternating order
and two unrestricted turns. At the last block the turn has distance
two. For turn distances $0,1,2,3$ the weights are respectively
$\{1\},\{2,6\},\{3,5\},\{4\}$. Thus all even lengths between
the minimum $L$ and maximum $U$ occur. One increment of two is
available, and all other nonzero increments are two or four.

With $a,b$ the counts of distances one and two among the interior
turns, we have
$$
 U-2L\ge 2a-b-1-8.
$$
Here the last turn contributes $-1$ and each unrestricted turn
contributes at least $-4$. For $k\ge17$ we have $a\ge8$ and
$b\le a+1$, hence $U\ge 2L-2$. This forces a power of two.

For $0\le k\le16$ the [checker](check.py) starts with zero and
adds each of the possible weights at each turn. It runs through
$17\cdot2\cdot4^2=544$ records, covering both phases and both
unrestricted distances independently, and tests every resulting
length for being a power of two. The only even failures are exactly
the last four rows of the table. In particular these short profiles
really do miss all powers of two on the specified ring. This
distinguishes a local failure of the method from a counterexample
graph.

Run `python3 research/boundary010/hexagon/check.py` from the repository
root. This is a written argument with a finite arithmetic check.
