# Two closely spaced lengths even with one spare vertex of degree two

Let $x,y$ be distinct vertices of a finite simple graph $G$
with at least four vertices. Suppose

* $G+xy$ is 2-connected, adding the edge only if absent,
* every vertex other than $x,y$ has degree at least three in
  $G$, with at most one exception of degree two.

**Theorem.** There are two simple $x$–$y$ paths in $G$ whose
lengths differ by one or two. There is no girth assumption.

This is a **known result**. With $k=2$, Theorem 3 of
[Chiba, Ota and Yamashita](https://arxiv.org/abs/2008.09783)
([J. Graph Theory 103 (2023), 340–358](https://doi.org/10.1002/jgt.22921))
gives this conclusion and requires the shorter length to be
at least two. Their rooted 2-connectivity is exactly
2-connectivity after adding $xy$. Choose the spare vertex as
their $z$, or take $z=x$ if there is none. The order restriction
ensures a nonempty set of vertices on which to impose degree
three. See also [Gao, Huo, Liu and Ma](https://arxiv.org/abs/1904.08126)
for the version without the spare vertex.

We include a direct proof for the numerical conclusion used
here. It goes beyond just controlling the gcd of differences
in the [individual spectrum argument](SPECTRA.md).

## Splitting the graph

Choose a counterexample with the least number of vertices,
breaking ties by the least number of edges. We may delete
$xy$ if present, since this preserves the hypotheses and all
paths in the smaller graph work in the larger. Thus $xy$ is
absent. The graph $G$ is connected since the edge $xy$ in
$G+xy$ is not a bridge.

We use the following elementary inheritance rule. Suppose
$D$ is a nonempty vertex set avoiding $x,y$ with no neighbors
outside $D$ other than possibly two distinct vertices $p,q$
outside $D$. Take $G[D\cup\{p,q\}]$ as a graph with poles
$p,q$. Adding the pole edge makes it 2-connected. Indeed after
deleting any one vertex, paths in $G+xy$ between surviving
vertices of this piece can be shortened through the pole edge
whenever they leave the piece and return. If one pole was
deleted no simple path can leave and return. All vertices
of $D$ keep their degrees.

First, $G$ has no cut vertex. A cut vertex $s$ is neither
$x$ nor $y$, and $G-s$ must have exactly two components,
one containing each pole, because adding $xy$ repairs the
cut. Take either side with $s$ adjoined and poles $s$ and
the original pole on that side. If there are at least two
internal vertices on that side, apply inheritance and
minimality there and extend by a fixed path through the
other side. So each side has at most one internal vertex.
Any such vertex has degree two and is joined to the two
poles of its side. If its side also contains the edge
between those poles, that side offers lengths one and two,
which again extend. Otherwise the entire graph is a path
with at least two internal vertices of degree two, impossible.

Next, $G-\{x,y\}$ is connected. Otherwise some component has
at least two vertices, since distinct singleton components
would both have degree at most two. Take that component with
$x,y$ and apply inheritance and minimality directly.

## A cycle with exits toward the other pole

There is a simple cycle $C$ through $x$ avoiding $y$. Join
two neighbors of $x$ by a simple path in $G-\{x,y\}$.
Choose such a cycle maximizing the order of the component
$A$ of $G-V(C)$ containing $y$, and then minimizing the
length of $C$. This cycle is chordless. A chord could replace
the arc not containing $x$ internally, retaining every vertex
of $A$ in the component of $y$ and shortening the cycle.

Mark $x$ and every vertex of $C$ having a neighbor in $A$.
At least two vertices are marked, since $G$ is 2-connected.
Call each arc between consecutive marks a gap, allowing the
two complementary gaps when there are just two marks.

Every component $B\ne A$ of $G-V(C)$ has all its contacts
in a single closed gap. To see this, list the cycle vertices
other than $x$ in order. If $B$ has no contact at $x$, take
its first and last contacts in this list. The intervening
arc has no mark in its interior. Otherwise replace the arc
by a simple path through $B$ between those contacts. The
new cycle still contains $x$ and avoids $y$, while the
component of $y$ includes $A$ and the omitted interior mark
adjacent to it. If $B$ touches $x$, use any other contact
and either arc to $x$ in the same argument. Thus there is
no mark other than these two vertices, which are the only
possible contacts of $B$ by the same argument and the
existence of a marked vertex other than $x$. Both closed
gaps contain those contacts. Each $B$ has at least two
contacts by 2-connectivity. Assign it to one closed gap
containing them.

Consider a gap with ends $p,q$. Take as $D$ its internal
vertices together with all vertices of its assigned
components. Their only possible outside neighbors are
$p,q$. Indeed there are no chords, no internal contacts
with $A$, and any component touching an internal vertex
can only be assigned to this gap. Also $D$ avoids $x,y$.
If $|D|\ge2$, inheritance and minimality give two
$p$–$q$ paths of the required spacing in this piece, which
omits $y$. To extend them, orient the gap so that $q\ne x$.
Follow the complementary arc from $x$ to $p$ away from $q$,
using the empty path if $x=p$. Then use the chosen path
and finish from $q$ to $y$ with all further vertices in
$A$, possible since $q$ is marked. The three parts are
disjoint except at the joining ends.

Consequently every such $D$ has at most one vertex. A
singleton has degree two, since all its neighbors belong to
$\{p,q\}$. There is at most one degree-two vertex other
than $x,y$. Hence every vertex of $C$ other than $x$ and
at most one exception has a neighbor in $A$.

If $C$ has odd length, there are two distinct vertices at
distance $(|C|-1)/2$ from $x$ on the cycle. If its length
is even take instead the two at distance $|C|/2-1$.
At least one of the two has a neighbor in $A$. Use the
two arcs from $x$ to this vertex, followed by the same
path from it to $y$ through $A$. The lengths differ by
one in the odd case and two in the even case. This is the
final contradiction.

## The narrow three-port case

For the [three-port component](README.md#reducing-to-three-ports)
any two of $a,b,w$ may be the poles. The third is the one
permitted spare vertex. The order is at least four since
a simple 2-connected graph of order three is a triangle,
whose path of length two between $a,b$ would open to a
path of length four in alternative 1. Thus **each** of the three pairs separately
has simple paths differing by one or two, and the same holds
after appending the prescribed attachment edges. These
are alternatives between fixed ends, without a simultaneous
disjointness assertion for different pairs in the same piece.

## Any three contacts, including high incidence

Let $G$ be a 3-connected graph or one with one edge deleted.
Fix any simple path or cycle $P$ on at least four vertices.
Let $C$ be a component of $G-V(P)$ of order at least two,
containing neither end of the possibly deleted edge. Suppose
it has exactly three distinct contacts $u,v,w$ on $P$.

For **any** chosen pair $u,v$ there are two simple $u$–$v$
paths differing in length by one or two whose interior lies
in $C\cup\{w\}$. If only one edge joins $C$ to $w$, both
paths may be taken with interior in $C$ alone.

Take the graph on $C,u,v$ retaining edges inside $C$ and
edges from $C$ to $u,v$. Include $w$ and all its edges
to $C$ just when it has at least two such edges. If $w$
is omitted, only its single neighbor can lose one unit of
degree inside $C$. Otherwise all degrees in $C$ are preserved
and only $w$ can be of degree two away from the poles.
The graph becomes 2-connected on adding $uv$. Indeed
deleting either pole leaves it connected. After deleting
any vertex of $C$, each remaining component of $C$ still
touches $u$ or $v$ since otherwise deleting that vertex
and $w$ would disconnect the original 3-connected graph.
An included $w$ retains a neighbor on that deletion, and
deleting $w$ itself poses no problem. This proves the
hypotheses for the spacing theorem.

In particular, in the [simultaneous choice](../pairs/PACKING.md)
one may replace **each** selected path through a component
with exactly three single attachment edges and at least two
vertices by these close alternatives. The new paths still
meet the host only at the chosen ends. On a subfamily of
vertex-disjoint selected paths all these choices can be
made independently. For arbitrary incidence at the third
contact, using it internally needs a separate check that
no other part of the constructed path or cycle uses it.
