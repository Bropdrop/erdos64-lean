# The other edges at the internal subdivision points

Suppose $n$ successive columns of the [diagram](README.md)
have every arm and every gap segment of the **same** odd
prime length $p$, with $2$ generating the nonzero residues
modulo $p$. This includes the surviving long uniform bands for
lengths at most five. Call an ear a simple path with both
ends strictly internal to subdivided edges of the band,
with interior off the whole band and using no band edge.

**Packing theorem.** Suppose the graph is dyadic-free. There
is a constant $C_p$ such that among any family of pairwise
vertex-disjoint ears of length at most $2^{-p-20}n$, at most
$C_p$ can satisfy the following condition. One end is internal
to an arm, and the other is on a **different** arm or on a rail
segment. The span between their columns is unrestricted.

[The volume consequence](VOLUME.md) uses the additional
incidences required by cubicity. We first prove this statement
with no degree assumption. We need only count ears satisfying
the stated endpoint condition.

## Tuning a closing turn

Put $K=2^{p+20}$, $w=\lceil n/K\rceil$. Take $n\ge1000K$,
absorbing smaller orders into $C_p$ by counting available ends.
If a simple cycle has even length $L\le1000p w$ nonzero modulo
$p$, and one of its closing turns can be extended by
$2p h$ for each $0\le h\le\lfloor n/10\rfloor$, we are done.
Indeed the least power of two at least $L$ having the required
residue modulo $p$ is at most $2^{p-1}L$, by the hypothesis on
$p$. Its excess over $L$ is divisible by $2p$ and within the
extension range by the choice of $K$. Here $L\ge4$ since the
cycle is simple and even. An end turn between two rails can
be extended by this rule whenever that many columns beyond
the turn are free of the construction. Use both rails straight
and move the turn out by $h$ columns.

For an endpoint inside an arm use its column as its position.
For a rail endpoint in the interior of the gap from $u$ to
$u+1$ use $u$ as position. Discard ears with a position within
twenty places of either extreme. At most $6(p-1)$ disjoint
ear endpoints occur at each position. Group the remaining
ears by the two bins of their positions, with consecutive bins
of $w$ positions each, and in nondecreasing bin order. There
are at most $K^2$ groups. Suppose one group has arbitrarily
many disjoint ears for fixed $p$.

## Three separated ears in one short part

Enlarge each ear's position interval by six places at each
end. Suppose first that three such enlarged intervals in
the group are disjoint. The two bins must coincide or be
adjacent, since otherwise all intervals would cross the
intermediate bin. Thus their total span is at most $2w+12$.

Inside its enlarged interval each ear offers two options
for carrying two disjoint paths from left to right, with
the same fixed pair of rail ends on either side, say rails
1 and 2, in either order. One option is straight. The other
uses the ear and has cost nonzero modulo $p$. To verify this,
call the arm endpoint $x$ on rail $r$'s arm, at distance
$\lambda$ along the arm from that rail, $0<\lambda<p$.
Call the other endpoint $y$.

First suppose $y$ is on an arm of a later column or in a
gap starting at or beyond the column of $x$. Say $y$ belongs
to rail $q$ or its arm. Keep one rail different from both
$r,q$ straight as the second path, choosing either available
one if $r=q$. Approach $x$ either directly from $r$ on the
left or via the remaining third rail and the center.
Use the ear and leave $y$ toward the right along $q$,
without visiting the center at $y$. This is disjoint even
in the first available gap, since the approach to $x$
uses nothing strictly to the right of its column. The case
in the other direction is obtained by left-right reflection.

If $x,y$ are in the same column, they belong to different
arms. For the direct approach to $x$ keep the third rail
straight. For the approach via the center come from the
third rail and instead keep $r$ straight. The path from
$y$ to its own rail avoids the center in both cases.

At each end restore the prescribed pair of rails if needed
by changing one used rail via a free column in the margin.
Such changes cost a multiple of $p$. In both constructions
the two approaches to $x$ contribute $\lambda$ and
$2p-\lambda$, and the partial length from $y$ is unchanged.
The costs differ by a nonzero residue modulo $p$, so one
of them gives the required option. Neither path repeats any
vertex, and the two paths are disjoint.

The straight option costs a multiple of $2p$, since it
uses both rails through the same number of gaps. With three
such ears, activate one if some nonzero option is even. Otherwise choose two odd options with nonzero sum
modulo $p$. They exist since three nonzero residues cannot
all be pairwise opposite modulo an odd prime. Keep the
remaining intervals straight. Join the two resulting paths
by turns just beyond the enlarged span at both ends. This
is one simple cycle since the intervals are disjoint, the
ears are disjoint and all their interiors are off the band.
Its length is even and nonzero modulo $p$. The cost is
below $1000p w$, since each of at most $2w+20$ positions
uses at most six subdivided edges and the short ears cost
at most $w$ each. At least one end can be extended by
$\lfloor n/10\rfloor$ columns. This contradicts the tuning
argument.

## Two ears joining separate groups of positions

There remain no three disjoint enlarged intervals. They
can be stabbed by at most two positions. Indeed take the
least right end, delete the intervals containing it, and
repeat. Three steps would exhibit three disjoint intervals.
Pass to an unbounded subfamily sharing one stabbing position.
Discard those with an endpoint within thirty positions of
it, at bounded cost. Now the left ends all lie in one bin
and the right ends in one bin, possibly the same bin, with
the left and right sets separated by at least sixty positions.

The uniform band is bipartite. Before subdivision alternate
the bit of each rail point with its column index, using
the opposite bit for its center. Subdivision into the odd
length $p$ extends this coloring, denoted by $\chi$. Give
each ear $xy$ the bit
$$
                     |E(xy)|+\chi(x)+\chi(y)\pmod 2 ,
$$
where $|E(xy)|$ counts edges of the ear. Choose two ears
with the same bit, their left ends separated by at least
twenty positions, and likewise their right ends. This is
possible by the bounded number of disjoint endpoints at
each position. We will join the left ends to one another
within their bin and its margin, and do the same for the
right ends. Any resulting cycle is even by the bit agreement.

Here is how to join the two ends of one group using a turn
to their left. Choose the turn four columns before the
first position. Approach the first endpoint from its left.
If it lies in an arm, either of the two approaches used
above is possible. If it is in a rail gap, approach it
directly on its rail, or follow a different rail through
the gap, use the center at the next column to return to
the original rail, and come back to the point within
the gap. The two partial costs to a gap point at distance
$\lambda$ from its left end are $\lambda$ and $4p-\lambda$.
In particular they differ modulo $p$. Keep the third rail
as the other side of the turn, straight until beyond the
first endpoint. Use one fresh column between the endpoints
to switch to the rail required to approach the second point
directly. The spacing gives all the needed room. Thus this
is a simple path with two possible residues modulo $p$.
A right-hand turn works by reversal, with the gap positions
changing by at most one.

Each group of two endpoints is contained in an interval of
width at most $w$. Of the space to their far left, between
the two groups and to their far right, at least one interval
has length at least $(n-2w-4)/3$. Point one turn toward that
space. Point the other away from that space or outward at
the opposite extreme. The two joining paths use disjoint
portions of the band and the former turn has at least
$\lfloor n/10\rfloor$ free columns to extend into. Both ears
are off the band apart from their ends. Thus the two paths
and two ears give a single simple cycle. Fix one path and
choose the approach on the other making the cycle length
nonzero modulo $p$. Evenness holds for both choices. The
same cost bound $1000p w$ holds, since each path uses at
most $w+15$ columns before tuning. We again obtain a dyadic
cycle, which proves the theorem.
