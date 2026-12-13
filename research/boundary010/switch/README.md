# Edge coverage in the bipartite graph after deleting one edge

This is a written necessary condition, using order minimality for the
full problem with one allowed exception. No Lean or computer-assisted
result is claimed here. There is no upper degree bound.

Use the [minimum and the one-edge theorem of packet 006](../../boundary006/rooted/README.md).
A dyadic length $P$ means $2^k$ with $k\ge2$, with the power allowed
to vary. Choose a finite simple graph $B$ with no dyadic simple cycle,
at least one vertex of degree at least three and at most one vertex
of degree below three, of least order and then least size among such
graphs. Assume $H=B-e$ is bipartite. The previous theorem proves
that $H$ is connected, has exactly three degree-two vertices $x,y,z$
in the same part $A$, and all remaining degrees are at least three.
Every neighbor of a terminal has degree three. The minimum is taken
over graphs without any bipartiteness restriction. In particular every
smaller nonempty simple graph with
$D=\sum_v\max(0,3-\deg v)\le1$ has a dyadic simple cycle.

**Result.** Any two terminals have distance at least four. For each pair
$y,z$ the simple dyadic $y,z$ paths cover **every edge** of $H$. There is
one such path through the third terminal and one avoiding it. Each pair
also lies on a simple cycle of length $P+2$. If $g$ is the girth of
$H$, at least two distinct dyadic $y,z$ paths have length greater than
$g$. Their lengths may coincide.

The [separator and core analysis](CORE.md) bounds the number of
components after a two-vertex cut in a general minimum $B$ by three,
without any bipartiteness assumption. In $H$ it rules out every
two-vertex cut except pairs isolating a terminal, even at unbounded
degree. After removing the three terminals, the remaining core is
2-connected or consists of two 2-connected blocks joined by a bridge
or sharing one vertex. Either split requires high degrees in both
blocks and imposes simultaneous path-length conditions.

## Contract one edge and add one link

Fix a terminal pair $y,z$. Suppose an edge $f$ of $H$ can be contracted
without making $y,z$ adjacent. They cannot merge since both are in $A$.
After contracting $f$ add an edge between their images, marked as
representing the link $yz$. There is no parallel edge from contraction
since adjacent vertices in a bipartite graph have no common neighbor.
The vertex formed by contraction has degree at least $2+3-2=3$, since
at most one endpoint of $f$ is a terminal. The link repairs the degree
of each of $y,z$ that has not already merged. Only $x$ can remain
exceptional, so a dyadic simple cycle exists by minimum order.

Represent each traversed edge by its original endpoints, taking the
marked link at $y,z$ themselves. At the contracted vertex insert $f$
exactly if two different original endpoints are used. This lifts the
cycle to a simple cycle in $H+yz$, since no other visited vertex has a
preimage at either endpoint of $f$, and each cycle vertex occurs only
once before return. If the cycle avoids the link, lifting with an
insertion gives an odd cycle in $H$ and lifting without one gives a
dyadic cycle in $H$. Both are impossible. If it uses the link but
requires no insertion, removing the link gives an odd $y,z$ path in
$H$, also impossible. Thus it uses both changes. Removing the link
after lifting gives a **simple $y,z$ path of length $P$ containing
$f$**, including when $f$ itself is incident with a terminal.

If $y,z$ have a common neighbor $u$, take $f$ to be the third edge at
$u$. It is disjoint from $y,z$, so the argument applies. But a simple
$y,z$ path through $f$ must use exactly one of $yu,zu$ since $u$ is
cubic. Removing this end edge and closing with the other gives a
dyadic simple cycle in $H$, a contradiction. Hence the distance bound
holds. Now **any** $f$ works, since making $y,z$ adjacent by contraction
would require a common neighbor. In particular, taking an edge at $x$
forces a path through $x$.

For an avoiding path, delete $x$. Its two neighbors become degree two.
Identify $y,z$ and join the two neighbors of $x$ by a new edge. The
identification has no common neighbor to simplify and the new edge is
within one part, so the resulting simple graph has minimum degree three.
A forced dyadic cycle avoids the added edge by parity. It must use both
original terminals at the identification, since otherwise it was already
in $H$. Opening there gives the claimed avoiding path. This is also
test 3 at equality in packet 006.

## Prescribing two sites or excluding edges

Let $A'$ be the other part. Two further joint conditions are forced.

* For **each** $a\in A\setminus\{y,z\}$ and $b\in A'$, there are
  two vertex-disjoint paths of total length $P-1$, each joining
  $\{y,z\}$ to $\{a,b\}$. Identify $a,b$, discard a possible loop,
  and add the link $yz$. The merged degree is at least three, and
  only $x$ could be exceptional. A forced dyadic cycle must use the
  link and switch at the identification. Neither change alone is
  compatible with parity. Removing the link and opening at the switch
  proves the claim. Taking $ab$ an edge recovers edge coverage away
  from $y,z$ by joining the two paths with that edge.
* For **each** distinct $v,w\in A'$, there are two vertex-disjoint
  paths of total length $P$, each joining $\{y,v\}$ to $\{z,w\}$.
  Identify $y,v$ and $z,w$ respectively. Outside degrees are unchanged.
  Duplicate edges between merged pairs require both $yw$ and $zv$,
  in which case neither $yv$ nor $zw$ exists by the distance bound.
  Hence each merged degree is at least three even after simplification.
  Pick an original representative for each cycle edge. A forced
  dyadic cycle switches at both identifications since zero switches
  give a dyadic cycle in $H$ and one gives an even path across parts.
  Opening at both switches gives the paths, even if one is a single
  edge. The prescribed pairs specify the two sides of the pairing,
  without specifying which of the two possible pairings occurs.

One can also require paths avoiding prescribed edges. Identify
$y,z$ into $h$ with no added link. This smaller bipartite graph $J$
has $D=1$ and $\deg(h)=4$. Every bipartite simple graph of order
between two and $|B|-1$ with $D\le3$ contains a dyadic cycle by the
[peeling and parity proof in packet 006](../../boundary006/rooted/README.md).
That proof applies here because after peeling the only comparison
uses minimum order among general graphs. Thus deleting vertices and
edges in $J$ while leaving at least two vertices and $D\le3$ still
forces a cycle. It must open to a dyadic $y,z$ path respecting the
deletions. This gives three consequences.

* Any one prescribed edge of $H$ can be avoided, since the deficit
  increases by at most two.
* Any prescribed first **or** last edge can be required while also
  avoiding $x$. Delete $x$ at cost one and delete the alternative
  edge at $h$ at cost at most one. The terminal distance bound
  ensures $h$ still has degree four just before the edge deletion.
* Every internal vertex common to all dyadic $y,z$ paths must have at least three
  neighbors of degree at most three in $J$. Otherwise deleting that
  vertex raises the deficit by at most two. In particular no cubic
  vertex adjacent to $h$ or to a vertex of higher degree can be
  compulsory.

## Prescribing a terminal and a second endpoint

Fix distinct terminals $x,y$ and any $v\ne x,y$. There is a simple
$y,v$ path **through $x$** of length $P$ if $v\in A$ and $P+1$ if
$v\notin A$. In particular taking a neighbor $v$ of $y$ and closing
with $vy$ gives a simple cycle through $x,y$ of length $P+2$. A simple
path of length at least five between the endpoints cannot use $vy$.

To prove the claim, suppress $x$, replacing the two incident edges by
a marked edge $st$ between its neighbors. This is a new edge within
the part opposite $A$. If $v\in A$, add $yv$. Only the third terminal
can remain exceptional. A forced dyadic cycle in this smaller graph
must use both new edges. Neither alone is compatible with parity and
using neither gives a dyadic cycle in $H$. Expand $st$ to $sxt$ and
remove $yv$ to get the desired path of unchanged length.

If $v\notin A$, instead identify $y,v$ after suppression and discard
a loop if they were adjacent. These opposite-part vertices had no
common neighbor in $H$. Suppression creates none, even for $v=s$ or
$t$, because $y$ sees neither $s$ nor $t$ by the distance bound.
The merged vertex has degree at least $2+3-2=3$. Again at most one
exception remains. A dyadic simple cycle is forced. If it does not
switch attachments between $y,v$ at the identification, it either
already existed or expands at $st$ to an odd cycle in $H$. Switching
without using $st$ gives an even path between opposite parts. Thus it
switches and uses $st$. Opening at the switch and expanding the marked
edge gives the required simple path, since $x$ is new to the path.

## Prescribing both end edges with a shift of two

For **every** $a\in N_H(y)$ and $b\in N_H(z)$ there is a simple
$y,z$ path starting with $ya$ and ending with $bz$ of length $P+2$,
allowing $P=2$ in this assertion only. At least two of the four
turn pairs require $P\ge4$. Indeed the distance bound gives four
distinct neighbors in all. If $a,b$ have a common neighbor, take
the four-edge path via it. Otherwise delete $y,z$ and identify $a,b$.
Deletion leaves five degree-two vertices, since all four neighbors
were cubic and the third terminal is in $A$. Identification saves two
deficits without duplicate edges. A dyadic cycle in this smaller
bipartite graph opens to an $a,b$ path, and prepending and appending
the specified edges gives the claim. If at least three pairs had common
neighbors, two of these pairs would use all four neighbors. Distinct
middle vertices would give an 8-cycle. So the two paths have the same middle
vertex, giving a 4-cycle through $y$ and that vertex, also impossible.

Finally every pair of terminals can be **separated** by a cycle of
length $P+2$ as well as occurring together on one. Delete $x$ and
identify its neighbors $s,t$. They have no remaining common neighbor
since $H$ has no 4-cycle. This leaves deficit two, and deleting $y$
raises it by at most one. A dyadic cycle in this bipartite graph
opens to a simple $s,t$ path. Closing through $x$ gives a cycle of
length $P+2$ missing $y$.

## A lower bound on the need for long paths

Let $q$ be the largest power of two below $g$ and put $d=g-q$.
The girth exists by minimum degree two and is even and nondyadic, so
$q\ge4$ and $2\le d<g/2$ with $d$ even. For each terminal pair
$y,z$ at least
$$
 \begin{cases}
 1 & d=2,\\
 2^d-1-d-(2^{d-4}+1) & d\ge4
 \end{cases}
$$
nonterminals are missed by **all** dyadic $y,z$ paths of length at
most $g$. The second bound is at least $2^{d-1}$. By edge coverage,
through each such vertex $u$ there must be at least
$\lceil\deg_H(u)/2\rceil$ distinct dyadic $y,z$ paths longer than
$g$. Indeed each path can cover only two edges at $u$. Their lengths
are at least $2q$.

As in the [two-girth argument](../../boundary009/blocks/README.md),
any two paths of length $q$ must agree on their first or their
last edge. Otherwise, if internally disjoint they give a dyadic cycle
of length $2q$. If they have an interior vertex in common, their two
prefixes to that vertex are distinct and contain a cycle in their
union. Their two suffixes do as well. Adding the two length bounds
gives $2q\ge2g$, impossible. Consequently **all** the length-$q$
paths, if present, agree at one end. Indeed if two have different
first edges they have the same last edge, which any other path must
share with at least one of them. Interchange $y,z$ so the common
edge is first. Also there is at most one dyadic path shorter than $q$.
Two distinct paths of lengths at most $q/2$ contain a cycle in their
union of length at most $q<g$. For the same reason any such shorter
path is a geodesic.

The ball of radius $d$ about $y$ is a tree. Two shortest routes to one
vertex would give a cycle of length at most $2d<g$, and edges within
one layer are impossible by bipartiteness. Take the branch at $y$
opposite the common first edge, excluding $y$ itself. When there are
no paths of length $q$, take a branch avoiding $z$. No $q$-path can
meet the chosen branch before its endpoint. A prefix of length at most
$q-1$ and the tree route to that meeting point would start differently
and yield a cycle of length at most $q-1+d<g$. The same argument with
the whole path shows that $z$ can occur in the branch only at depth
$d$.

There would be at least $2^d-1$ vertices in this branch through depth
$d$ if every interior vertex had at least two children. The only
possible exception is $x$, at depth at least four. For $d\ge4$, losing
one child there costs at most $2^{d-4}-1$ vertices in the binary tree
lower bound. Excluding $x$ itself costs at most one more, and excluding
$z$ costs at most one. Neither terminal occurs for $d=2$. The possible
shorter geodesic costs at most $d$ vertices, one per layer. This proves
the bound.

The argument leaves open whether these many path requirements can
coexist. It applies only if some edge deletion makes $B$ bipartite.
In particular, the failure of that hypothesis leaves general
triangle-free graphs outside this argument.
