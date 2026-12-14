# What must coexist inside every large surviving region

Let $Q$ be a simple 3-connected cubic graph with only trivial
three-edge cuts. Write $b(U)$ for the number of edges leaving a
set of sites $U$ and $m=|U|$. Assign the [seven regions](../../boundary046/obstruction/README.md#seven-exact-regions)
arbitrarily to these sites, with arbitrary port assignments.
Suppose the expansion $F(U)$ using the edges of $Q[U]$ has no
simple dyadic cycle. The assignment using only singletons is
allowed throughout. The graph outside $U$ can contain any cycles.

## A uniform bound on passage coverage

For every $\epsilon>0$ there is an absolute $C_\epsilon$ such
that if $p$ disjoint simple paths of $F(U)$ together visit at
least $\epsilon m$ different sites, then
$$
                   m\le C_\epsilon(1+b(U)+p).                  \tag{1}
$$
The same holds for paths in $Q[U]$. Also, on every sequence with
$m\to\infty$ and $b(U)=o(m)$ the graphs $Q[U]$ are uniformly
hyperfinite.

Indeed, complete the assignment by singletons outside $U$.
The [full graph is 3-connected](../../boundary047/surface/SEVEN.md#the-completion-of-each-chain)
and bounded in degree. As in the [boundary completion](../../boundary047/primitive/PATCHES.md#what-a-sequence-violating-the-local-theorem-would-give)
one can add at most $2b(U)$ edges to complete $F(U)$ on its own
vertices for $m\ge4$. Use the [splitting theorem](README.md)
on any such sequence. The order is between $m$ and $15m$.
Remove every site touched by a splitting deletion. Each remaining
connected component in the carrier lifts to a connected subgraph
of at least its order, so the splitting transfers. Each path
packing in the carrier lifts using a simple path within each visited
site, with no site needed twice. A violation of (1) with the
ratio tending to infinity now contradicts (P) in the expansion.
Conversely, when applying (1) directly to paths of the expansion
one need never assume their projections simple.

## Children that almost every passage must miss

Fix $0<\epsilon<1/2$ and integers $h\ge1$, $a\ge2$ and $w\ge4$.
There are constants $\eta,\kappa>0$ and $M,N$ such that for
$m\ge N$ and $b(U)\le\eta m$ one can choose disjoint sets
$V\subset U$ covering at least $(1-\epsilon)m$ sites with the
following properties.

* Every $Q[V]$ is connected and nonplanar, $h<|V|\le M$ and
  $b(V)<|V|/h$. Every neighbor of $V$ belongs to $U$. In the
  all-singleton case each $Q[V]$ has treewidth at least six.
* For **every** collection of at most $\kappa m$ disjoint simple
  paths in $F(U)$, the sum of the orders of the children they
  meet is at most $\epsilon m$. The same holds in $Q[U]$.
  This applies in particular to any simultaneous linkage through
  the boundary, irrespective of the terminal pairing, and to
  the trace of any one ambient simple cycle.
* Each $Q[V]$ either has treewidth greater than $w$, or contains
  a connected shore $A\subseteq V$ with $4\le b(A)\le w$,
  $|A|\ge a$ and $|Q-A|\ge a$. One can require $a>w$, so both
  sides have cycles by summing degrees.

The last alternative is proved below. For the first two points,
use the [local planar and width bounds](../../boundary047/primitive/PATCHES.md).
There is an absolute $C$ such that a planar set $V$ has
$|V|\le C(1+b(V))$. This also holds at width at most five
for singletons. Choose $h'$ larger than $h,2C$ and twice the
constant in the last section below. By uniform hyperfiniteness
delete at most $\sigma m$ sites to leave components of order
at most $M$, where $(1+3h')\sigma<\epsilon/4$. The cap is
uniform for sufficiently small $\eta$ and large $N$. Otherwise
take $\eta\downarrow0$, $N\to\infty$ and violating component
caps tending to infinity. We can take $N>M$. The outgoing edge
counts sum to at most $b(U)+3\sigma m$, and each count is
positive because $Q$ is connected. Discard components with
$|V|\le h'b(V)$, then any meeting a site with a neighbor outside
$U$. The loss including the initial deletion is at most
$(1+3h')\sigma m+(h'+M)b(U)$. Decreasing $\eta$ after choosing
$M$ gives the asserted coverage. All retained components have
the desired structural properties.

Now apply (1) at $\epsilon/M$, further decreasing $\eta,\kappa$
and increasing $N$ so $C_{\epsilon/M}(1+(\eta+\kappa)m)<m$ and
$b(U)+1\le\kappa m$. A packing meeting fewer than $\epsilon m/M$
sites can touch children of total order at most $\epsilon m$.
A cycle crossing the boundary gives at most $b(U)/2$ paths.
For a cycle wholly inside, remove one edge. Even the *number*
of children met is at most an $\epsilon/(1-\epsilon)$ fraction
of all children, since there are at least $(1-\epsilon)m/M$.

This can be iterated to any prescribed finite depth, with any
prescribed minimum branching number. Choose the parameters from
the leaves up. At each higher stage choose $h$ larger than the
previous $N$ and $1/\eta$, so the conclusions apply afresh to
**each** child. Increase the new $N$ relative to the new $M$
for the desired branching. Thus the inability of a linkage to
visit most children holds inside every parent, even when the
linkage is chosen after the entire hierarchy is known.

## Local genus and disjoint obstructions

In particular there is an absolute $C'$ with
$$
                   |U|\le C'(1+b(U)+\operatorname{eg}(Q[U])) .
$$
Indeed fix the parameters above, for instance $\epsilon=1/4$,
$h=1$, $a=5$, $w=4$. The large sparse-boundary case gives
at least $3m/(4M)$ disjoint connected nonplanar subgraphs,
each of bounded order. Each contains a subdivision of $K_{3,3}$
by Kuratowski's theorem, since a subdivision of $K_5$ needs
degree four. They still occur in the expansion, by routing the
two or three required contacts within each site along a minimal
tree. A three-port tree has a median, possibly one port itself.

In any embedding in a connected closed surface take disjoint
regular neighborhoods of the connected subgraphs. Cap the
boundary circles of these neighborhoods and of the complementary
components. The incidence multigraph with one edge per boundary
circle is connected. By additivity of Euler characteristic along
circles, the original Euler genus is the sum of the capped Euler
genera plus twice the cycle rank of that multigraph. Each
nonplanar subgraph contributes at least one. This proves the
inequality in the large sparse-boundary case. Outside it, $N$
and $1/\eta$ suffice. The same argument after discarding the
children touched by any one allowed linkage still gives linear
genus in the rest.

## Bounded width forces a bounded cut with two large sides

Here are the details of the last alternative. If $Q[U]$ has
treewidth at most $w$ and contains no shore $A$ as above, then
$$
                       m\le C_{w,a}(1+b(U)).                   \tag{2}
$$
Suppose the ratio tends to infinity. Mark all sites touching
outgoing edges and another $w+a$ distinct sites, allowing
overlap with the first marks. Every component has a mark.
In a width-$w$ decomposition of each component contract adjacent
bags contained one in the other. Keep the minimal subtree spanning
one chosen bag per mark. As in the [width-five peeling proof](../../boundary047/primitive/PATCHES.md#width-five),
each connected component $D$ of the vertices occurring only
off this subtree has at most $w$ outside neighbors, all in the
intersection at one attachment edge. Its vertices have all
their neighbors in $U$.

If $|D|\ge a$, absorb each outside neighbor with at least two
edges to $D$. The resulting connected $A\subseteq U$ has at most
$w$ outgoing edges because each unabsorbed neighbor contributes
one and each absorbed one has at most one left. It still misses
at least $a$ marks. Thus $b(A)\ge4$ by primitivity, a contradiction.
So every such $D$ has order less than $a$. Group it into the
retained bag at the attachment. There are at most $3(w+1)$
such components per bag by the degree bound.

The rest of the [peeling argument](../../boundary047/primitive/PATCHES.md#peeling-paths-across-a-sequence-of-separators)
now works with a fixed enlarged bag bound $(w+1)(1+3a)$.
In detail, there are $o(m)$ leaves and branching nodes because
there are $o(m)$ marks. Assign each vertex to its highest bag.
Discard layers at those nodes and the bag intersections across
edges incident with them. The cost is $o(m)$, leaving $o(m)$
components on separate runs of layers. Each division of a run
has a separator of size bounded by the bag bound. In each
component delete a path from its first to last occupied layer.
Equation (1) makes the cost $o(m)$, and bounded degree keeps the
component count $o(m)$. Repeat as many times as the bag bound.
A component still crossing a division would require one more
separator vertex than available, since each ancestor path met
the separator. The remaining components occupy single bounded
layers and so total $o(m)$ vertices, impossible. This proves (2).

This reasoning does not bound $b(V)$ absolutely. It also gives no
way to send all the required paths through an arbitrary child.
Those are substantive restrictions on any argument using these
nested regions.
