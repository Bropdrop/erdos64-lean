# Three simultaneous sum tests using two real regions

Assume a failure of Erdős 64 and take the
[one-deficit minimum and the graph with an actual return](../../boundary034/rotations/BRIDGE.md)
$B,H$. A cycle of length $2^j$, $j\ge2$, is called dyadic.
Recall that every smaller nonempty simple graph than $B$
of total degree shortfall at most one from degree three has
a dyadic cycle. Every nonempty vertex-proper subgraph of
$H$ has [shortfall at least three](../../boundary039/minimum/README.md#subgraph-minimality-while-keeping-the-return).

A **real region** means the following data from the
[triangle completion](../../boundary040/minimum/COLLAR.md#the-choice-of-region).

* An induced subgraph $F$ of $H$ has three distinct degree-two
  vertices called ports. All other vertices have degree at least
  three in $F$ and keep every neighbor they had in $H$.
* Adding a new center adjacent to the three ports gives a
  3-connected graph $J_F$.
* There is a tree in $B$ with precisely these three leaves and
  all other vertices outside $F$.

Choose any two ports. Write $L(F)$ for **all** lengths of simple
paths between them in $F$, and $L^+(F)$ for the lengths at least
two. The path may use the third port.

**Theorem.** There is a dyadic-free $K=J-e$ of order at most
$|H|$, with $J$ simple and 3-connected and both ends of $e$ of
degree two in $K$, satisfying the following statements.

1. For any two real regions $F_1,F_2$ with
   $|F_1|+|F_2|<|K|$, and **any** independent choice of a
   port pair in each, each of the following sets contains a
   power of two at least four:
   $$
         L^+(F_1)+L^+(F_2),\qquad
         L(F_1)+L(F_2)+1,\qquad L(F_1)+L(F_2)+2.             \tag{1}
   $$
   The three powers and paths can differ. Regions may overlap
   in $H$ or even be the same, since comparisons use separate
   copies.
2. Take any simple path or cycle $P$ in $K$ with at least four
   vertices. After omitting at most six specified components
   of $K-V(P)$, consider any two different remaining components
   of order at least two with exactly three edges to $P$ at
   distinct positions. Choose two of these positions per
   component. Let $A_i$ be all simple passage lengths between
   these positions with interior in the respective component,
   using the two designated attachment edges. Then
   $$
       (A_1\setminus\{3\})+(A_2\setminus\{3\})-4,\qquad
        A_1+A_2-3,\qquad A_1+A_2-2                         \tag{2}
   $$
   each contain a power of two at least four. This holds
   simultaneously for every such pair and every choice
   of positions. The individual tests of
   [packet 040](../../boundary040/minimum/COLLAR.md) hold too.

We retain the private-contact conclusion of packet 039 with
these omissions. The repairs involve only graph comparisons.
In particular (1) need not describe cycle lengths of $B$.
The actual exterior for each real region is still its own tree.

## Two-region completions

In addition to $H$ and the two
[earlier candidate forms](../../boundary040/minimum/COLLAR.md#the-choice-of-region)
allow the following graphs. Take disjoint copies of two real
regions with ports $p_i,q_i,r_i$ for $i=1,2$. For each of the
two pairs $p_1,p_2$ and $q_1,q_2$ either join its members by
an edge or identify them. Call the number of joining edges $j$.
Join $r_1,r_2$ by an edge $e$. This gives the completion $J$,
and we use $K=J-e$. For $j=0$ use the following rule on the
common vertices $p,q$.

* If both regions contain the edge $pq$, keep just one copy.
* If exactly one contains it, delete it.
* If neither contains it, leave them nonadjacent.

The graphs are simple. The only degrees below three in $K$
are those of the two $r_i$. A single identified port has
degree four before any edge simplification. When both pairs
are identified the possible simplification or deletion
reduces each merged degree by at most one.

To check 3-connectivity first keep $pq$ when present, ignoring
duplicates. Each $F_i$ is 2-connected by deleting the center
from $J_{F_i}$. Also after deleting at most two vertices of
$F_i$, every surviving component contains a surviving port,
by connectivity in $J_{F_i}$ with the center still present.
Delete at most two vertices of $J$, counting a deleted shared
vertex as lost in both regions. If each region loses at most
one vertex, both survivors are connected and at least one of
the three connections survives. If one region loses two
vertices and the other loses at most one, the other is
connected and every surviving port of the first region
still connects to it. Indeed both deletions were in the
first region. If both lose two vertices, the two shared
ports were deleted, so on each side every surviving component
contains its remaining port $r_i$, and $e$ connects the sides.

Now take the case where exactly one side, say $F_1$, had
the edge $pq$. Even after its deletion the same proof works
if either $p$ or $q$ is among the two vertices removed.
If both survive and $F_2$ loses at most one vertex, its
surviving path between $p,q$ replaces that edge. Otherwise
both vertices removed lie in $F_2$ away from $p,q$, so
$F_1$ is intact and $pq$ was not a bridge of $F_1$.
This proves 3-connectivity in every case.

Take a smallest dyadic-free $K$ among all the candidates.
There is at least $H$. Thus no comparison of the above form
on fewer than $|K|$ vertices is dyadic-free. A dyadic cycle
in such a comparison cannot lie in a single region. For $j=2$
it uses both joining edges and one path on each side. For $j=1$
it must pass through both the common port and the joining
edge, using one path on each side. For $j=0$ it must pass
through both shared ports, with one path on each side. Even
when the merged edge $pq$ remains, a cycle using that edge
lies entirely in one of the two original regions, since the
other $p$–$q$ path cannot switch sides. Hence both paths
have length at least two. This proves (1). More precisely,
the individual test with $j$ joining edges requires only
$|F_1|+|F_2|-(2-j)<|K|$.

## Why real regions persist under the comparison

For $K=H$ omit components meeting its two terminals. In the
one-region forms omit components meeting any of the three
ports or the new vertex or triangle. This costs at most
four since surviving vertices of the new clique are connected.
In the two-region form omit components meeting any of the
six ports. Each other component $C$ belongs entirely to
one side $F$ and avoids all ports. Every edge at $C$ lies
in that $F$, with exactly its actual incidences in $H$.
Here we work within that one copy, even if the other copy
was made from overlapping data.

We give the private-contact argument to verify its use after
the identifications. Each nonomitted component has at least
three contacts on $P$, by 3-connectivity of $J$ and the
omissions. Suppose all but one of its contacts lie in a set
$U$ of positions, the remaining one being $x$. Write $m$
for its number of edges to $x$. We want a power-length path
of length at least two between distinct members of $U$ with
interior in $C$ if $m=1$ and in $C\cup\{x\}$ otherwise.

When at least three edges from $C$ reach $U$, apply the
[contact comparison](../../../Erdos64/CollapseContacts.lean)
as in [packet 040](../../boundary040/minimum/COLLAR.md#descent-with-actual-exterior-trees).
A common neighbor immediately gives length two. Otherwise
the new hub repairs all shortfalls except possibly one at the
sole neighbor of $x$ when $m=1$, or at $x$ when $m\ge2$.
There are at least three vertices of $P$ outside the retained
part. The smaller-order comparison in $B$ and splitting the
hub give the path, since closing to one member of $U$ alone
would give a dyadic cycle in $K$.

In the remaining case there are just two edges to $U$ with
distinct inner ends $p,q$, having dealt with any common
neighbor. Let $D$ be the induced graph on $C$ if $m=1$
and on $C\cup\{x\}$ otherwise. In the added forms of $K$,
$x$ belongs to the same side $F$ as $C$ even when $x$ is
a shared vertex. When retained, $x$ contributes precisely
its edges to $C$ in $D$. Thus $D$ is an induced subgraph
of $H$ under that side's original identification with its
real region. It is vertex-proper since $|P|\ge4$ and
$|K|\le |H|$; for $K=H$ this also follows directly.

By [subgraph minimality](../../boundary039/minimum/README.md#subgraph-minimality-while-keeping-the-return)
the deficit of $D$ is at least three. The upper bound is
two plus at most one, coming from the removed incidence at
$x$ for $m=1$, or $x$ itself for $m\ge2$. Thus $m=1,2$
and the deficit equals three. There is no leaf since peeling
it would decrease deficit. The inner ends $p,q$ and the
third port $r$ (the neighbor of $x$ when $m=1$, otherwise
$x$) are distinct with degree two. All other vertices keep
every neighbor in $H$.

Use as ambient graph **$J_F$**, the original completion
of this one real side, or $H$ with its completion edge
if $K=H$. All edges leaving $D$ there have their inner
end among $p,q,r$. This remains true if $x$ was a shared
port since it is then $r$ whenever retained. The
[real exterior proof](../../boundary039/pairs/REDUCTION.md#the-new-completion-and-its-real-exterior)
therefore applies. Explicitly, adjoining a center to the
ports of $D$ preserves connectivity after deleting any two
vertices of $D$ by replacing exterior excursions with walks
through the center. On deleting the center and one vertex
of $D$, every surviving component must contain at least
two ports. Otherwise it would be separated by removing
that vertex and at most one port in the ambient graph,
since a lone surviving port cannot form a singleton component
after one deletion. Hence there is just one component.
Every component outside $D$ in the ambient graph touches
all three ports. A tree through one such component gives
the required three leaves. Expand any use of the former
center by the corresponding part of its real tree in $B$,
or the former completion edge by the actual return for $H$.
The inserted interior avoids the old real side. In particular
this construction never has to realize the other copy of
the comparison in $B$.

Thus $D$ itself is a real region. The single-vertex addition
joining a new vertex to $p,q$ has order at most
$|K|-|P|+2<|K|$, with $|P|$ counting vertices. It has a
dyadic cycle using the added vertex. Replacing its two
edges by the two actual attachment edges to $U$ gives the
required path.

For a component of order at least two with three single
attachments, the inner ends must be distinct. Two vertices
alone cannot have the required degrees, and in larger
components removing at most two inner ends would otherwise
separate a remaining vertex. Take $m=1$ for any choice of
the third attachment, showing the whole component is a
real region. The three individual tests in
[the triangle proof](../../boundary040/minimum/COLLAR.md#pricing-the-triangle)
apply since both the one-vertex and triangle additions
cost fewer vertices than $|K|$. Two distinct such components
have total order at most $|K|-|P|$. Apply (1) and use
$A_i=L(F_i)+2$ to obtain (2).

## Size and transfer

For nonempty $S\subseteq V(K)$ with $s=|S|$ we have
$$
                   \#\mathrm{components}(K-S)\le6s+24.
$$
Indeed for each of at most two real sides remove its three
ports and its copy of $S$ from $H$. The remaining components
inside that side are entire components in $H$ after those
deletions, by the preserved incidences. The
[component bound for $H$](../../boundary039/pairs/REDUCTION.md#which-scale-survives)
gives at most $3(s+3)$ per side. Restoring at most six
ports increases the count by at most six. In the one-side
forms the added clique costs at most one further component
besides restoring three ports. The original $H$ already
satisfies the stronger bound $3s$.

For example the [flow argument](../../boundary039/pairs/PACKING.md#counting-private-positions)
now works with capacity $64\lfloor\log_2\ell\rfloor$ at
each position for the nonomitted components, where $\ell$
is the longest simple path length in $K$. For a set of
$t\ge2$ positions and $L=\lfloor\log_2\ell\rfloor$,
there are at most $(2t-3)L$ distinct private positions as
before. The component count after their deletion together
with the $t$ positions is at most
$6(t+(2t-3)L)+24\le32tL$. Counts for $t<2$ are zero.
Twice this bound pays the flow demands.

For transfer in the two-side case each side separately
has its own actual three-leaf tree outside the corresponding
region in $B$. A cycle within one side already occurs in
$B$. A cycle through both sides gives a path between ports
in each. One may close either path through its own actual
tree, recomputing the length. The comparison itself gives no
right to treat the artificial cost $j$ as the cost of real
exterior paths.
