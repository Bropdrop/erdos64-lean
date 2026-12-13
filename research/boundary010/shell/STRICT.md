# Strictness via a signed cycle of hexagons

In [the turn bound](TURNS.md) assume also that the graph has no
simple dyadic cycle of any length. Then **strictly more than $n$
turns are uncovered**. Thus in C without triangles or pentagons
there are at least $n+1$ terminal pairs counted with root requiring
a dyadic path of length at least eight in the root deletion.

In particular every finite nonempty simple cubic graph of girth
at least six **whose every edge lies on a hexagon** has a dyadic
cycle. Indeed covering every edge would require two or more
covered turns at each vertex. Equivalently, in the minimum above
there is an edge on no hexagon at all. Each of the four turns
containing that edge, two at either endpoint, requires a long
detour in the corresponding root deletion.

To prove strictness, equality would require no full vertices and
exactly two covered turns at every vertex by the count of vertices
with at least two uncovered turns in TURNS. We rule out this
decomposition.

## A cubic graph of hexagons

A covered turn lies in just one hexagon. Otherwise there are two
distinct four-edge alternatives between the ends of the turn. They
meet internally or we have an eight-cycle. They share a first or
last edge, since otherwise their prefixes to an intersection and
their suffixes from it would each contain a cycle, requiring at
least twelve edges. After removing a shared first edge (reversing
if necessary), two distinct three-edge routes remain. These have
disjoint interiors by girth. Together with the removed edge and
the original turn, we have three internally disjoint routes of
length three between the same poles. Both poles are full, impossible.

The two hexagons at each vertex therefore share one incident edge,
the common edge of its two covered turns. At the other endpoint the
same two hexagons are present, so these shared edges form a perfect
matching. Two hexagons sharing an edge have no other vertex in
common. Their complementary five-edge routes differ at both ends
by uniqueness of turns and could not intersect internally by the
same twelve-edge argument.

Make a graph $H$ whose vertices are hexagons and whose edges are
the shared edges. It is simple and cubic. Each hexagon alternates
three shared edges and three unshared edges.

## A cycle with few chords

On an oriented traversal of a simple cycle of $H$, use in each
visited hexagon the direct unshared edge connecting its entering
and leaving shared edges. For each shared edge on the cycle let
$\delta_i=1$ if the two direct connections use opposite endpoints
and 0 otherwise. Call the cycle positive if
$n'+\sum_i\delta_i$ is even, where $n'$ is its length.

This is a signed graph condition. Color each hexagon alternately
with bits, independently. Give each shared edge the bit indicating
whether its two faces disagree in color at a common endpoint,
independent of which endpoint. The sum of the bits around the
cycle is $n'+\sum_i\delta_i$ modulo two, by tracking color changes
along the direct connections and across shared edges.

At least one cycle is positive. A longest simple path in $H$ has
an endpoint with three neighbors on the path, giving a theta
between that endpoint and the middle of the three neighbors.
Its three cycle bit sums add to zero. Choose a shortest positive
cycle and put $m=n'$. It has at most one chord unless $m=4$.
Indeed every chord splits it into two negative cycles by minimality.
Two chords have disjoint endpoints by cubicity. If noncrossing,
replace the two disjoint intervening arcs by the chords. This flips
parity twice and shortens the cycle. For crossing chords, both
cycles taking both chords and two opposite intervening arcs are
positive. This follows by adding modulo two the two negative
cycles taking one chord each and two consecutive arcs each, with
one arc in common. The resulting lengths sum to $m+4$, so one
is shorter if $m>4$.

## Lifting by switches

Number the faces cyclically $0,\ldots,m-1$ and index $\delta_i$ on
the edge from $i$ to $i+1$. At face $i$ choose either the direct
connection ($x_i=0$) or the other three-edge connection through
its third shared edge ($x_i=1$). The latter changes both contacts.
Join the resulting contacts at each shared edge using that edge
if the contacts differ, or its common vertex otherwise. This gives
a simple cycle provided no chord has both ends switched. Indeed
vertices in different faces can coincide only on their shared edge.
For consecutive faces that edge has exactly the intended junction,
and for a chord the unaltered face avoids both vertices. Its length is
$$
 m+2\sum_i x_i+\sum_i(\delta_i\mathbin{\mathrm{xor}} x_i
                             \mathbin{\mathrm{xor}} x_{i+1}).
$$
Label a chord endpoint 0 if any chord exists. Require $x_0=0$.
For $m=4$ additionally forbid switching both 1 and 3, handling
a second chord. For $3\le m\le9$ the [bit check](switches.py)
enumerates every parity-compatible list of bits and finds a dyadic
length under these restrictions.

For $m\ge10$ write $B=m+\sum\delta_i$, an even integer. Take the
least power $P\ge B$ and put $k=(P-B)/2$. If $k=0$ we are done.
Otherwise $P\le2B-4$ because $P/2$ is even and strictly below $B$.
Thus $k\le m-2$, with equality possible only for all bits one.
In that case switch all but 0, adding $2m-4$.

To add $2k$, switching positions $a+1,\ldots,b$ for
$0\le a<b\le m-1$ gives half-increment
$$
 b-a+1-\delta_a-\delta_b .
$$
Suppose $1\le k\le m-3$ and no such interval works. All pairs
at distance $k$ must then have equal bits. If $k=1$ the bits are
constant. All ones allow a length-two interval. For all zeros
we have $P=m+2$. Instead target $2P$ with half-increment
$m/2+2$ using an interval of length $m/2+1$.

Finally take $k\ge2$. For $i=0,1$ the bits at $i,i+1$ cannot
both be zero, since then $i+1,i+k$ give a length $k-1$ interval
with zero boundary bits. Nor can both be one, since $i,i+k+1$
would give a length $k+1$ interval with both bits one. Therefore
$\delta_0\ne\delta_1\ne\delta_2$ and $\delta_{k+1}=\delta_1$.
Switch position 1 and positions $3,\ldots,k+1$. The intervals
are separated, so their half-increments add, giving $1+(k-1)=k$.
This proves strictness.

Run the checks of TURNS and
~~~sh
python3 research/boundary010/shell/switches.py
~~~
