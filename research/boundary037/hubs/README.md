# One matching of extra edges throughout a path

Let $G$ be a minimum-order finite nonempty simple graph of
minimum degree at least three without a simple cycle of
length $2^k$, $k\ge2$, if such graphs exist. Let $P$ be **any**
simple path or cycle in $G$. An extra edge at a position
is an incident edge outside $E(P)$. Chords are included.

**Theorem.** In any prescribed collection of disjoint intervals
of $P$, one can select a single matching of extra edges with
at least
$$
                         \left\lfloor\frac{n-2}{9}\right\rfloor
$$
edges assigned to each interval of $n\ge2$ positions. An
assigned edge has a designated end in that interval. No edge
is counted twice, even if both ends lie in the collection.
One can replace 9 by 6 if every used position has a neighbor
outside $P$ and one restricts to edges to such neighbors.

In particular, partitioning into 11-position intervals with
a possible leftover gives distinct disjoint contacts in
every one of the full intervals at once. This requires
neither bounded degrees nor maximality of $P$. For a single
interval of $n\ge6$ positions one can obtain at least
$\lceil(n+7)/9\rceil$ contacts, improved to
$\lceil(n+7)/6\rceil$ with the outside-neighbor hypothesis.
The collection of intervals must be specified before selecting
the matching.

## Windows and arbitrary sets of vertices

The argument uses the
[equal-length path test](../../boundary011/HUBS.md#removing-short-connections).
Here the set $H$ of $h$ vertices can include vertices of $P$
and can have arbitrary degrees. Let
$$
   f(0)=f(1)=0,\qquad f(h)=2h-3\quad(h\ge2).
$$
There are at most $f(h)$ paths of a common length $2^a$,
$a\ge1$, joining distinct vertices of $H$, with pairwise
disjoint interiors outside $H$. Indeed two with the same
unordered ends make a forbidden cycle. In the simple graph
of end pairs, any nonempty subgraph of minimum degree at least
three would be smaller than $G$ and hence have a dyadic cycle.
It is smaller since every used path has an interior vertex
outside $H$. Expansion gives a simple dyadic cycle in $G$,
since each edge contributes the same power of two and the
interiors are disjoint and avoid every branch vertex. Thus
one can peel vertices of degree at most two down to two
vertices with at most one edge.

Take any family of $b$ vertex-disjoint linear intervals in
$P$, with $N$ positions altogether. An entire cycle can be
treated as a linear interval by ignoring wraparound windows.
Let $p$ count positions belonging to $H$, and $u$ positions
outside the closed neighborhood $N_G[H]$. Then
$$
                    N-2b\ \le\ 3p+2u+3 f(h).                  \tag{1}
$$
Indeed there are at least $N-2b$ windows of three consecutive
positions within the intervals. At most $3p$ contain a
vertex of $H$, and at most $2u$ have an end outside
$N_G[H]$. Extend each surviving window by one edge at each
end to $H$. Equal endpoints in $H$ give a four-cycle.
Grouping by the starting index modulo three within each
interval gives three classes. In each class the windows
are disjoint, so the length-four paths satisfy the test.

For example, in any $n$-position interval at least
$(n+7-9h)/2$ positions retain **all** their neighbors after
deleting any $h\ge2$ vertices. The bound becomes
$(n+7-6h)/2$ if $H$ avoids the interval. This is a local
minimum-degree constraint on what remains, even when the
chosen vertices have unbounded degrees.

More generally, for any power of two $L\ge4$, use windows
of $L-1$ positions and $L-1$ start residues. The same proof
with the length-$L$ test gives
$$
              N-(L-2)b\ \le\ (L-1)(p+f(h))+2u .
$$
In particular at most $(L-1) f(h)$ windows avoiding $H$ have
both ends adjacent to $H$. The coefficient of $u$ remains
two because an end has only two possible roles.

## Assigning all intervals simultaneously

Choose any set of extra edges incident with the collection
that covers all used positions. This is possible by minimum
degree, since
$P$ uses at most two edges there. For the improvement to
6 use all edges to neighbors outside $P$.

Take a maximum matching $M$ among these edges.
Assign every used position to a matched edge. A matched
position is assigned its own edge. An unmatched position
chooses one such incident edge and is assigned the matched edge
containing the other end, which must exist by maximality.
Two unmatched positions cannot choose opposite ends of one
matched edge, since substituting both choices for that edge
would enlarge the matching.

On each matched edge mark the end receiving choices from
unmatched positions, arbitrarily if neither does. For the
outside-neighbor improvement one may always mark the end
outside $P$. For any subcollection of the intervals let
$H$ consist of the marked ends of all matched edges assigned
at least one position in that subcollection. Every position
of the subcollection is in $N_G[H]$, since even a matched
position is on or next to its marked end. Thus (1) gives
$$
 N-2b\le 3p+3 f(h)\le 9h
$$
for that subcollection, and $N-2b\le6h$ in the outside case.
In the single-interval case $N\ge6$ forces $h\ge2$,
so $3 f(h)=6h-9$, proving the improved estimates there.

Make one request for each desired edge of each interval.
The possible representatives of a request are all matched
edges assigned positions in its interval. The inequality
just proved says that the number of representatives
available to any subcollection is at least the sum of its
requests. This implies Hall's condition for any subset of
requests by taking all intervals they touch.

For each distinct representative given by Hall's theorem,
take one position in the requesting interval assigned to
that edge. If the position was matched, retain its matched
edge. If unmatched, use its chosen edge to the marked end.
These edges are disjoint, since they use vertices of
distinct matched edges and possibly distinct originally
unmatched positions. They prove the theorem.

This counts contacts only. A matching of chords can have
interleaved intervals, and edges leaving $P$ can reach
distinct vertices of one and the same component. The
[tree exchanges](../tree/README.md) address the latter
case under a longest-path or longest-cycle hypothesis.
