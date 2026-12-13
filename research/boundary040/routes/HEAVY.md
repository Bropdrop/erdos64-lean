# A cycle through many specified edges of an expander

Use vertex expansion, the minimum of $|N(S)|/|S|$ over
nonempty sets of size at most half the order, where $N(S)$
counts neighbors **outside** $S$.

**Lemma.** Let $F$ be a simple graph on $n$ vertices,
either 2-connected or containing a spanning path. Let $R$
be a sufficiently large real number and put $\ell=1+\log n$.
Suppose
$$
 \Delta(F)\le R,\qquad
 \text{vertex expansion of }F\ge1/R,\qquad n\ge R^{60}\ell^8.
$$
If at least $n/R$ edges are marked, some simple cycle contains
at least $n/(R^{36}\ell^2)$ marked edges. The lower threshold
on $R$ is absolute. No distribution of the marked edges is
assumed.

In particular at fixed positive expansion, bounded maximum
degree and fixed positive fraction of marked edges we get
$\Omega(n/\log^2 n)$. For fixed $a>0$, setting
$R=\exp(a\sqrt{\log n})$ gives at least
$n\exp(-37a\sqrt{\log n})$ marked edges for sufficiently
large $n$ under the indicated bounds.

We give a proof to track compatibility with the arbitrary
edge lengths in the [application](README.md). All implicit
constants below are absolute. We first give the needed
elementary tools.

## Pruning and where it takes place

Suppose $H$ has order $N$ and vertex expansion $\lambda$,
where $0<\lambda\le1$. Delete $T$ with
$|T|\le\lambda^2 N/100$. There is an induced subgraph of
expansion at least $\lambda/2$ obtained by deleting at most
$2|T|/\lambda$ further vertices.

Indeed, in $F'=H-T$ choose $U$ with $|U|\le N/2$ maximizing
$$
                   (\lambda/2)|U|-|N_{F'}(U)|.
$$
Comparison with the empty set gives $|U|\le2|T|/\lambda$.
If $S$ is in $F'-U$ and $|S|\le |F'-U|/2$, compare $U$
with $U\cup S$ to get $|N_{F'-U}(S)|\ge(\lambda/2)|S|$
when $|U|+|S|\le N/2$. Otherwise use expansion in $H$
and subtract $|U|+|T|$, which is at most $\lambda |S|/2$
by the smallness assumption.

For applications below suppose $9n/10\le N\le n$ and
$\lambda\ge1/(4R)$, and let $d\le n/R^6$ vertices be
deleted. We will use the following consequences.

* The original diameter is $O(R\ell)$ by growing balls
  until larger than half the order.
* The unique component of size greater than $N/2$ after
  deletion misses at most $9Rd$ vertices, counting the
  deletions. Indeed it contains the connected pruned graph.
  Its diameter is $O(R(d+\ell))$. A ball in it first
  reaches $\lceil2d/\lambda\rceil+1$ vertices in at most
  that many steps by connectivity, then grows at rate at
  least $1+\lambda/2$ until passing $N/2$.
* For a ball grown simultaneously from a set of size
  greater than $2d/\lambda$ disjoint from the deletions,
  exponential growth starts immediately. It passes $N/2$
  in $O(R\ell)$ steps.

## A short path through a marked edge

Suppose $J$ is an induced subgraph of $F$ with expansion
at least $\mu=1/(4R)$ and $|V(F)\setminus V(J)|\le n/R^7$.
For $z\in J$ let $L_z$ consist of $z$ and all the components
of $J-z$ other than its unique large component. Each small
component has at most $1/\mu$ vertices by expansion.
The inclusion-maximal such small components across all
$z$ are disjoint. Indeed if two overlap and neither contains
the other, they come from different cut vertices and each
contains the cut vertex of the other, by connectivity.
Then neither component has an edge to the outside of their
union, impossible since $J$ is connected and large.

For a specified $c\in J$, all the sets $L_z$ containing $c$
together have size at most $1+R/\mu$. Indeed if $c$ lies
in no small component the only such set is $L_c$.
Otherwise choose a maximal small component $U$ containing
$c$, attached at $z_0$. Any $z$ outside $U\cup\{z_0\}$
leaves $c$ connected to $z_0$ via $U$, so a small component
containing $c$ would contradict maximality of $U$. For
$z\in U$ the complement of $U$ remains connected through
$z_0$, so $L_z\subseteq U$. Hence $L_{z_0}$ covers every
case and has size at most $1+R/\mu$.

**Claim.** Given $c$ and any $d$ outside this forbidden
set in $J$, there is a simple $c$–$d$ path in $J$ using a
marked edge and having length at most $R^6\ell$.

First, every maximal small component touches $V(F)\setminus
V(J)$ if $F$ is 2-connected. If $F$ has a spanning path
instead, at most two maximal small components may fail to
do so. Each failure has a single possible neighbor outside
it in $F$, so must contain a terminal of the spanning path.
Therefore the union of all small components has size at most
$(Rn/R^7+2)/\mu$. There is a marked edge $uv$ avoiding this
union, $V(F)\setminus V(J)$ and $c,d$, since these sets
together meet fewer than $n/R$ edges for large $R$.

There are disjoint paths linking $\{u,v\}$ to $\{c,d\}$
in some pairing. Indeed no single vertex $z$ separates the
sets, even allowing deletion from either set. At least one
of $u,v$ remains in the large component of $J-z$, and at
least one of $c,d$ does too since they are never both in
$L_z$. Apply Menger's theorem.

We recall why these paths can be made short simultaneously.
Use unit vertex capacities by splitting each vertex into
an input and output with an arc from input to output.
Represent each edge by both directions from output to
input, and use a source with arcs to the two first inputs
and a sink with arcs from the two final outputs. Use unit
arc capacities everywhere. Two disjoint paths exist, hence
the maximum flow is two. First send one unit along a
shortest route between the sets, using $O(R\ell)$ vertices.
An augmenting path exists. Off the vertices used by the
first route the residual network still has all original arcs.
On deleting these vertices from $J$ the large component has
diameter $O(R^2\ell)$ and leaves only $O(R^2\ell)$ vertices
outside. A simple augmenting path can be shortened between
its first and last visits to that component by following the
directed version of a shortest undirected route there. The
first entry is at an input and the last exit at an output
since vertices of that component are unused. The remaining
arcs of the augmenting path number $O(R^2\ell)$ as well.
Augmenting and removing any flow cycles gives disjoint paths
of total length $O(R^2\ell)$. Join these by $uv$ to prove
the claim.

## Extending one simple path

Put $s=\lceil R^{10}\ell\rceil$. Keep a forbidden set $D$
of spent vertices and an active connected set $A$ of size $s$
disjoint from $D$, of intrinsic diameter $O(R\ell)$. At each
step our simple path has all its vertices in $D$ except its
current end in $A$. We maintain this additional condition.

* There is an induced subgraph $H_0$ of order at least
  $9n/10$ and expansion at least $1/(2R)$ containing $A$,
  with at most $2R^6\ell$ vertices of $D$ in it.

Initially take $D$ empty and $H_0=F$. Choose $A$ by growing
a breadth-first tree to $s$ vertices and start at one vertex
of $A$.

Suppose $|D|\le n/R^{11}$. Prune $F$ after deleting
$D\cup A$, obtaining $H$ of expansion at least $1/(2R)$
missing at most $n/R^9$ vertices of $F$. Take a path from
$A$ to $H$ avoiding $D$ of length $O(R\ell)$, trimmed so
only its first vertex belongs to $A$ and only its last
belongs to $H$. Indeed in $H_0$ after deletion of
$H_0\cap D$, the ball from $A$ grows past half the order
of $H_0$ in $O(R\ell)$ steps by the third growth estimate.
It then meets $H$.

In $H$ grow a connected set $C$ of $\lceil R^{13}\ell\rceil$
vertices from the endpoint of that path, in a breadth-first
tree of depth $O(R\ell)$. Temporarily prune $H$ after deleting
$C$ and in the resulting large expander choose a connected
set $B$ of $s$ vertices with intrinsic diameter $O(R\ell)$,
again by breadth-first search. Thus $B$ avoids $C$. This
temporary pruning is only to find $B$.

Now prune $H$ after deleting just $B$, obtaining $J$ of
expansion at least $\mu=1/(4R)$. It omits at most $9Rs$
vertices of $H$, so $C$ meets $J$ and $|V(F)\setminus
V(J)|\le n/R^7$. Continue our path in $C$ up to the first
vertex $c$ of $J$ along a tree path to $C\cap J$. Call
the part within $C$ the access path.

In $H$ forbid the vertices of that access path and the at
most $1+R/\mu$ forbidden vertices in $J$ for $c$ from the
claim. This forbids $O(R\ell+R^2)$ vertices, none in $B$.
The ball grown from $B$ in the remaining graph passes half
the order of $H$ in $O(R\ell)$ steps by the third growth
estimate, so it meets $J$. Trim the resulting path from
$B$ to $J$ so it meets both only at its ends. Its end $d$
in $J$ is eligible for the short marked $c$–$d$ path.

Extend the old path inside $A$ to the start of the path to
$H$, follow it and the access path to $c$, follow the marked
path to $d$, then go to $B$ along the final path in reverse.
This is simple. The initial part up to $H$ has no other
vertex in $H$. The access path and final path are disjoint
and meet $J$ only at their indicated ends. The extension
ends on its first visit to $B$ and gains at least one new
marked edge.

Add all of $A$ and the new vertices outside $B$ to $D$.
For the next step take $A=B$ and $H_0=H$. The only vertices
of the enlarged forbidden set in $H$ are on the access path
and the connection from $c$ via $d$ to $B$. Their number is
at most $R^6\ell+O(R\ell)\le2R^6\ell$. Thus all conditions
are restored.

Each step spends at most $2s$ vertices and adds at most
$R^7\ell$ edges. We may perform $k=\lfloor n/(R^{24}\ell)\rfloor$
steps, since $2sk\le n/R^{11}$. All uses of pruning or growth
above delete at most $n/R^6$ vertices of a graph of order at
least $9n/10$, by $n\ge R^{60}\ell^8$.

## Closing around the middle

Take $r=\lfloor k/(R^{11}\ell)\rfloor$ consecutive steps
centered in this path in the order of construction.
They form a segment with at least $r$ marked edges and
at most $1+rR^7\ell\le 2k/R^4$ vertices. Delete all vertices
of this segment, including both ends. The large-component
bound in $F$ shows that at most $18k/R^3<k/4$ vertices are
missed by the resulting large component. Both the prefix
and suffix of the constructed path outside the segment
have at least $k/4$ vertices, so both meet that component.
Join them within the component, trimming to a path from
the prefix to the suffix with no internal vertex of either.
Together with the original portion between those two ends
this gives a simple cycle through the entire segment.
Finally $r\ge n/(R^{36}\ell^2)$ since $n\ge R^{60}\ell^8$
absorbs the rounding losses.
