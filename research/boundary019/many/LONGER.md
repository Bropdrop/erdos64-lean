# A simultaneous projection for nine and ten triangle positions

Use the [same graph $Q$](README.md). Assume $B$ is a nonempty
dyadic-free graph of least order subject to $D(B)\le1$, with no
upper degree bound. Take **any** vertex-disjoint family of cycles
of lengths nine or ten in $Q[T]$. Call each cycle a block. In
particular these may be mixed, and there is no hypothesis on
whether the other cycles have been covered.

**Theorem.** Select paths in $Q$ joining different blocks, with
no block vertices internally. Require disjoint interiors, at most
one path per block pair, and on each path at most four units of
internal weight, counting each $T$ vertex twice and each $U$
vertex once. Direct edges and paths of up to three edges all
qualify, as do some longer paths. The graph of the selected pairs
on the blocks has deficit at least two on every nonempty subgraph.
In particular it is 2-degenerate.

## Proof and small arithmetic check

A turn between positions at circular distance $d$ in a block
of length $g$ uses $d+1$ or $g-d+1$ triangles. Its menu of
contributions to the original simple cycle is
$$
 M(g,d)=[2(d+1),3(d+1)]\cup[2(g-d+1),3(g-d+1)].
$$
These are inclusive integer intervals. The two positions must be
distinct since vertices in $Q[T]$ have degree at most three. For
each of the nine possible pairs $(g,d)$, use the displayed menu.
Any two menus have 32 in their sum. **Any four menus have every
integer from 48 to 72 in their sum.** The short [checker](longer.py)
enumerates the 45 unordered pairs and 495 unordered quadruples
with repetitions, starting at $\{0\}$ and successively adding
every element of each menu. Order can be forgotten because
the choices are independent and addition commutes. Run

    python3 research/boundary019/many/longer.py

If a nonempty subgraph of the selected graph has deficit at most
one, order minimality supplies a simple dyadic cycle on $P$ blocks.
It is smaller than $B$ since each block stands for at least 27
original vertices. Restore its links, keeping the short route at
each internal $T$ position. Their total internal contribution is
some $0\le b\le4P$. Partition the $P$ turns into groups of four.
Their contributions realize every integer from $12P$ to $18P$,
so choose exactly $16P-b$. Each block is used once and the
interiors are disjoint outside the blocks. At each visited
triangle the route connects different corners and visits no
other triangle. This is a simple cycle of length $16P$ in $B$,
a contradiction. This proves the theorem.

## Direct edges and the boundary

There are no chords of a block in $Q$. They would split it into
two cycles with lengths summing to 11 or 12, impossible when the
only permitted lengths below nine are five. Direct edges between
two blocks cannot be parallel after contraction, by the two-menu
sum 32. Thus the theorem applies simultaneously to **all**
direct edges. With $q\ge2$ blocks there are at most $2q-3$ such
edges by peeling vertices of degree at most two. The individual
blocks have at least $9q-1$ exits in total by the degree deficit
bound. At least $5q+5$ edges therefore run from those blocks to
the rest of $Q$. In the subcubic case this requires at least
$\lceil(5q+5)/3\rceil$ vertices outside the blocks in $Q$.

## Mixing with pentagons

Take also disjoint pentagon blocks in $Q[T]$ missing all the
nine- and ten-position blocks. Use direct edges between these
two families. At each ten-position block keep at most one
incidence in each pair of diametrically opposite positions.
Then this bipartite incidence graph is simple and has deficit
at least two on every nonempty subgraph.

Indeed $M(5,e)+M(g,d)$ contains 16 except when $(g,d,e)=(10,5,2)$,
as checked for all 18 possibilities in the same script.
This excludes parallel retained edges and makes every alternating
ring of $2m$ blocks expand to a simple cycle of length $16m$.
Each consecutive pair of turns can be dealt with independently.
A dyadic ring is impossible, and the smaller-order argument again
gives the deficit bound. The restriction on opposite positions
matters here, since the exceptional sumset is exactly $[18,30]$.

These are finite arithmetic checks within written arguments. The
results do not imply that the needed families or a successful
selection always exist.
