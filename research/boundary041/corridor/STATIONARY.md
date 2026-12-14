# Placement when the costs between operations have no uniform bound

Consider a stationary law of connected locally finite simple
graphs with finite nonempty levels indexed by $\mathbb Z$,
numbering the vertices at each level as in [the rail lemma](FLOW.md).
Stationary means invariant under moving the level origin by
one. Edges stay in one level or go to the next in either
direction. Assume the expected number of vertices at level
zero is finite. Suppose almost surely the graph stays
connected after any two vertex deletions and has just two
ends, one in each direction.

**Theorem.** Such a law cannot be supported on dyadic-free graphs.

Use [stationary disjoint rails](FLOW.md) to mark three
vertex-disjoint double rays, each oriented from negative to
positive infinity. In this proof the law need not be ergodic.
Some exceptional stretches can have arbitrarily high cost.

## Finite operations with protected order

Fix any realization with the asserted properties. For any
height $h$ we can perform **one** ordinary or central operation
of [the switch proof](SWITCH.md), inside a finite interval
of heights. We explain why no uniform distance assumption is
needed at this step.

For an ordinary operation choose one vertex on each rail
at height $h$ and connect the three in a finite connected
subgraph. The successive rail visits give a connected graph
of available changes of state, where a state specifies the
one rail left vacant. This also gives a cap from rail 1
to rail 2, with interior off both, when we use the operation
only for a cap.

For a central operation take a finite simple path from
rail 1 towards rail 2 starting at height $h$, stopping
upon hitting rail 2 or 3. For each consecutive $w,z$ with
$z$ off the rails retain a path from $z$ to rail 2 or 3
avoiding $w$, then one avoiding $w$ and each vertex of
that path other than $z$, one at a time. Existence follows
from connectivity after two deletions and the infinitude
of both rails. Stop at the first hit. This is a finite
collection. Take sections on the rails covering all the
visits in this construction and a vertex at height $h$
on each rail, extending past these positions in both
directions. Apply [the replacement argument](SWITCH.md#a-direct-edge-or-a-three-armed-tree)
with this finite collection in the graph $A$. All visits
to rail 1 are in its section. The proof with the last $w$
in $U$ and two arms from $z$ uses only the retained paths
and the three finite sections. Thus the direct edge or the
three-armed tree with an arm of length one is available.
All new vertices are off the original rails except for
the indicated sections.

In either operation take a finite window $[h-b,h+b]$
including all the vertices used, with the following
additional condition on each of the original three rails.

* Every vertex before its section has height less than $h+b$.
* Every vertex after its section has height greater than $h-b$.

Such a $b$ exists by the directions of the two tails.
Thus operations with disjoint ordered windows respect that
order simultaneously on every rail. Their off-rail vertices
cannot interfere. The rail gaps joining them have all heights
between the outer boundaries of the windows. This condition
is crucial when a rail makes large backward excursions.

## A single repeated pattern

At height zero some such finite window exists almost surely.
Consequently for some fixed $b$ the event that the operation
is possible with radius $b$ has positive probability. Here take
the union of the constructions for ordinary and central
operations **in the same window**, using sections extended
to contain both sets of visits. The assertion for the central
operation can instead be witnessed just by its output sections,
replacements and connecting edge or tree. All conditions are
measurable, by countable finite witnesses and checking the
two tails along their marked edges.

There is positive probability that infinitely many such
windows occur to the right. Indeed a nonempty stationary
random subset of the integers cannot have a last member
on an event of positive probability, by translation invariance.
Taking six disjoint ordered ones gives a cap operation followed
by the five operations of a block. Retain the entire interval
from the first window to the last, including the rail gaps.
In the block start and end in state 3. Exactly as in
[the switch identity](SWITCH.md#cancellation-of-all-other-costs),
there are four linkages with costs satisfying
$$
                         c_1+c_2-c_3-c_4=2 .
$$
The cap precedes the block. Its ends are on rails 1 and 2
and its interior avoids those rails. The cap and the four
choices in the block can be made with finite witnesses.

By countability, fix a window length $a$, a cap length
$r\ge1$ and one ordered cost quadruple such that the
probability $p$ of this whole pattern in $[0,a-1]$ is
positive. Indeed the patterns above occur somewhere with
positive probability, and a countable union over all integer
locations, widths and data suffices. Shift invariance moves
the chosen left endpoint to zero. This fixes **no** upper
bound on the gaps between occurrences.

## Many marks at bounded total cost

Test the disjoint windows $[ia,(i+1)a-1]$ for $0\le i<m$.
The expected number of successes is $pm$. With probability
at least $p/2$ there are at least $pm/2$ successes, since
the count is at most $m$. The expected order of the entire
slab is $ma$ times the expected level size. By Markov's
inequality the probability of exceeding $4ma$ times that
mean divided by $p$ is at most $p/4$. Thus if dyadic-freeness
held almost surely we could take arbitrarily many successes
in a dyadic-free slab of order $O(m)$.

Group the successes in consecutive pairs, ignoring at most
one extra. Mark the cap in the first window of each pair.
Use only rails 1 and 2 outside the blocks. In the two blocks
of a pair take choices 3 and 4 for the base option, or 1
and 2 for the higher option. The latter adds exactly two.
For each consecutive pair of marks count the base total of
the two paths from cap ends to cap ends, using the two blocks
after the first mark and before the next. Take cumulative
sums from zero to obtain strictly increasing integer marks
$z_j$. Their span is $O(m)$ since the base paths concatenate
as two disjoint simple paths in the slab. The ordering
conditions ensure that no travel between operations leaves
it. The two paths may exchange ends freely.

For any two marks $i<j$ all lengths
$$
                   z_j-z_i+2r+2t,\qquad 0\le t\le j-i,
$$
occur as simple cycles. Use the two marked caps and choose
the higher option in any $t$ intervening pairs, as in
[the closing argument](PLACE.md). The unused caps require
no changes. Keep a majority parity of the $z_j$ and reindex.
All the displayed choices with the new index gap remain
available since gaps only decreased.

## A density contradiction

For completeness use the following form of the
[shifted-bin argument](../../boundary036/long/DENSITY.md).
These distinct same-parity marks have a fixed positive lower
density in an enclosing interval of dyadic integer length
$L=O(m)$, which we take half-open with integer endpoints.
Suppose an interval of dyadic length $L$ has $n\ge512(r+1)$
marks. A quarter with fewer than $n/8$ marks yields another
quarter with at least $7n/24$, improving density by $7/6$.
Otherwise put $P=L/2$ and take the largest power of two $B\le n/64$.

Partition into bins of length $B$. In each of the first
two quarters, except for its first two bins, pair each bin
with its translate by $P-2B$. These disjoint pairs span
a full intervening quarter. If both bins in a pair have
marks, their positive difference $D$ satisfies
$$
                     P-3B<D<P-B.
$$
Their index gap is at least $n/8$. Since $B>n/128>2r$
and $D$ is even, the displayed cycle list realizes $P$,
a contradiction. Thus at most $L/(2B)+4$ bins are occupied.
Their total length is at most $9L/16$. Some bin improves
density by at least $16/9$.

In either case the new length is at least $n/128$ and
density improves by at least $7/6$. From a fixed initial
positive density only boundedly many steps are possible.
Each retains a fixed positive fraction of the marks,
so starting with arbitrarily many makes this impossible.
This proves the theorem.
