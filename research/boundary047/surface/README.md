# Linear genus or linearly many bounded powers

Let $Q$ be a finite simple 3-connected cubic graph in which every
three-edge cut isolates a vertex. Write $n=|V(Q)|$. At each site
use any of the four [pieces](../../boundary045/branching/FOUR.md)
of orders 1, 3, 7, 15, assigning the three incidences arbitrarily
as in that reduction. Optionally omit one site entirely, retaining
no edges to it. Call the resulting graph $G$. An omitted site
is called the root. The Euler genus is $2-\chi$ for a closed
connected surface of Euler characteristic $\chi$, so a handle
counts twice and a crosscap once.

**Theorem.** There exist absolute constants $N,W<\infty$ and
$\delta,\eta>0$ such that if $n\ge N$ and $Q$ has Euler genus
at most $\delta n$, then $G$ has at least $\eta n$ vertex-disjoint
simple cycles whose lengths are powers of two between 4 and $W$.
In particular the theorem includes $G=Q$. The
[seven-region extension](SEVEN.md) allows even nonplanar
replacement regions, with different absolute constants.

There is no assumption about short noncontractible curves or
the dual being simple. The bound $W$ here is non-effective.
A separate [finite inequality](STRICT.md) with cutoff **64**
holds for every cellular embedding. For example, if the dual
is simple with every triangle facial and no site is omitted,
the absence of such a short power requires
$n\le914(g-2)$, where $g$ is the Euler genus of the surface.

We use an exact finite certificate in the inequality and the
written [planar packing theorem](../../boundary044/planar/SHORT.md)
in the general result. The proof uses the classification and
Euler characteristic of compact surfaces, including
nonorientable surfaces.

## Short curves in a cubic embedding

Take a cellular embedding of $Q$ on a closed connected surface
of Euler genus $g\le\delta n$. Such an embedding is available
by taking a regular neighborhood of the connected embedded
graph and capping its boundary circles. The Euler characteristic
cannot decrease since a complementary surface with $b$ boundary
circles has Euler characteristic at most $b$. Take $n>4$.

In the dual $D$, take an inclusion-maximal collection of
vertex-disjoint loops, digons and nonfacial triangles. Here a
digon uses two distinct parallel edges between distinct ends.
A triangle uses three distinct vertices. Let $t$ count the
chosen curves. They are pairwise disjoint simple closed curves
on the surface.

None bounds a disk. Indeed a disk boundary would separate two
nonempty collections of dual triangular faces. These are the
two shores of a primal edge cut consisting of just the edges
crossed by the curve. Each side contains a face since it is
open off the embedded dual edges. Edge connectivity rules out
one or two crossings. With three, one shore must be a single
primal vertex. Its dual triangle has precisely the three
boundary edges and is facial, excluded by choice.

Take a maximal packing of vertex-disjoint cycles of allowed
power lengths through 64 in $G$, of size $p$. Forbid all
sites met by the packing, at most $64p$, and the optional
root. Every cycle avoiding the forbidden sites also avoids
the entire packing. Mark in $D$ all vertices of the $t$ curves
and all corners of the forbidden faces, at most
$3(t+64p+1)$ vertices. By maximality every loop, digon and
nonfacial triangle meets the marks. The [strict charge
inequality](STRICT.md) yields
$$
                  n\le914(g-2)+1998(t+64p+1).                 \tag{1}
$$
For $n\ge20000$, $g\le n/10^6$, either
$p\ge n/(8\cdot1998\cdot64)$ or $t\ge n/4000$.
We continue in this second case.

## Cutting along all the curves

Cut the surface along the $t$ curves. Say $s$ are one-sided,
so the pieces have $2t-s$ boundary circles altogether.
Each one-sided cut gives a single circle double covering its
curve. Each two-sided cut gives two circles. Let $m$ be the
number of pieces. The incidence multigraph on these pieces
has one edge per two-sided cut joining the pieces at its two
boundaries, allowing a loop. It is connected because restoring
a one-sided identification only affects one piece. Hence
$m\le t-s+1$.

No piece is a disk. A disk with a boundary from a two-sided
cut would exhibit a disk bounded by the original curve. A
disk on a one-sided cut would be the entire cut surface and
$t=1$, excluded by the bounds above.

Write $B$ for the sum of the Euler genera of the pieces after
capping. Euler characteristic is additive when cutting along
these circles, since a circle and a regular neighborhood of
each curve have characteristic zero. Thus
$$
              2-g=2m-B-(2t-s),\qquad B\le g-s .
$$
All pieces have nonpositive Euler characteristic. Those with
negative characteristic $-a$ have at most $2+a\le3a$ boundary
circles each. Their total number of boundary circles is at
most $3(g-2)$. The zero-characteristic pieces are annuli and
Möbius bands, the latter numbering at most $B$. Hence if $b$
is the number of boundary circles at nonannular pieces then
$b+s\le4g$. There are at least $t-2g$ annuli.

Keep only the annuli in the incidence multigraph. They form
paths, isolated vertices and possibly a cycle, counting loops
and double edges as possible cycles too. A cycle uses both
boundaries at every annulus on it, so by connectedness it must
be the entire multigraph. Open such a cycle by leaving one
interface cut. There are at most $2g+1$ chains, counting each
isolated annulus as a chain, because endpoints in the path
case cost two boundary circles per chain among the $b+s$
possibilities. Remove any annulus containing the primal root,
if present, splitting at most one chain. At least
$t-2g-1\ge n/6000$ annuli remain in at most $2g+2$ chains.

## Planar graphs inside the chains

Glue each chain only along its consecutive interfaces. This
gives an annulus, hence is planar. Keep all primal vertices
in it and all primal edges uncut in it. In particular keep
the crossings between successive annuli. Discard every
primal edge cut at either remaining boundary, even if both
ends are in the chain. Boundary circles from ordinary cuts
have at most three crossings. One from a one-sided cut
has at most **six** because of the double cover. Thus the
result has at most twelve ends of missing edges.

The primal vertices inside a single annulus are nonempty and
connected there. They are the centers of its dual triangular
faces, joined across every interior edge. A path between two
face interiors in the open annulus can avoid dual vertices
and cross edges transversely, giving precisely such a face
walk. Each consecutive pair of annuli has at least one
crossing edge. Choose one per interface. Inside each middle
annulus join its two selected ends by a simple path, allowing
a single vertex if they coincide. This gives a simple path
meeting every annulus, also allowing a single vertex for
a chain of one.

Now expand each retained site fully. These graphs on the
different chains are vertex-disjoint subgraphs of $G$.
Each is planar because every replacement is a succession
of triangle expansions, possible with any order of the
three incident edges. The path lifts to a simple path
meeting at least as many vertices by using a passage in
each visited piece, stopping at the ports in its end pieces.
Thus a chain of $k$ annuli gives a planar graph of order
$u\ge k$ with a path on at least $k$ vertices.

For $u\ge4$ completing the at most twelve exposed ends to
a clique makes this graph 3-connected, requiring at most
66 added edges. Indeed the full expansion of $Q$ (using
a singleton at any omitted root) is 3-connected by
[triangle expansion](../../boundary046/core/README.md#why-the-threshold-improves-by-a-fixed-amount).
After up to two vertex deletions in the chain, any two
survivors can be connected in that full graph. Shortcut
each excursion outside the chain and each missing edge
via the clique on the surviving ends, dropping repetitions.
This proves the completion claim. The added edges are
used only to check a hypothesis.

## Packing

Use the [uniform planar theorem](../../boundary044/planar/SHORT.md)
at coverage $1/600000$, with its constants
$L,N_0,W_0,\delta_0,\eta_0$. Fix an integer
$$
           M\ge\max(4,L+1,N_0,66/\delta_0).
$$
Take $N=10^6 M$, $\delta=1/(10^6 M)$. Discard chains with
$k<M$, losing at most $M(2g+2)\le4n/10^6$ annuli. Discard
those with $k<u/600000$, losing at most
$15n/600000=n/40000$ annuli because the expanded graphs
are disjoint. At least $n/10000$ annuli survive.

On every remaining chain the displayed path has length at
least $L$, covers the required fraction, and 66 added edges
are within the completion budget. Thus its graph contains
at least $\eta_0 u$ edge-disjoint simple cycles of power
lengths through $W_0$. They are vertex-disjoint because
the actual chain graph is subcubic. Summing over chains,
the result follows with
$$
       W=\max(64,W_0),\qquad
       \eta=\min\{1/(8\cdot1998\cdot64),\eta_0/10000\}.
$$

The theorem forces linear Euler genus in any unbounded
sequence of surviving primitive cubic cores of this kind.
It leaves open cores of larger genus, general degree
patterns and the finite orders below its cutoff.
