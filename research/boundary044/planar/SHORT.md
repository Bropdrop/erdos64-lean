# A uniform cutoff independent of graph order

In the planar and fixed $K_{3,t}$-minor-free completion
cases the power can be bounded **independently of order**.
In fact a linear number of edge-disjoint witnesses can
be forced.

Fix $\epsilon>0$ and use either of these two classes.

* $G$ is planar and has a 3-connected completion $J$ by
  edge additions. The completion may be nonplanar.
* $J$ is a 3-connected completion excluding a fixed
  $K_{3,t}$ minor, $t\ge3$.

There exist $L,N,W<\infty$ and $\delta,\eta>0$ such that if
$n=|V(G)|\ge N$, at most $\delta n$ edges are added, and
vertex-disjoint simple paths of length at least $L$ in $G$
cover at least $\epsilon n$ vertices, then $G$ contains at
least $\eta n$ **edge-disjoint simple dyadic cycles of
length at most $W$ each**. No degree bound is required.

For fixed $s\ge2$, the same conclusion with constants
depending on $s$ holds for every sufficiently large
3-connected planar graph in which deleting any three-cut
leaves a component of order less than $s$. In this case
no path hypothesis is needed.

## Why a fixed scale suffices

First prove just the existence of one cycle of bounded
length. If false, take a sequence with $L,N,W\to\infty$
and $\delta\to0$ avoiding all powers up to $W$. The
[planar](CORE.md) and [minor](MINORS.md) counts give all
the splitting and small-side hypotheses of [the path
proof](../speed/HUBS.md), independently of dyadic exclusion.
Average degrees are bounded by the corresponding minor
edge bounds. In both classes every **simple minor of $G$**
on $v$ vertices has at most $dv$ edges for the same fixed
constant $d$.

Here are all changes needed for this increasing cutoff.

1. The limit is dyadic-free. Every fixed power is eventually
   excluded, so it is absent from each fixed ball almost
   surely. Take a countable union over exponents and radii.
2. In the count of paths of length $2^k-2$ between former
   neighbors of the deleted set $Y$, fix $k$ first. For
   large indices equal new ends and repeated pairs are
   excluded since $W\ge 2^{k+1}$. The simple graph of end
   pairs is a minor of $G$ by disjoint interiors, hence has
   at most $d|Y|$ edges without needing any further cycle
   exclusion.
3. All subsequent exclusions up to the dispersed-contact
   construction take place **in the limit itself**. This
   includes the one-end argument, positive speed and
   repeated contacts. For [dispersed contacts](../speed/BLOCKS.md)
   use the minor constant $d$ in the choice of branch
   probability. Fix the number of contacts $T$ and then
   the common power $P$ before transferring the ball
   events. Pass far enough in the sequence that $W\ge2P$.
   The retained graph has more than $d$ times as many
   edges as vertices. But a parallel pair already gives
   a simple cycle of length $2P$ by the exact lift. With
   no parallel pair the retained graph is a simple minor
   of $G$. Indeed contract each branch path, and for each
   connector use **one** of its passages, with interiors
   disjoint from the branches and all other passages.
   This violates the edge bound.

These contradictions prove a uniform cutoff. In particular
one never needs to bound the length returned by a general
high average degree theorem on the graph of branches.

## Disjoint witnesses and the planar application

For the edge-disjoint version one can argue directly by
contradiction. If it fails take $n,L,W\to\infty$ and
$\delta,\eta\to0$ with $\eta W\to0$. Delete all edges of
a maximal collection of edge-disjoint dyadic cycles of
length at most $W$. This deletes fewer than $\eta Wn=o(n)$
edges. The resulting graph still has the same completion
with $o(n)$ edges needed. Cutting the original paths at
the deleted edges gives $p=o(n)$ disjoint paths covering
at least $\epsilon n$ vertices. Discarding paths of order
below $\sqrt{n/p}$ loses at most $\sqrt{np}=o(n)$ vertices.
Thus the one-cycle result at coverage $\epsilon/2$ applies
eventually, contradicting maximality. At bounded maximum
degree $\Delta$ one also gets linearly many **vertex**-disjoint
cycles by greedy selection, since each selected cycle meets
at most $W\Delta$ others in the collection.

For the three-cut assertion argue
by contradiction along any sequence of increasing order in
which no $o(n)$ disjoint paths cover a positive fraction.
The [three-cut theorem](CLASSES.md) then forces disjoint
sides of orders at least $s$ with opposite sides of order
at least $s$, impossible. Formally, if the edge-packing
conclusion failed we could choose a sequence with
$W\to\infty$ and the maximum edge-disjoint packing fraction
tending to zero. The result already proved at each fixed
$\epsilon>0$ implies property (P) along this sequence, so
the three-cut theorem applies. This argument requires no
diameter or maximum-degree assumption.
