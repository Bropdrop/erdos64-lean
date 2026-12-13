# Why the even-cycle scale grows in the return reduction

Take the [return reduction](../../boundary034/rotations/BRIDGE.md)
inside a hypothetical one-deficit minimum $B$. Write $H$ for
the least-order subgraph with two degree-two terminals $x,y$,
all other degrees at least three and an exterior return.
Set $N=|V(H)|$. Let $L$ be its longest simple path length with
free ends, $n$ its circumference and $D$ its longest even
cycle length.

**Theorem.** There are absolute positive constants such that
$$
        \log N=O(L),\qquad L\le n^2,\qquad n\le 100D^2 .
$$
In particular $D=\Omega((\log N)^{1/4})$ without any bound
on degrees or on the length or parity of the exterior return.
The last inequality holds in any finite simple 3-connected
graph with at most one edge deleted.

Thus for every fixed cutoff $a\ge5$ and all sufficiently
large $N$, the [single-component theorem](UNBOUNDED.md)
forces $\Omega_a(D)$ long positions outside the contacts of
any specified component on every longest even cycle in $H$.
If $H$ has bounded degree, [simultaneous exclusion](MANY.md)
forces $\Omega_{a,\Delta}(\log\log N/\log\log\log N)$ distinct
long bridges there. These statements concern the order of
$H$. They make no estimate on the ratio $|V(B)|/N$.

## Counting branches by minimality

For every nonempty $S\subseteq V(H)$, the graph $H-S$ has at
most $3|S|$ components. Indeed from each vertex in $S$ select
three incident edges, or all if fewer. If there are more
components, delete one touched by none of these edges.
The surviving vertices retain at least their original degrees
capped at three. If a terminal was deleted, the remaining
nonempty proper subgraph of $B$ has deficit at most one,
contrary to minimality of $B$. Otherwise both terminals
survive with degree two. The same return remains available,
contrary to minimality of $H$.

Run a depth-first search of the connected graph $H$. On any
root-to-leaf tree path take its vertex set $S$. Every child
subtree hanging off this path forms a distinct component of
$H-S$, since every non-tree edge joins comparable vertices.
Thus the sum of $d_v-1$ over non-leaves on the path, where
$d_v$ counts children, is at most $3(L+1)$. Starting at the
root and choosing uniformly among children until a leaf
is reached gives each leaf probability at least $2^{-3(L+1)}$
by $d_v\le 2^{d_v-1}$. The root-to-leaf paths cover the
vertices, so $N\le(L+1)2^{3(L+1)}$.

The graph $H$ is 2-connected since deleting one vertex from
the 3-connected completion leaves a 2-connected graph,
which stays connected on losing one edge. The
[overlapping detours proof](../../boundary036/contacts/ORDER.md#relating-a-long-path-to-the-two-target-lengths)
uses only 2-connectivity for $L\le n^2$.

## An odd circumference still forces a long even cycle

Now take any 3-connected $J$ and $G=J$ or $J-e$. It is
2-connected by the same argument. It has a cycle and is
not just a cycle, since $J$ has minimum degree three and
order at least four. A chord or a path through a component
outside a cycle joining two of its vertices gives three
internally disjoint paths with common ends. Two have the
same parity, so an even cycle exists. Write $D,n$ for
the longest even and unrestricted cycle lengths in $G$.

Suppose $n>100D^2$ and take a cycle $C$ of length $n$,
necessarily odd. For every detour between two positions
on $C$ (a chord or a path with interior off $C$), exactly
one of its two closures along $C$ is even. That arc and
the detour together cost at most $D$. Hence the shorter arc
has length less than $D$ and its parity equals that of the
detour. Say that a vertex is bypassed if it lies strictly
inside such a shorter arc.

There cannot be three pairwise nonadjacent unbypassed
positions on the cycle, where adjacency here is along $C$.
Otherwise the three open sectors between them are nonempty.
For each sector delete its two boundary vertices. In $G$
the sector then has no path to the rest of the surviving
cycle. Indeed the first passage between the two parts on
successive visits to the cycle would be a detour with
one deleted boundary in each of its two arcs. Even before
deletion no exterior component can have attachments in
two different open sectors, by the same detour test.
Thus the three components containing the respective open
sectors after their respective deletions are disjoint.
For $J$ to stay connected after each deletion, the one
missing edge would have to have an endpoint in all three
components. This is impossible, including when no edge
is missing.

There are therefore at most four unbypassed positions.
Indeed if they form a proper subset their induced graph
on the cycle edges is a union of paths, and otherwise the
whole long cycle has an independent triple. Choose at least
$\lfloor n/5\rfloor$ consecutive bypassed positions, possible
even with four exceptions. Number a consecutive arc of
$\lfloor n/5\rfloor$ of them from $0$ through $m$. Keep
the path of this arc and **all** detours whose ends lie
in it. Every such detour has length congruent to its
index span modulo two and span less than $D$. Even if
detours intersect, any passage from one arc vertex to the
next visited arc vertex along a simple path in this subgraph
is an arc edge or another such detour. In particular it
cannot visit the rest of $C$ internally.

The two bands $[0,D]$ and $[m-D,m]$ have two vertex-disjoint
paths between them in this subgraph. No single vertex
separates the bands. For a deletion off the arc or outside
the closed interval $[D,m-D]$, the segment from $D$ to
$m-D$ suffices. Every deletion in $[D,m-D]$ has
a bypass with both ends in the arc since its span is less
than $D$. Apply Menger and trim the two paths to meet the
bands just at their ends. Join the ends inside each band
along the arc. This gives a simple cycle, even by the parity
of each passage between successive arc visits. Each trimmed
path has length at least $(m-2D)/D$ since one passage
advances at most $D$ indices. Thus $D\ge 2(m-2D)/D$,
contradicting $n>100D^2$.
