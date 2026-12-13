# A triangle or square made entirely of E blocks

Use a simple auxiliary graph with intersections exactly at its
links. Each vertex of the proposed circuit is one of the
[150 pieces E](../doubles/). The [checker](check.py) enumerates
ordered mark pairs and both outgoing twists. It traverses simple
paths from each end of the first mark, stopping on return to
the other end. For paths to a distinct mark it records only its
first visit. A return of length greater than one gives a path
between the ends of the initial mark avoiding the edge itself.

A profile consists of the two sets of return lengths and the
four sets of path lengths indexed by the two endpoints, with the
outgoing twist absorbed into the second bit. No joins are
included yet. Keep all 46,555 distinct profiles. Each has at
least one path of length at most 11.

Run `python3 -B research/boundary031/all_e/check.py`. The
[C++ test](test.cpp) uses the [matrix operations](../../boundary030/regroup/README.md#path-calculations)
from the prefix of the old product checker. Each set is a bit
mask of lengths below 64. Truncation only drops possible witnesses.
At a single link complementary return lengths give a simple
cycle. Delete profiles having either mark unable to meet any
E mark by that test. This leaves 23,397. Use every ordered pair
$A,B$ among them with the outgoing mark of $A$ compatible with
the incoming mark of $B$. There are 23,863,894 tests.

For each pair include both boundary joins as well as the join
between $A$ and $B$. Compute which contributions from the
remainder of the circuit yield total length at most ten or
equal to 16, 32 or 64 **for every pair of outside endpoint bits**.
A quick sufficient check is coverage of all integers from 1
to 23. At cost $i$ on the first side, shifting the bit by
0, 32 or 48 checks the three dyadic targets by reading
bits 41 through 63. If necessary intersect the four full
sets of complements. There are 66,560 such detailed comparisons.

* For triangles the remaining contribution can be any path
  length at the third block. Take the union over all four
  endpoint pairs of that block. Every such set must have a
  member among the safe contributions. This gives a direct
  contradiction independently of the square test.
* For squares take one path of length at most eleven in the
  third block. Try all eleven possible costs. In the fourth
  include the join from this third path, with either value of
  the incoming outside bit, and allow either final endpoint.
  The other three joins are already included on the first side.

The test needs only inclusion-minimal sets of contributions.
A subset precedes a strict superset in increasing numerical
order of the masks. There are 434 minimal single-block sets
and 8,411 two-block sets. Every pair comparison succeeds
directly. The optional 56 to 64 test in the square calculation
is never needed. Its cutoff of 42 with three joins charged
to the left is justified by the [half count](../squares/).

The actual cycles are simple by the one-link condition. A
chord in a square would already give a triangle of E blocks.
A ten-cycle in this union would have to be a constituent
face, which is impossible since the lift uses private edges of
different blocks.
