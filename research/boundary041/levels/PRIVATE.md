# Realizing all the numerical tests on three contacts

The [near-power example](ADJACENT.md#near-powers-and-all-pairwise-shifts-can-coexist)
has the following stronger graph version. In particular one
can give the third contact a real position on a common cycle.
We allow degree-two subdivisions.

**Construction theorem.** There exist finite simple dyadic-free
graphs with a simple cycle $P$, a set $X$ of $n$ positions on
$P$, and $m=(1-o(1))nL$ different components off $P$,
where $L=\lfloor\log_2\ell\rfloor$ for the longest simple path
length $\ell$ of the whole graph, with all the following properties.

* Each component has exactly three attachment edges to three
  distinct positions, with distinct inner ends. Two positions
  lie in $X$. The third is private and differs across all $m$
  components. No unordered pair of contacts is repeated.
* All positions in $X$ and all private positions have degree at
  least three. The three inner ends in each component have degree
  two in it and three in the whole graph.
* For **every** component and every pair of its contacts, its
  set $A$ of passage lengths including both attachment edges
  contains a power, a power minus one, a power plus one and a
  power plus two, all the powers being at least eight. Every
  passage length is at least seven.
* For **any** two such sets $A,A'$, all three of
  $A+A'-2$, $A+A'-3$, $A+A'-4$ contain a power. This holds
  even for pairs in one component or the same set twice.
  Thus the [one- and two-region numerical tests](../repairs/README.md)
  hold simultaneously for these components. No disjoint use of
  two passages in one component is meant.

This shows why counting the private positions using just
these tests, the host cycle and the indicated attachment
counts cannot give $o(nL)$. It does **not** exclude such a
bound in a minimum graph. There are degree-two vertices both
in the components and in the gaps on $P$.

## The components

Take $h\ge2$, $n=h^2$. Index the components by the
$m=h(n-h)$ edges of the simple bipartite graph
$K_{h,n-h}$ on $X$, with hubs $u_1,\dots,u_h$ on its
first side. For the component indexed by the pair $u_i,y$
use the contacts $u_i,y$ and a fresh $z_{iy}$ outside $X$.
Put
$$
                 Q_i=2^{i+2},\qquad W=2^{h+5}.
$$
Begin each component with a triangle. At each of its three
vertices $a$ make a separate port $p$ and two internally
disjoint $p$–$a$ paths of lengths
$$
                        Q_i/2-2,\qquad W/2-1 .
$$
All path interiors are fresh. Attach the three contacts
by one edge each to different ports. This gives a simple
graph since the shorter path length is at least two.
The attachment and degree claims inside each component follow.

Between any two contacts a passage uses one leg of length
$Q_i/2-1$ or $W/2$ at either end and either one or two
edges of the triangle. A detour into the remaining leg
would repeat its triangle vertex. The set of costs is exactly
$$
      A=\{ Q_i-1,Q_i,\ W/2+Q_i/2,W/2+Q_i/2+1,\ W+1,W+2\}.
$$
In particular all the individual tests hold. The offers
$W+1,W+2$ give $2W$ in all three shifted sums for any
two pairs.

## Excluding all power cycles

Before inserting the edges of $P$, the private positions
are leaves. A cycle inside one component is the triangle or
one of the two-path cycles of length $W/2+Q_i/2-3$, strictly
between $W/2$ and $W$. Indeed each two-path part is attached
to the rest of that component at a single triangle vertex.

Every other simple cycle uses exactly the two nonprivate
attachments at each visited component, and hence projects to
a simple cycle of $K_{h,n-h}$. There are no repeated vertices
of $X$ and no parallel index edges. In particular every visited
hub has exactly two incident passages and at least two hubs
are visited. Each cost is a multiple of $W/2$ plus a remainder
in $[1,Q_i]$. If any cost uses a long leg then the total is
at least $W/2$ and the remainders sum to a positive number
at most
$$
                     2\sum_{i=1}^h Q_i<W/2 .
$$
Such a number is not a power of two. With only short legs,
if the visited hubs have index set $I$ of size $s\ge2$,
the sum is between $2\sum_{i\in I}Q_i-2s$ and
$2\sum_{i\in I}Q_i$. Both bounds are strictly between
$2\max_{i\in I}Q_i$ and $4\max_{i\in I}Q_i$ by distinctness
of the powers and $2(s-1)Q_1>2s$.

Finally arrange the $N=n+m$ positions of $X$ and the private
positions in any cyclic order. If $E$ is the current edge
count, take $R$ the smallest power of two strictly above
$E+N$. Join each successive pair, including the closing pair,
by a path of length $R+1$ with fresh interior, forming $P$.
This completes the degree claims at contacts. A cycle using
any of the new edges uses $b\ge1$ whole new paths by their
internal degrees. Its length is $bR+r$ with
$1\le r\le N+E<R$, again impossible for a power of two.

Deleting $V(P)$ leaves exactly the $m$ original components.
As $E=O(mW)$ and $R\le2(E+N)$, the longest path length
satisfies
$$
          W/2\le\ell\le E+N(R+1)=O(N^2W).
$$
Thus $L=h+O(\log h)$ and $m/(nL)\to1$ as claimed. Nothing
here supplies the subgraph minimality, 3-connectivity or
degree requirements on the remaining vertices that are
available in the [selected region](../powers/SELECTION.md).

## Requiring a simple 3-connected graph after suppression

One may also insist that suppressing all degree-two vertices
gives a **simple 3-connected graph**. Even in each component
separately, suppressing just the internal subdivisions and
adjoining a center at its three ports gives a simple
3-connected graph. The cycle lengths and all the tests
above refer to the subdivided graph.

Here are the changes. Take $h\ge3$, set $W=2^{h+6}$, and use
triangle corners $a_0,a_1,a_2$ with corresponding ports
$p_0,p_1,p_2$. For each $j$ keep the short path from $p_j$ to
$a_j$, and move the long path to run from $p_j$ to
$a_{j+1}$, subscripts modulo three. Put all private positions
consecutively in the cyclic order of $P$. Choose $E,R$ and
the gap paths as before, after the change.

Using only the two short or only the two long legs and
either triangle arc still gives the four required lengths.
For the other possibilities, a passage may use the third port
internally. Each visited endpoint port contributes $Q_i/2-1$
or $W/2$ including its attachment. If used, the third port
contributes both its internal paths, totaling
$W/2+Q_i/2-3$. There are at most two additional triangle
edges. Thus every passage uses a multiple of $W/2$ plus a
remainder at most $2Q_i$. The remainder is positive since
the endpoints, if both using long legs, reach distinct
corners and need a further connection. With no long leg
the passage again costs $Q_i-1$ or $Q_i$. An internal cycle
other than the triangle uses both paths at each visited
port and at most three triangle edges. Hence it too uses
a positive multiple of $W/2$ plus a positive remainder
at most $2Q_i$. For cycles projecting to the bipartite
graph use $4\sum_i Q_i<W/2$. This proves the same dyadic
exclusion. The gap argument and asymptotic count are unchanged.

After suppression the local component is a triangle with
$p_j$ adjacent to $a_j,a_{j+1}$. To check its completion
by a center, if the center is removed, deleting at most one
more vertex leaves a connected triangle part and every
remaining port meets it. With the center present every
surviving corner either meets a surviving port, or both
its ports were deleted, in which case the triangle and
the third port are intact. This proves local 3-connectivity.

In the whole suppressed graph the host is a simple cycle
on $N$ positions. All further edges are inside local
components or attach one port to one position, with no
loops or repetitions. Delete at most two vertices. If
at most one is a position the surviving host is connected.
Each component still has a path from each surviving vertex
to the host. Indeed its local completion remains connected
after removing the deleted internal vertices and the ports
of deleted positions, at most two removals. A surviving
port omitted in this check because its position was deleted
can reach a surviving corner, since there is at most one
internal deletion.

If two positions were deleted, every local component is
intact and connects all its surviving contacts. The
surviving positions in $X$ are connected through these
components since both classes of the underlying complete
bipartite graph survive. Each remaining private position
joins this connected part through its own component
unless the two deleted positions were precisely its
other contacts. At most one private position is exceptional
in this way. It has a neighboring private position on
the host cycle, and all private positions survived in
this case. Thus every remaining vertex is connected. This
proves the claimed 3-connectivity after suppression, without
transferring any unweighted cycle length through suppression.
