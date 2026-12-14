# Logarithmic treewidth or an actual bounded cycle

Let $Q$ be a finite simple 3-connected cubic graph with only
trivial three-edge cuts. For $U\subseteq V(Q)$ write $m=|U|>0$
and let $b$ count outgoing edges. Allow any assignment of the
[seven regions](../../boundary046/obstruction/README.md#seven-exact-regions)
to the sites of $U$. Write $F$ for the expansion using the
edges of $Q[U]$, possibly just $Q[U]$ itself.

**Theorem.** There is an absolute finite $W$ and, for each fixed
$t\ge5$, a constant $A_t$ with the following property. Suppose
$Q[U]$ has no $K_t$ minor. For any integer $k\ge1$, either $F$
has at least $k$ vertex-disjoint simple dyadic cycles of length
at most $W$, or
$$
 \operatorname{tw}(Q[U])\le
 A_t\sqrt{b+k}\,\log\left(2+\frac{m}{b+k}\right).                \tag{1}
$$
In particular a surviving whole core or core minus one site
in any fixed proper minor-closed class has treewidth $O(\log m)$.
The constant in this statement can depend on the class. Excluding
a fixed graph implies excluding the clique of its order.

This treats classes permitting all $K_{3,s}$ minors. At the price
of the width hypothesis it goes beyond the
[complete bipartite exclusion](README.md). The width estimate
uses rapid growth **toward** the boundary of a planar disk. It
would be wrong to assume that many nested cycles alone make the
boundary small compared with the interior.

## Finding many disjoint regions with four specified corners

We detail the external inputs. We use the
[linear grid theorem of Demaine and Hajiaghayi, Theorem 2](https://erikdemaine.org/papers/GridMinors_Combinatorica/paper.pdf)
and the chain argument of
[Chuzhoy, Improved Bounds for the Flat Wall Theorem, Sections 4–6](https://arxiv.org/pdf/1410.0276).
We use the wall chain and the implication from disjoint corner
crossings. We give our own [contact argument](CHAIN.md) to
avoid identifying different ends on one subdivided grid edge.
We make no use of a flatness assertion prescribing every peg.
The distinction matters in view of
[Arnon, Definition 9 and Appendix A](https://arxiv.org/pdf/2304.02701).

Work inside a component $G$ of $Q[U]$ attaining the treewidth.
Given integers $l,r\ge1$, if
$$
              \operatorname{tw}(G)>c_t\sqrt l\,(r+1),          \tag{2}
$$
we can find $l$ vertex-disjoint subgraphs $X$ of $G$, each with
a wall $B$ of height and width at least $20r+40$, its perimeter
$\Gamma$ and its four corners in cyclic order. The properties
needed are as follows.

* All vertices of $X$ off $\Gamma$ retain every incident edge
  in $G$.
* There are no two disjoint paths in $X$ joining opposite
  corners of $B$.

Here a wall is a subdivision of a rectangular brick wall, with
alternate vertical grid edges deleted as in Section 2.2 of
Chuzhoy. Indeed take $T=\binom t2$ and a basic
wall size $z=20r+80+24t$. With $N=O_t(\sqrt l)$ choose
$N(N-2)-2\ge l+200T+100$.
For large enough $c_t$ we have a grid minor of side at least
$2N(z+1)$ by the linear grid theorem. It contains the elementary
wall of size $N(z+1)$ as a subgraph. A minor model of a subcubic
graph gives its subdivision by taking a tree within each
branch set through the required contacts and routing from
their median, with the evident choice for degree two or
repeated contacts.

Apply [the chain argument](CHAIN.md) to this wall in $G$.
It gives exactly the two stated properties.

## A planar interior in the actual graph

Discard those $X$ containing an end in $U$ of an outgoing
edge. At most $b$ are lost. In a remaining $X$ every vertex
off $\Gamma$ retains every incidence in **$Q$**.

Apply the [two-path theorem in disk form](RAYS.md#the-two-path-theorem)
to $X$ with its four corners. In its disk drawing, connected
deleted sets $D$ have at most three neighbors and distinct
sets have no edges between them. Triples are completed to
facial triangles. Keep any extra edges from splitting a
deleted set into components.

Each $D$ avoiding $\Gamma$ is a singleton. Otherwise absorb
each of its outside neighbors with at least two edges into it.
There are at most three outgoing edges left and at least two
vertices still outside by the size of $\Gamma$, contradicting
primitivity. Restore these singletons as stars inside their
facial triangles, keeping the triangle edges. Two such stars
cannot need the same triangle. Their two centers and three
common neighbors would have a cut of size at most three and
at least two vertices outside. We obtain a plane graph $L$.

The remaining deleted sets all touch $\Gamma$. The perimeter
with the missing stretches shortcut along the completed edges
gives a connected closed walk $Z$ containing every surviving
perimeter vertex. Each remaining $D$ has at least two distinct
neighbors on $\Gamma$ by the four surviving corners. In
particular every neighbor of $D$ in $X$ belongs to $Z$ or
is adjacent to it in $L$.

Take a central rectangular subwall $B_0$ inset by at least
four rows and columns on every side, of both dimensions at
least $10r+20$. It is 2-connected and has four disjoint
paths to the four corners of $B$. For example continue up
from two separated columns near its top left and top right,
then outward along the top row. Use the analogous two paths
below. **No remaining $D$ meets $B_0$.** At most one neighbor
of $D$ is off $\Gamma$. Removing that neighbor if necessary
leaves $B_0$ connected. If $D$ meets it, all of $B_0$ except
possibly that neighbor lies in $D$. The four disjoint paths
now give four distinct neighbors of $D$, taking a path's
start itself if it is the exceptional neighbor. This is
impossible. Thus $L$ contains the actual $B_0$.

Use $r+1$ vertex-disjoint nested rectangular perimeter cycles
in $B_0$, leaving a central brick. Concretely take successive
rectangles by moving each bounding row and zigzag column
inward by two, retaining a central row and column well inside
the last rectangle. For each perimeter $C$ the central column
between the top and bottom of $C$ joins opposite sides through
the same central vertex $x$. Stop at the inner ends of any
row overlaps. The central row extended left and right from
the two sides of $C$ reaches $\Gamma$ outside the rectangle,
using the outer ends of the column overlaps. These two routes
can still reach $Z$ in $L$ avoiding $C$ after leaving it.
At the first entry into any still deleted set shortcut from
its preceding vertex to a perimeter neighbor of that set,
using the completed clique. If the preceding vertex is the
starting point on $C$, this uses an edge straight from it to
$Z$. The resulting exterior connection between the two sides
through $Z$ contains a simple path. It avoids the interior
of the central column segment, since the row extensions lie
outside the rectangle and $Z$ misses $B_0$.

The four ends alternate on $C$. Consequently the column
segment and this exterior path are on opposite sides of $C$
by planarity. The whole of $Z$ is on the side opposite $x$
because it is connected, avoids $C$, and connects to the
two row ends from that side. This argument needs no assumption
about uniqueness of a wall embedding.

Every vertex strictly on the $x$ side of $C$ retains all
its actual incidences in $L$. It cannot be on $\Gamma$ or
neighbor a remaining deleted set, since it is neither on $Z$
nor adjacent to $Z$. In particular every route from $x$
to the perimeter $\Gamma$ in $X$ must meet $C$. The same is
true in $Q$ up to the first visit to $\Gamma$, since no edge
out of $X$ was lost away from $\Gamma$. With $r+1$ disjoint
cycles separating $x$ from $\Gamma$, the radius-$r$ ball
in $Q$ is contained in $X$ and induces a planar graph.
Indeed up to distance $r$ no path from $x$ can have reached
$Z$ or a still deleted set. A first step into a deleted set
would have to leave a vertex on or next to $Z$, already
reached across all the separating cycles. All actual edges
between the ball vertices occur in $L$.

## Exponential cost and the width estimate

Use the [local planar bound for substitutions](../../boundary047/primitive/PATCHES.md#allowing-substitutions-in-the-planar-assertion)
with constants $C_0,W$. Unless the expansion of this ball
contains the required cycle, each concentric ball $S$ through
radius $r$ satisfies $|S|\le C_0(1+b(S))\le2C_0 b(S)$.
These sets are proper since they miss $\Gamma$. At the next
radius at least $b(S)/3$ new sites appear by cubicity. Thus
the radius-$r$ ball costs at least
$$
                  \lambda^r,\qquad \lambda=1+1/(6C_0)>1 .
$$

Take $s=b+k$ and $l=2s$. If (2) holds, at least $2s-b$
of the disjoint regions survive. Either $k$ of their balls
give the stated cycles in disjoint site sets, or at least
$s$ balls cost $\lambda^r$ sites each. Take
$r=1+\lceil\log_\lambda(2+m/s)\rceil$ to make the latter
impossible. Absorbing constants gives (1).

The logarithm is a remaining loss, even when $b=0$. This
proof does not rule out deep planar disks growing rapidly
outward in a graph of still larger order, or large graphs
of bounded width above the established thresholds.
