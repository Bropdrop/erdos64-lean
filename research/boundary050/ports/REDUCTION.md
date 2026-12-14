# A second permissible root degree and the six-edge barrier

**Correction in [packet 051](../../boundary051/sparse/ROOT.md).**
For this enlargement require every cut with the root as the only
mark on its side to cost at least the root degree. At degree five
the earlier formulation fails on four parallel edges between two
marks and one pendant edge at the root. Include the split on
a tight root cut of size five before deleting unmarked edges,
as detailed in the correction. The degree-four input is unchanged.

Consider the following enlargement of the
[four-edge assertion](../../boundary049/packing/FAILURE.md#a-smaller-purely-combinatorial-target).
In a finite loopless multigraph there are at least two marks.
All unmarked vertices have degree at most three. All cuts
separating marks cost at least four. A distinguished root $t$
has degree **four or five**. Every other mark has degree four.
Impose the root cut condition above.
Choose any two or four incidences at $t$ and a matching on
them. We seek a single closed trail through all marks using
precisely those incidences at $t$ and the prescribed turns
there. Call the enlarged assertion $R$.

**Reduction.** If $R$ fails, choose a counterexample minimizing
the number of marks, then the number of vertices and finally the
number of edges. Suppressing unmarked stars as triples gives
a hypergraph $H$ on the marks with these properties.

* There are at least four marks. Direct edges are simple.
  A triple has three distinct marks. Copies are distinguished.
* Every bipartition with at least two marks on each side has
  at least **six** crossing hyperedges.
* Two nonroot marks connected directly share no triple. Any
  two nonroot marks in two common triples have exactly the
  **same** third member in both.

The reduction also works with any upper bound on the number
of marks. In particular a proof for these reduced instances
of $R$ up to some order settles the original test through
the same mark count. It is important to include the
degree-five root instances in that check.

## Basic simplifications

Use the [split and deletion argument](FINITE.md#reduction)
on four-edge cuts. On splitting, the side of the old root
retains the only possible degree-five mark. The other side
has its prescribed turns at a new mark of degree four.
Neither mark count increases. This leaves a hypergraph on
the marks, with pairs as direct edges and triples realized
by independent cubic stars. Every cut separating at least two
marks per side costs at least five by majority placement.
A cut always counts a crossing triple just once.

With root degree four, the small cases through three marks
are already known. With two marks there can be no triple
and degrees must agree. With three marks $t,u,v$ and root
degree five, let $h$ count triples. The numbers of direct
edges $tu,tv,uv$ are $(5-h)/2,(5-h)/2,(3-h)/2$, respectively.
So $h=1$ or $3$.

For two selected incidences, route each selected triple from
$t$ to either other member. One link between $u$ and $v$
completes the trail when the two ends differ. Two links
suffice when they coincide. Available links are the direct
$uv$ edges and unused triples. For $h=1$ choose different
ends if the triple is selected. For $h=3$ choose different
ends whenever possible, which is always possible in this
case. For four selected incidences, use selected triples so
that two arms end at each of $u,v$. If the given matching
already crosses between these groups, that suffices. For
$h=3$ we can ensure a crossing by choice of the ends, since
at most one arm is forced at either vertex and we can send
one arm of each matched pair to each vertex. For $h=1$ the
available links suffice if the triple is unselected. If the
triple is selected and both matched pairs stay within
their groups, change the end of the selected triple to the
other mark. This makes group sizes one and three and gives
a crossing pair. Use the direct $uv$ edge to correct parity.
In every case the graph with $t$ split according to the
prescribed turns is connected and even on its support,
so one Euler circuit suffices.

## Eliminating a cut of size five

Suppose $A$ and its complement each have at least two marks,
$t\notin A$, and exactly five hyperedges cross. Place the
centers with their majority. Contract each opposite side to
a new mark when working on the two sides separately. Keep
crossing incidences distinguished. Internal triples with
two members on the retained side and one on the contracted
side are still triples with the third member now the new mark.
A triple with only one member retained gives a direct edge.
This preserves exactly the cut counts of the lifted partitions.

First solve the side of $t$. Its new nonroot mark $m$ has
degree five. Decrease it to four in either of two ways.

1. If $m$ is on a triple, shorten that triple to the pair of
   other members.
2. Otherwise replace two edges $mx,my$ to distinct marks
   by one triple $mxy$. If all neighbors coincided, the set
   consisting of $m$ and that sole neighbor would have
   boundary at most zero, impossible with other marks present.

Other degrees stay fixed. Each cut loses at most one, and
only the singleton $m$ among singleton cuts can decrease.
Every nonsingleton cut had cost at least five. Thus the
hypotheses hold by majority placement, and there are fewer
marks. Keep the correspondence of the incidences at $t$
even when it belongs to a modified edge.

By minimality solve this smaller instance. A shortened edge
lifts through its original center. For the new triple $mxy$
replace a passage through $m$ and $x$ or $y$ by the corresponding
direct edge. A passage between $x$ and $y$ instead lifts to
$x,m,y$, with fresh edges. This increases the number of
incidences used at $m$ by two, to at most four by parity
and its restored degree five. All turns at $t$ persist.

Cut this trail at $m$. Apply minimality on the side of $A$,
now with the new degree-five **root**, asking for exactly
the used incidences and the turns given by the outside
segments. Substitution gives one trail in the original graph.
Thus every nontrivial mark bipartition costs at least six.
In particular, for any two nonroot marks $i,j$, their numbers
$p,h$ of common direct edges and triples satisfy
$$
                       2p+h\le2 .
$$
If one is the root, the analogous upper bound is three.
This proves simplicity and leaves the last assertion of
the reduction.

## Two triples sharing exactly two nonroot marks

Suppose $i,j$ are nonroot marks and $ijx,ijy$ are triples
with $x\ne y$. Their centers are $a,b$, respectively. Neither
an $ij$ edge nor any more shared triple is possible. Take as
one piece the four vertices $i,j,a,b$. The internal graph is
the square with all four edges between $\{i,j\}$ and $\{a,b\}$.
The six exits consist of the two at each of $i,j$ and the
single exits at $a,b$, leading to $x,y$.

Contract the piece to $m$. Replace $mx,my$ by a triple $mxy$.
If any of the four other exits belongs to a triple, shorten
one such triple to the other two members. Otherwise replace
the two edges coming from $i$ by one more triple at $m$.
This is possible by direct simplicity. The degree of $m$
is now four and all other degrees are unchanged. Each cut
lost at most two, so again all cuts separating marks cost
at least four. The number of marks has decreased.

Solve by minimality. Lift each new triple as in the previous
argument. If a new triple was used between its two non-$m$
ends call it a bypass. Restoring a bypass adds two used
incidences at $m$ and pairs them together in this particular
trail. Cutting the restored trail at $m$ gives an outside
matching $M$. **No bypass pair belongs to $M$**, since that
would isolate a circuit while $m$ was already visited before
that restoration. All turns of the root remain in the outside
segments.

We give the internal pairings explicitly. They need only form
one circuit with $M$. Each pair uses a trail, edge-disjoint
from the other pairs, together visiting both $i,j$. Repeated
marks are allowed. The center exits below are denoted by
$a,b$ themselves.

* For two selected exits, both centers cannot be selected,
  since that would require a bypass in addition to an existing
  visit. Two exits at $i$ can be joined around the whole
  square. An $i$ and a $j$ exit can use either center.
  An $a$ and an $i$ exit can use $a,j,b,i$. These cases
  and their symmetries exhaust the pairs.
* For four selected exits with no centers, the two cross
  pairings between the exits of $i$ and $j$ are possible,
  using one center per pair. With just center $a$ and two
  exits at $i$, join the $i$ exits to $a$ and $j$ in
  either order, using $ia$ and $i,b,j$. With both centers
  and one exit each at $i,j$, match the centers to these
  exits in either order. In each case at least one pairing
  differs from $M$. With both centers and both other exits
  at $i$, pair those two at $i$ and join $a,j,b$. This
  differs from $M$ because $a,b$ arose from a bypass.
  Interchanging $i,j$ or $a,b$ covers the other choices.
* For six selected exits, both artificial triples must have
  been bypassed, since each contributes at most one exit
  otherwise. Pair the two exits at $i$ together. They are
  a bypass pair so are not matched by $M$. Pair $a,b$ to
  the two exits of $j$ in either order using $aj,bj$.
  At least one order avoids every pair of $M$. A matching
  cannot contain an edge from each of the two different
  bijections between two sets of size two. Two perfect
  matchings on six points with no common pair form one
  circuit, since each alternating component requires at
  least four points.

In all cases the outside segments can be joined as required.
This proves the reduction.

There is also a restriction on the prescription at a
degree-five root in a minimal failure. Every **unselected**
incidence there must be direct. Otherwise shorten its triple
to the pair of other members. The root now has degree four,
all cuts separating marks still cost at least four, and the
number of vertices decreases by one. A solution lifts by
restoring the original center on the shortened pair.

## Why stopping below degree six matters

The stronger statement allowing a degree-six root is false
even for a prescribed **pair**. Take three marks $t,u,v$
with three parallel edges on each of $tu,tv$ and one edge
$uv$. All mark cuts cost at least four. Prescribe two
incidences at $t$ both leading to $u$. The only remaining
edge at $v$ would be $uv$, so no closed trail can visit it.
This example does not meet the degree bound on $t$ in $R$.
