# Disjoint links between different cycles after simultaneous replacements

Work in a hypothetical [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
$B$. This is a nonempty finite simple graph of least order with
no simple cycle of length $2^k$ for $k\ge2$ and
$\sum_v(3-\deg_B v)_+\le1$. There is **no maximum degree bound**.
Any ordinary counterexample would ensure such a minimum exists.

Let $\Omega$ be a nonempty vertex set of size $n$, with external
vertex boundary $\partial\Omega=N_B(\Omega)\setminus\Omega$.
Pack the **maximum number** of disjoint cycles in $B[\Omega]$
of length less than $M$, minimizing total length to break ties.
Call these original cycles blocks. We allow $M=\infty$.

**Theorem.** There are absolute constants $c,\delta>0$, a power
of two $P\ge8$, and integers $2P\le T<M_0$ such that whenever
$|\partial\Omega|\le\delta n$ and $M\ge M_0$, the following
is possible for **every** such original packing.

* Replace some of its blocks of length at most $2P$ by cycles of
  length at most $T$, each meeting the block it replaces. The
  resulting packing is still maximum in number.
* In this one packing find at least $cn$ **vertex-disjoint**
  simple paths of **one common** length in $1,2,4,\ldots,P$,
  joining different blocks and internally disjoint from the whole
  resulting packing. All paths and replacements are inside $\Omega$.

For the **uncapped** optimization $M=\infty$ one can require
$P=8$ with its own absolute constants. Only blocks from triangles through
cycles of length 16 can then require changes. The
[explicit version](FINITE_LINKS.md) needs only four junction bounds
and exclusion of cycles of lengths 4, 8 and 16. The new packing need
not retain the minimum total length. This qualification is important.

For $\Omega=V(B)$ and fixed $M=M_0$, greedily selecting paths
whose two blocks have not yet been used costs fewer than $2M_0$
paths per selection, by endpoint disjointness. Thus there are
linearly many **pairwise vertex-disjoint pairs of bounded cycles
joined by a path of a common dyadic length**. The pairs include
the entire two cycles and the joining path. One may also make
both cycle lengths fixed by pigeonholing. This conclusion uses
no degree cap even on the endpoints.

## 1. A way to make all choices at once

We prove the two assertions together. Consider a move inside $\Omega$
involving two distinct original blocks. Each short one (length at most $2P$)
may be kept or replaced by a cycle of length at most $T$ meeting
it. Each long one stays unchanged. The resulting two cycles
must be disjoint. Add a path of one of the specified lengths
between them, avoiding both internally. Require each replacement
to avoid all original blocks other than its own. Require the path
to avoid all original blocks except the two in the move. These
conditions permit discarded portions of an old short cycle to be
used by the path.

Reserve the path, and for each short block in the move reserve
both its old and new vertex sets. On long blocks only the path
endpoints are reserved. Thus each move costs at most
$C=2(2P+T)+P+1$ vertices. Take any maximal family with disjoint
reservations. All its moves can be made simultaneously. A short
block occurs at most once and a shared long block never changes.
No path hits a replacement from a different move. Hence the
maximum number of blocks is preserved, and we can keep the most
frequent path length.

Suppose the theorem fails. For integers $j\to\infty$, $j\ge3$,
use $P=2^j$ in the general case and $P=8$ for the separate
uncapped assertion. Put
$$
 b=(1+4P)^j,\quad h=jb,\quad T=2P(1+8P)^h,\quad
 M_0=T+1 .
$$
We can take failing instances with $|\partial\Omega|\le n/(jb)$
and fewer than $n/(Cjb)$ moves, by asking for
$c=1/((1+\log_2 P)Cjb)$. Write $X$ for the boundary together
with all reservations. Thus $|X|\le2n/(jb)$. The **only** original
blocks removed from consideration are the short blocks in these
moves. Their entire vertex sets lie in $X$. All remaining short
blocks avoid $X$. A remaining long block may meet $X$.

## 2. Absorbing returns to the same block

Start a cluster at every remaining block. Each cluster is the
induced graph on its vertices in $B$. Original blocks have no
chords by shorter replacement. Write $W$ for the current union
of cluster vertices. Clusters will be vertex-disjoint and
2-connected. Those starting short will avoid $X$ and have at
most $T$ vertices. Those starting long stay unchanged.

A path of length in $1,2,4,\ldots,P$ joining distinct clusters
and avoiding $X$ throughout and $W$ internally is impossible.
Indeed at each end on a cluster that started short, choose a
cycle in the cluster through that end. Such a cycle exists by
2-connectivity. No cluster has two disjoint cycles, since they
would replace one original block by two below the cutoff, avoiding
all other original blocks. In particular the chosen cycle meets
the original block. These two end choices and the path give a
move missing all previous reservations. This is the reason we
allow changes of packing.

Perform $h$ stages, using the **pre-stage** clusters for all
endpoints in a stage. An ear is a simple path between distinct
vertices of the same cluster with nonempty interior outside $W$.
Require the entire ear to avoid $X$. Select a maximal family of
ears of lengths $2,4,\ldots,P$ with mutually disjoint interiors.
Then select a maximal vertex-disjoint family of ears of lengths
$3,5,6,7$ avoiding the selected interiors. Endpoints of dyadic
ears may repeat, including as endpoints in the second family.
Add the interiors to the corresponding clusters and take induced
graphs again.

Adding each ear preserves 2-connectivity, as is seen by deleting
any single vertex. A long block of length $l>2P$ cannot acquire
its first ear. Its shorter arc together with the ear would give
a cycle of length at most $l/2+P<l$ avoiding all other original
blocks. For a cluster of size $u$ the
[junction bound](../boundary013/README.md#1-a-restriction-on-every-set-of-junctions)
allows at most $2u$ ears at each dyadic length, hence fewer than
$4Pu$ added vertices from those ears. The same proof works for
every fixed power of two at least two. Two parallel paths would
make a dyadic cycle and a minimum-degree-three subgraph of the
simple graph on ends would lift a dyadic cycle from a smaller
graph by uniform subdivision. The second family adds at most
$3u$ vertices by disjointness of its ends. The factor $1+8P$
therefore suffices. This verifies the size and cutoff conditions
used above inductively, including after the final stage.

New interiors across stages are disjoint. Choose a stage adding
at most $n/h$ vertices and freeze the clusters **before** it.
Keep $W$ for this union. Put the new interiors into $X$ to
obtain $S_0$, of size at most $3n/(jb)$. Also remember as $R$
the endpoints of the second family at that stage, at most $2n/h$
vertices of $W$. Maximality gives the following facts.

1. Outside $S_0$ no two distinct vertices of $W$ can be joined
   by a path of length $2,4,\ldots,P$ internally avoiding $W$.
   No edge there joins different clusters.
2. For ends in the same cluster outside $S_0\cup R$, there is
   also no such path of length $3,5,6,7$ outside $S_0$. Sharing
   an endpoint with the second family is precisely what $R$
   accounts for.

The graph induced by $\Omega\setminus(W\cup S_0)$ has girth
at least $M$ by the original maximum packing. It is a forest
in the uncapped case.

## 3. Reducing the exterior to a forest

We may assume $n\to\infty$. Otherwise on a bounded subsequence
the boundary, reservations, chosen batch and $R$ are all empty
eventually, and $M>n$. The exterior forest has at most one
neighbor in $W$ per vertex by fact 1. An isolate or two leaves
would violate the total degree deficit, so the forest is empty.
Then every component is one cluster. It must have two disjoint
cycles. Indeed remove a shortest cycle of length $g$. It is
chordless and cannot be the whole component by degrees. If
the remainder were a forest, some vertex would have at least
two neighbors on the cycle, using an isolate or a leaf other
than the possible degree-two vertex. The shorter arc implies
$g\le4$. A square is forbidden, and on a triangle the longer
arc gives a square. This proves the contradiction.

We next enlarge $S_0$ to $S$ of size $o(n)$ so that
$U=B[\Omega\setminus(W\cup S)]$ is a forest. No vertex of $W$
is added in this step. In the uncapped case simply use $S_0$.
In the general case we give the details of the reduction to the
[stationary walk proof](../boundary016/stationary/README.md),
since its original lower bound on branches need not hold here.

Starting with $S_0$, use the $j$ enlargements of
[section 1](../boundary016/stationary/README.md#1-sparse-exceptions)
inside $\Omega$, always keeping the external boundary in the set.
At step $i$ take $Z_i$ in the remaining exterior containing
the vertices with multiple neighbors in $S_i$ and, for each
$L=4,8,\ldots,P$, all vertices of a maximal disjoint family of
paths of length $L-2$ between neighbors of $S_i$ in that exterior.
Set $S_{i+1}=S_i\cup Z_i$. Extending to the boundary and using
the junction bound gives $|Z_i|\le4P|S_i|$, so $|S_j|\le3n/j$.
Here and below returning to the same boundary vertex at length
at least four gives a forbidden simple dyadic cycle.

The degree sum **inside** $B[\Omega]$ is at most $4n$. For
proper regions this follows by 2-degeneracy from minimality.
For the whole minimum first delete a vertex of degree at most
three (otherwise any deletion works against minimality), then
peel the rest. Choose a step where the internal degree sum
on $Z_i$ is at most $4n/j$ by disjointness. Write $Q=S_i$
and $Z=Z_i$, putting the possible degree-two vertex in $Z$ too
if still in the exterior. In
$V=B[\Omega\setminus(W\cup Q\cup Z)]$, give the two marks
M and Y for adjacency to $W\setminus Q$ and $Q$ respectively.
Each mark represents a unique neighbor, by fact 1 and the
multiple-neighbor test. Two vertices with a common mark have
no simple path of length $2^a-2$ in $V$ for $2\le a\le j$,
by fact 1 or the definition of $Z$. Every vertex not touching
$Z$ has degree in $V$ plus its marks at least three.

Let $K$ be the 2-core of $V$ and $D$ the vertices of degree at
least three in $K$. Then $|D|=o(n)$. Indeed otherwise pass to
a subsequence with $|D|\ge\epsilon n$. This supplies directly
the lower bound used in [section 2](../boundary016/stationary/README.md#2-branches-of-the-2-core).
All remaining hypotheses of sections 2–6 there hold.

* Girth tends to infinity. The number of vertices of $K$ touching
  $Z$ or having a hanging tree touching $Z$ is $o(n)$ by the
  **internal** degree sum, since $Z$ and all such trees are in
  $\Omega$. Contacts outside $\Omega$ are already counted by Y.
* The two marks, degree condition and excluded distances give
  exactly the hanging-tree and branch-direction tests of section
  2. The stationary directed-edge denominator lies between
  $3\epsilon n$ and $4n$. Sections 3–5 therefore imply that in
  the limit a trajectory visiting a branch has only branches
  and no arms.
* Section 6 now gives only $o(n)$ edges leaving $D$, including
  external neighbors represented by Y. But $B[D]$ has girth
  at least $M$, so the [local bound](../boundary015/LOCAL.md)
  yields $|D|\le9000|\partial D|$ for large $j$, impossible.

Take $S=Q\cup Z\cup D$ and include one vertex from each
component of $K$ that is a cycle, at most $n/M$ more. The
remaining graph $U$ is a forest, as every cycle lies in the
2-core and one avoiding all branches must occupy a whole cycle
component. This proves the reduction.

## 4. Getting independent arms in one cluster

Write $s=|S|=o(n)$. In the forest $U$ mark by M the neighbors
of $W\setminus S$ and by Y the neighbors of $S$. As in fact 1
every M has a unique contact in $W\setminus S$ and no two M's
have forest distance 2 or 6. Every vertex in $U$ has its full
degree within $U\cup W\cup S$. The
[forest calculation](../boundary014/forest/README.md#the-checked-tree-calculation)
through the end of its accounting section therefore partitions
all but $O(s+1)$ vertices of $U$ into disjoint units E, T and P.
Here only that part of the forest proof is used. It needs no
cycle structure on $W$. In detail, the exceptional set there
has size at most $1+22s$ by the junction tests on $S$. The
tree recursion, chain masks and hanging-tree count bound the
number left out by $2326(1+22s)+48s$, including when $s=0$.
The M restrictions hold even through the exceptional set, as
required in that count.

Consider a degree-two vertex of a cluster outside $S\cup R$.
Except possibly at the one ambient degree-two vertex it needs
an additional edge. By inducedness, this cannot be a further
edge in its own cluster. By fact 1 it goes to $S$ or into $U$.
If it goes to $S$ take this edge as a direct arm of type D.
Otherwise use one edge to an M in a unit, if possible. Failure
to find such an M costs $O(s+1)$ vertices altogether by the
discard count and uniqueness of each M contact. Choose just
one contact per successful vertex.

An arm goes from its cluster vertex to the chosen M, follows
the unit tree to a Y and uses its edge into $S$. The following
lists of lengths are available, using the numbering of the
[unit trees](../boundary014/forest/check.py).

| Contact | Letter | Required lengths |
|---|---|---|
| Direct extra edge into $S$ | D | 1 |
| Either M of E, or M at 5 or 9 of T | E | 2, 3 |
| Either M of P, or M at 2 or 6 of T | P | 3, 4 |
| M at 3 or 7 of T | T | 2, 5, 6, 7 |

The [cluster checker](cores/check.py) traces these paths and
checks that any two M positions of one unit have distance at
most five. Different chosen vertices in the **same** cluster
cannot use one unit. The M positions would be distinct by
uniqueness and their route would give an ear of length at most
seven, excluded by facts 1 and 2. Hence arms of two such
vertices are internally disjoint and avoid all clusters and $S$
internally. Ends in $S$ may coincide. Each unit can be chosen by
at most six vertices across **all** clusters, by its M count.

## 5. Blocking paths through high vertices

For a set $A$ and a fixed dyadic $L\ge2$, take a maximal
family of length-$L$ paths between distinct members of $A$
with mutually disjoint interiors outside $A$. The union of
their interiors meets every such path, and has size at most
$2(L-1)|A|$ by the junction bound. This also works for an empty
set. Perform two rounds, always in the ambient graph.

1. For $A=S$ let $I$ be the combined interior sets for lengths
   4, 8 and 16. Block $H=W\cap(S\cup I)$.
2. For $A=S\cup H$ let $J$ be the combined interior sets for
   lengths 2, 4 and 8.

Declare as additional exceptions $H'$ in $W\setminus H$ all
vertices of $R$, vertices of $J$, degree-two positions without
a chosen arm, and positions whose chosen unit meets $I\cup J$,
restricting each category to $W\setminus H$. Since a unit
accounts for at most six positions and the units are disjoint,
$$
                   |H|+|H'|=O(s+1+|R|)=o(n).
$$
There is no degree multiplier here. Regular vertices are now
the degree-two positions outside both exception sets.

On any simple cluster path avoiding $H$ between distinct
regular vertices add one arm at each end. This is a simple
path between distinct members of $S$ or, for equal ends, a
simple cycle. Indeed its cluster portion avoids $S$, both arms
are internally outside $W\cup S$, and they are internally
disjoint. Its total cannot be 4, 8 or 16, since a path would
miss $I$ in its interior. This remains valid **through** $H'$.

From a vertex of $H$ take a simple cluster path of positive
length ending at a regular vertex, avoiding $H\cup H'$ after
the start. Append one arm. The resulting path joins members
of $S\cup H$ with interior outside that set and avoiding $J$.
Lengths 2, 4 and 8 are therefore impossible. If it returns to
its start, lengths 4 and 8 are forbidden cycles, and length
two would use the same edge twice. The latter cannot occur
since a direct arm uses an edge outside its cluster.

These are exactly the restrictions required in the
[size lemma](size/README.md). The second round prevents a
blocked vertex of unbounded degree from supporting arbitrarily
many regular neighbors or an arbitrarily long sequence of spokes.
Applying that lemma with the [zero-exception exclusion](cores/README.md)
to each cluster gives
$$
                   |W|\le3385(|H|+|H'|)=o(n).
$$
But $U$ is a forest and $\partial V(U)\subseteq W\cup S$.
The [local bound](../boundary015/LOCAL.md) gives
$|V(U)|\le9000(|W|+s)=o(n)$, a contradiction to
$n\le |V(U)|+|W|+s$. This proves the theorem.

## 6. What is still needed

The disjoint paths are simultaneous even after changes of
blocks. They need not contain a ring in the graph on blocks.
Even a perfect matching on blocks has no such ring. Also the
longer arcs on small cycles need not fill the missing lengths.
A proof for the original packing with **no change at all** would
be stronger in a different direction. Neither the existence of
that stronger packing theorem nor a contradiction for every
one-deficit minimum is asserted here.
