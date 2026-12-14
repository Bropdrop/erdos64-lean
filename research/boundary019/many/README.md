# Five triangles at a time

This is a written proof. It isolates a family in which compatibility
comes from the actual turns of a smaller cycle. Some of the
exclusions do not even need minimality.

Let $B$ be finite, simple, and free of simple dyadic cycles, meaning
cycles of lengths $2^k$ with $k\ge2$. Choose any set of triangles
whose vertices have degree at most three. They are disjoint since a
shared edge would give a square and a single shared vertex would
need degree four. As in [the single contraction argument](../../boundary009/global/README.md),
shrink each chosen triangle to a vertex of type $T$ and keep all
other vertices as type $U$. Call the graph $Q$. It is simple after
discarding internal edges. Two links between classes using different
ends in both would give a square, and two with a common end would
give a square using the third corner of the opposite triangle.
A traversal of a $T$ vertex can use two or three original vertices,
independently of all other visits on a simple cycle of $Q$.

## A second collection of disjoint blocks

A cycle of length $g$ in $Q[T]$ would realize all lengths
$[2g,3g]$ in $B$. In particular $3,4,6,7,8$ are impossible.
Its pentagons are pairwise disjoint. Two distinct ones sharing
a vertex would share an edge by the degree bound. Their symmetric
difference is nonempty, has even degrees at most two and at most
eight edges. Since the girth is at least five this is one even
cycle of length six or eight, impossible.

Shrink **all** these pentagons to blocks $X$, keeping individual
links and initially allowing parallel edges. Let $R$ denote the
remaining vertices of $Q$, retaining their types $T$ or $U$.
There are no loops after discarding block edges, by girth in
$Q[T]$. Each pentagon position has at most one outgoing link.
In particular two distinct links at the same block contact it at
different positions. Every simple ring in this new graph, including
two parallel links, expands to simple cycles in $Q$ by choosing
either arc at each block. At each $T$ vertex of the result the
two used incidences are at distinct original corners, so the
further expansion in $B$ is simple as well.

**Ring exclusion.** A ring through at least one block cannot have

* at most two vertices of $R$, or
* exactly four vertices of $R$ all of the same type.

In particular the graph on $X$ is a simple forest. This holds
without a minimum degree hypothesis and with arbitrary degrees
at $U$ vertices.

To prove the exclusion count original vertices on each turn,
so no extra link lengths need to be added. A pentagon turn at
distance one uses two or five triangles. At distance two it uses
three or four. The two possible menus, with inclusive integer
intervals, are
$$
 A=[4,6]\cup[10,15],\qquad B_2=[6,12].
$$
For two turns every sumset contains 12 and $[14,24]$, by adding
the displayed intervals. For $m\ge3$ turns every combination
of menus attains
$$
                            [6m,12m].
$$
Indeed for three turns we obtain 18 and $[20,36]$ by using
6 or 12 at the third turn. We also get 19 by taking $7+6+6$
if any turn has the second menu, or $4+5+10$ otherwise.
Induct by adding 6 or 12. These choices do not change the links.

Write $r,j$ for the numbers of $T,U$ visits in $R$. For $m\ge3$
we get every integer from $L=6m+2r+j$ through $2L-r-j$.
The least power at least $L$ is at most $2L-2$ since the previous
power is at most $L-1$. If $L$ is even, the stronger bound
$2L-4$ holds by evenness of that previous power. This suffices
in both cases of the exclusion. For $m=2$ only $L+1$ might be
missing. It is present if $r>0$ by increasing one triangle cost,
and otherwise it is odd except at $j=1$ when it equals 14.

For one turn the following table gives an attainable power in
each menu, adding the interval $[2r+j,3r+j]$ to the menu.

| $(r,j)$ | $A$ | $B_2$ |
|---|---:|---:|
| $(0,0)$ | 4 | 8 |
| $(1,0)$ | 8 | 8 |
| $(0,1)$ | 16 | 8 |
| $(2,0)$ | 8 | 16 |
| $(1,1)$ | 8 | 16 |
| $(0,2)$ | 8 | 8 |
| $(4,0)$ | 16 | 16 |
| $(0,4)$ | 8 | 16 |

This proves the ring exclusion.

## Quantitative consequence

Suppose now that $D(B)=\sum_v(3-\deg_B v)_+\le1$ and there
are $p\ge1$ blocks in $X$, in $c$ tree components. Then
$$
 |R|\ge 3p+2c-1-c(1+\sqrt{4c-3}).                           \tag{1}
$$
If all vertices of $B$ have degree at most three, we also have
$$
                 |R|\ge p+(2c-1)/3 .
$$
Together these give $|R|\ge p+\Omega(p^{2/3})$ in the latter
case. Thus at least $p+\Omega(p^{2/3})$ original vertices are
outside the $15p$ vertices of the blocks, even if every triangle
in the graph was initially chosen.

Indeed, at least $5p-1$ incidences leave the individual blocks,
since at most one pentagon position can have lost an exit to
the degree deficit. Subtracting $2(p-c)$ gives at least
$3p+2c-1$ incidences into $R$, proving the subcubic bound.

For $v\in R$ write $d_v$ for its number of incidences to $X$.
They meet different trees, since the unique path inside a tree
would give a ring with one $R$ vertex. No two members of $R$
meet the same two trees, by the analogous two-vertex ring.
The paths used in distinct trees are disjoint, including when
both incidences at a tree lead to a single block.

Pair off arbitrarily the $d_v$ incident trees, leaving one
unpaired if necessary. Draw the resulting $\lfloor d_v/2\rfloor$
edges on the $c$ trees in the color of $v$. This graph is simple.
Each color class is square-free. Adjacent edges of a square could
not have come from the same $v$, by the pairing. Nor could opposite
edges have come from one $v$, since then a neighboring edge would
share two of its trees. Thus a monochromatic square gives four
distinct $R$ vertices of one type, and joining the two incidences
in each tree gives the prohibited ring.

In a square-free simple graph of average degree $d$ the number
of unordered pairs of neighbors summed over vertices is at most
$\binom c2$. Convexity gives $d(d-1)\le c-1$. Hence both colors
together give at most $c(1+\sqrt{4c-3})/2$ edges. Since
$d_v\le1+2\lfloor d_v/2\rfloor$, the bound on incidences proves
(1). For example if $c\le p^{2/3}/4$ the subtracted term is at
most $3c^{3/2}\le3p/8$, and otherwise the subcubic bound gives
the asserted extra order of magnitude.

## A simultaneous selection test

Assume in addition that $B$ has least order among nonempty
dyadic-free graphs with $D\le1$. Form the following auxiliary graph.

* Keep every block of $X$ and every direct edge between them.
* Reserve any set of vertices of $R$ with **pairwise disjoint**
  neighborhoods in $X$. Keep them as vertices with all their
  incidences to $X$ and no other edges.
* At each unreserved vertex of $R$, independently choose at most
  one pair of its incident blocks and add an edge joining that pair.
  Discard that $R$ vertex.

**For every selection, every nonempty subgraph of this auxiliary
graph has deficit at least two.** In particular every selection
is 2-degenerate. A single selection giving a nonempty subgraph of
deficit at most one would contradict minimality.

The graph is simple by the ring exclusions with one or two $R$
vertices. It has smaller order than $B$ when $p\ge1$. Suppose a
nonempty subgraph had deficit at most one. It would have a simple
dyadic cycle of length $P=m+h$, with $m$ block visits and $h$
reserved vertices. Their disjoint neighborhoods imply $2h\le m$,
so $m\ge3$. Restore all selected two-edge links used on the cycle.
They involve distinct unreserved vertices, missing the reserved
ones. The resulting ring uses at most $m$ vertices of $R$, since
there is at most one between consecutive blocks. At each use
one original vertex for type $U$ and two for type $T$. Their
total $b$ satisfies $h\le b\le2m$. We have
$$
                    6m+b\le8P\le12m+b
$$
by $2h\le m$. The full interval of block sums therefore realizes
**exactly $8P$** on the original simple cycle, a contradiction.
This test permits arbitrarily many links of both lengths at once
and arbitrary degrees outside the clean triangles.

The bounds concern pentagons formed *after* shrinking triangles.
A graph with many triangles need not have many such pentagons.
Nor has it been shown that there must be a selection with a
sufficiently dense subgraph.

[The mixed nine- and ten-position theorem](LONGER.md) permits
other block sizes and simultaneous paths of up to three edges.

## Further consequences

* [Double visits](CODES.md) allow an entire even set of incidences
  on a pentagon to be paired simultaneously.
* [Tree averaging](BOUNDARY.md) and [three polynomial counts](POLY.md)
  strengthen the exterior bound, including for unrestricted degrees.
* [Larger scales](SCALES.md) cover every remaining allowed range
  of lengths under explicit restrictions on the contacts and links.
