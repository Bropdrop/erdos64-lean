# Small separators without assuming expansion

For $s>1$ put $D_s=\exp(10^{-6}\sqrt{\log s})$.
The following holds for sufficiently large $N$.
Treewidth uses the largest bag size minus one.

**Theorem.** In each of the following cases a dyadic-free
simple graph $R$ of order $N$ satisfies
$$
                   \operatorname{tw}(R)\le N/D_N^{1/20}.        \tag{1}
$$

1. $R$ is an induced subgraph of the [selected graph
   $K$](../../boundary039/pairs/REDUCTION.md) with at most
   $N/D_N^{9/10}$ outside neighbors in $K$. This includes
   $K$ itself and has **no bound on degrees**.
2. $\Delta(R)\le D_N^{1/20}$. At most $N/D_N^{9/10}$ vertices
   in total are cut vertices or have degree below three.
   This includes **all sufficiently large 2-connected cubic
   graphs** under dyadic exclusion, with no minimality assumption.
3. $R$ is of minimum order among all nonempty dyadic-free
   simple graphs of total degree deficit at most two.
   This is the stronger [two-deficit problem](../../boundary007/rooted/README.md).
   This case also has no degree ceiling.

In particular, for every fixed $\rho>0$, every sufficiently
large 2-connected graph of minimum degree at least three
and bounded maximum degree with treewidth at least $\rho N$
contains a simple cycle of power-of-two length at least four.
No lower bound on expansion, girth or circumference is
required.

## Finding a region retaining the width

Suppose (1) fails. Set $D_0=D_N$ and $\delta=D_0^{-19/20}$.
Starting with $R$, if the current induced subgraph has
vertex expansion less than $\delta$, take a nonempty set
of at most half its order with fewer than $\delta$ times
as many outside neighbors. Delete these neighbors and
continue on **one** of the two sides, choosing the side of
larger treewidth. The drop in treewidth is at most the
number deleted, since all deleted vertices can be added
to every bag of the two decompositions, joining their trees
by one edge. At each step the decrease in order is at least
the size of the set used for the cut. So the total number
deleted as separators is at most $\delta N$. All external
neighbors in $R$ of the final subgraph were among those
deletions, even for very unbalanced cuts.

We stop with an induced subgraph $G$ of order $n$ and
treewidth at least $N/(2D_0^{1/20})$. In particular it never
gets down to a singleton. Write $D=D_n$. Then
$\log n/\log N\to1$, $D=D_0^{1-o(1)}$, and for large $N$
$$
   \xi(G)\ge\delta\ge1/D,\qquad
   \operatorname{tw}(G)\ge 2n/D^{1/10}.
$$
It suffices to produce the disjoint families of units of
[periodic placement](PERIOD.md) in $G$.

## Building one unit at a time

Follow the [construction for unbounded degrees](UNBOUNDED.md#retaining-access-despite-large-degrees)
with the parameters of order $n$, using $K$ as ambient graph
in case 1 and $R$ in cases 2 and 3. In case 3 every proper
subgraph of smaller order is 2-degenerate by minimality, so
$G$ has $O(n)$ edges even if $G=R$ (remove any vertex first).
In case 2 there is no need to count edges as no degree exceeds
$n^{7/10}$. Forbid the at most two vertices of degree
below three in case 3, as for the ends of the deleted edge in
case 1. In case 2 do **not** initially forbid vertices of low
degree or cut vertices. They will be handled as flags.
In all cases forbid at least four vertices, all vertices
of degree above $n^{7/10}$ in $G$, and all earlier units.
This gives the same $b$ candidate trees and induced $F$
of expansion at least $\beta=1/(64D)$, omitting at most
$n^{2/5}$ vertices of $G$.

Let $X$ contain the omitted vertices of $G$ and its exterior
neighbors in the ambient graph, with no others. Thus
$$
      |X|\le n^{2/5}+\delta N+N/D_0^{9/10}\le n/D^{4/5}.      \tag{2}
$$
In particular the [earlier bound](UNBOUNDED.md) requiring
an exterior of size at most $n/D^{50}$ would be insufficient.

Form the [torso](TORSO.md) $J$ of $F$. In a tree decomposition
of $J$ each omitted component can be given a single new bag
containing it and its at most two neighbors. Attach this to a
bag containing those neighbors, which form a clique in $J$.
Consequently
$$
 \operatorname{tw}(G)\le n^{2/5}+
          \max\{\operatorname{tw}(J),1+\lfloor2/\beta\rfloor\}.
$$
Thus $J$ has treewidth at least $n/D^{1/10}$, order at least
$n/D^2$ and expansion at least $1/(128D)$.

## Charging the flags

As in the torso proof, flag each exceptional torso vertex
and the at most two neighbors in $J$ of each omitted component
containing an exception. Treat all vertices of $F$ adjacent
to the candidate trees as exceptional. They number at most
$n^{4/5+o(1)}$. Also treat **all cut vertices of $F$**
as exceptional. To count their flags, use the disjoint
maximal sets $A_v$ in [the cut argument](PENDANT.md#disjoint-witnesses-for-the-outermost-cuts).
Each contributes at most two flags for **all** cut vertices
in it. Indeed the large-component property of $J$ puts no
torso vertex in $A_v-\{v\}$. If $v$ is retained, all omitted
components on its small sides have only $v$ as a neighbor in
$J$. Otherwise $A_v$ is connected and lies in one omitted
component. This saves the factor $1+1/\beta$.

* In case 1 the number of maximal sets is $O(|X|\log n)$
  by [the power-path count](PENDANT.md). Also treat the
  $O(|X|)$ vertices in the two local loss tests as exceptional.
* In case 2 each maximal set has its root a cut vertex of $R$
  or contains a vertex adjacent to $X$. Otherwise removing
  its root still separates its small sides in $R$. Treat as
  exceptional all vertices of $F$ of degree below three in $R$
  and all vertices adjacent to $X$. The number of these
  exceptions plus the number of maximal sets is at most
  $2(N/D_0^{9/10}+\Delta(R)|X|)$.
* In case 3 we give the power-path argument below. The same
  $O(|X|\log n)$ bound and the two local loss tests of case 1
  then apply, with the same additional exceptions.

In all cases the number of flags is at most $n/D^{3/5}$
by (2), since $\log n=D^{o(1)}$. In every edge replacement
avoiding these exceptions, internal vertices have degree
at least two, and two internal vertices of degree two cannot
share a neighbor there. In case 2 they all have degree at
least three.

### The power path in case 3

Here every vertex in $F$ has degree at least three in $R$.
Order minimality alone guarantees at least three outside
neighbors for every nonempty set $C\subseteq F$
with at least three vertices of $R$ outside it. Indeed if
there were at most two neighbors, adjoin to $C$ those
neighbors having at least two edges into $C$. Every omitted
neighbor costs at most one in deficit and every included
neighbor also costs at most one. This gives a smaller
nonempty graph of deficit at most two, impossible.

Take any small component $C$ at the cut vertex $v$ of $F$.
It must see at least two vertices of $X$. If a vertex in $C$
sees two, use the path of length two. Otherwise form
$U=C$ if $v$ has just one edge to $C$, and $U=C\cup\{v\}$
if it has more. Keep all edges inside $U$ and add a new
vertex adjacent to every vertex of $C$ seeing $X$. On $U$
the total deficit is at most one, at the vertex losing its
edge to $v$ or at $v$ itself. The new vertex has degree at
least two, so the total deficit is at most two. This graph
is smaller than $R$. A forced dyadic cycle must use the new
vertex. Opening it to its actual ends in $X$ gives a power
path through $C\cup\{v\}$. Equal ends would already give
a dyadic cycle in $R$. The [equal-length counting argument](PENDANT.md#disjoint-witnesses-for-the-outermost-cuts)
uses only the smaller-order bound for minimum degree three,
which holds here. This proves both the maximal-set estimate
and the loss tests.

## Finishing the construction

Use the [short peripheral cycle lemma](CYCLES.md) in $J$.
It gives a flag-free induced cycle $Y$ of length at most
$D^2$ with connected complement. The rest of the
[three-arm and modular proof](UNBOUNDED.md#reaching-the-cycle-from-three-directions)
uses precisely the properties just verified. In particular
the paths substituting for edges of $Y$ avoid every
exception, the
three colors give a nonzero change for the requested modulus,
and the two full trees are reserved before building another
unit. All units are in $G$, including the final return used
in [periodic placement](PERIOD.md). The resulting simple
dyadic cycle contradicts the assumption on $R$.

Finally (1) supplies a separator of size at most
$N/D_N^{1/20}+1$ leaving every component of order at most
$N/2$. Assign each vertex to a bag of a minimum-width
decomposition and take a weighted centroid of its tree.
After deleting the centroid bag, each remaining component
uses just one branch, by connectedness of the bags for a
vertex and coverage of every edge. This is a balanced
separation in the actual graph.
