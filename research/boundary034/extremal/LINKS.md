# Theta blocks with shared vertices and exterior edges

Consider a nonempty finite family of copies of the graph
$$
                   x,0,y;\qquad x,1,2,y;\qquad x,3,4,y
$$
consisting of the three indicated paths, in a finite simple graph
of girth at least five. Call $0$ the center and $0,1,2,3,4$
the contacts. Assume any two blocks are disjoint or meet at
just one vertex, a contact of both. Allow arbitrarily many
blocks at that same contact. Two types of **links** are allowed.
A vertex common to two blocks is a link of cost zero. An edge
outside the union of the block edge sets joining a contact
of one to a contact of another is a link of cost one.

**Theorem.** Suppose that in every block the center and at least
one other contact have links to other blocks of this family.
For one exceptional block it suffices that some contact have a
link. Then a simple dyadic cycle exists. No degree bound, matching
condition on the links or restriction on the rest of the graph
is imposed.

In particular this applies to the blocks in the
[incidence forest proof](FOREST.md) under its hypotheses.
There we assume dyadic freeness for contradiction, and distinct
blocks meet in at most one contact by the forest result.
If every vertex belongs to such a block and total degree
deficit from three is at most one, the required links exist.
Indeed any contact of degree at least three which is not shared
has an edge outside its block, since an extra internal edge would
give a triangle or square by the diameter bound of three.
The edge belongs to no other block since the starting vertex
is unshared. Its other end is in some block, and cannot be
a cubic branch vertex $x$ or $y$, since all edges there are
internal. Thus the edge is a link. At most one contact can be
deficient, making its block the possible exception. This rules
out complete vertex coverage by these blocks.

The [earlier cubic argument](../../boundary010/shell/MIXED.md)
also treats individual pentagons and other pieces in its
partition. The result here allows arbitrary degrees and
intersections at contacts for the specified theta blocks.
It uses just two linked contacts per ordinary block. The
[incidence forest](FOREST.md#the-incidence-forest) by itself
tests only cost-zero links.

## Lengths and local exclusions

Suppose that no dyadic cycle exists. For distinct contacts the
available path lengths in edges include the following sets,
with the row indices of the earlier argument.

| Row | Contacts | Lengths |
|---|---|---|
| 2 | 0 and another | $2,3,5,6$ |
| 3 | $1,2$ or $3,4$ | $1,4,5$ |
| 4 | $1,3$ or $2,4$ | $2,4,5$ |
| 5 | $1,4$ or $2,3$ | $3,4,6$ |

These follow by using just one branch end, both ends via the
third path, or the direct edge where applicable.

There cannot be both a meeting and an exterior edge between
two blocks. The endpoints of the edge must be different from
the meeting, by the same diameter bound. The lengths on the
two blocks add, plus one for the edge, to form simple cycles.
If the two rows are both 3, using lengths one gives a triangle.
Every other pair gives eight, since seven belongs to the sum
of the two rows. Similarly, two different exterior edges
between disjoint blocks cannot have a common endpoint. One
would obtain a triangle, square or eight-cycle, by adding two
to one of the path lengths on the other block.

Consider a ring of $n\ge2$ distinct blocks with a link from
each to the next. At each block use two distinct contacts.
Require that the links are distinct and all meetings among the
blocks are exactly the prescribed cost-zero links. Each choice
of internal paths then makes a simple cycle. Each contact used
at a join is visited only there, and the interiors of the paths
have no shared vertices. Unselected exterior edges are irrelevant.
This also holds if one edge link is replaced by a two-edge path
with its middle vertex outside all the ring blocks.

With ordinary links, such a ring is impossible if at least
$n-2$ turns have row 2, requiring at least one such turn when
$n=2$. Indeed, at $n=2$ the sum of row 2 and any other row
(including row 2) contains 6, 7 and 8. At $n\ge3$, two copies of
row 2 give the full interval $[4,12]$. With just one row 2
and $n=3$, its sum with row 4 or 5 is also an interval of
span at least six. Further rows preserve the interval between
extremes by gaps of at most three. The only case left is
rows $2,3,3$, giving all integers in $[4,16]$ except six.
Adding the link cost $w\in[0,3]$ then allows sixteen.
In all interval cases the extremes $L,U$ including links satisfy
$$
                U-2L\ge2(n-2)-w\ge n-4\ge-1 .
$$
This follows since row 2 contributes two to this difference
and all other rows contribute nonnegatively. Thus there is a
power of two in the interval, with $L\ge4$ for $n\ge3$.
Finally, if every turn is row 2 and one link is a two-edge
path as above, the same reasoning works even for $n=2$ with
$U-2L=2n-w\ge n-1$.

## Reaching a ring without extra meetings

Start at the exceptional block, or anywhere if none.
Take a longest list $B_0,\ldots,B_t$ of distinct blocks with
specified links between successive blocks, row 2 at every
internal block and no meetings among the blocks except the
specified cost-zero links. The first block has a link, so
$t\ge1$. At $B_t$ choose an exit $x$ giving row 2 against
the arrival contact. This is possible by the hypotheses,
choosing the center on arrival at another contact, and
conversely. The exit does not belong to any earlier block
by the meeting condition.

Choose a link at $x$ to a block $D$ at contact $y$, with $x=y$
for a cost-zero link. The block $D$ meets $B_t$ only at $x$
in the cost-zero case and is disjoint from $B_t$ otherwise.
In the latter case $y$ cannot be in $B_t$ by the diameter
bound. We distinguish two situations.

**A direct return.** If $y$ belongs to any earlier block, choose
the latest such $B_j$, $j<t$. The chosen link is an edge $xy$,
and $y$ is a contact in $B_j$ by the intersection hypothesis
if $B_j\ne D$. Use the edge to return directly to $B_j$.
If $y$ differs from the departure there, the suffix from $B_j$
is already a forbidden ring with row 2 everywhere except possibly
at $B_j$. The edge cannot duplicate an earlier link, since $x$
is a new exit.

If $y$ equals the old departure, that departure must have used
an edge $yz$ to $B_{j+1}$ by maximality of $j$. Also $j<t-1$,
since two parallel edges with a common endpoint were excluded.
Remove $B_j$ from the suffix and take the path $x,y,z$ as the
closing link. The middle $y$ is off every remaining block. The
arrival at $B_{j+1}$ is unchanged, so this ring has all turns
of row 2 and is again forbidden.

**An indirect return.** Now $y$ belongs to no earlier block, so
$D$ is new. It must meet some earlier block, or it would extend
the list. Take the latest such $B_j$ with $j<t$ and call their
common vertex $z$. It differs from $y$. The block $D$ has
no extra meetings with the suffix, by the choice of $j$ and the
rule at $B_t$. If $z$ differs from the old departure at $B_j$,
take the ring $B_j,\ldots,B_t,D$ with a cost-zero closure at $z$.
Only $B_j,D$ may fail to have row 2.

If $z$ is the old departure at $B_j$, that departure used an
edge $zz'$ to $B_{j+1}$. Indeed a cost-zero link there would
make $D$ meet $B_{j+1}$ at $z$, impossible also when $j+1=t$
since $z\ne y$. Reassign the edge $zz'$ to start at $D$.
It is still an exterior edge, and the two blocks it now joins
are disjoint by the local exclusion. Drop $B_j$ and use
$B_{j+1},\ldots,B_t,D$ as the ring, preserving the old arrival
at $B_{j+1}$. The new edge and the link at $x$ are distinct
since they use different contacts of $D$. All turns except
possibly at $D$ have row 2. This last contradiction completes
the proof.
