# Rigidity of the sum of two crossing lengths

Let $G$ be a finite simple graph, with four distinct terminals
partitioned into a left and a right pair. Suppose adding all
missing edges among the terminals gives a 3-vertex-connected
graph, and $G$ itself contains neither a 4-cycle nor an 8-cycle.
A linkage consists of two vertex-disjoint simple paths joining
the left pair to the right pair, in either permutation. Assume
at least one linkage exists.

**Theorem.** If every linkage has the same **sum** of edge
lengths, $G$ has at most three nonterminals. In fact every
linkage spans $G$, each of its paths is induced, and there are
at most two further edges, incident to a common vertex if
there are two.

These hypotheses apply between consecutive disjoint separating
pairs of $H=J-xy$ when $J$ is 3-connected, $H$ avoids 4- and
8-cycles, and the pairs separate $x$ from $y$ in the same
order along two internally disjoint $x$–$y$ paths. Take the segment including its boundary pairs.
All edges out of the segment leave via those four terminals,
so adding the terminal clique preserves 3-connectivity by
shortcutting outside excursions after any two deletions.
Two internally disjoint $x$–$y$ paths in $H$ give a linkage by
restriction. More generally the same argument applies between
any two disjoint pairs ordered along those paths. Independent
linkages in successive segments concatenate at their scheduled
boundaries, because either permutation is allowed. A path
joining the first terminal pair on the outside at one end and
another joining the final pair on the outside at the other end
close the two through paths to one simple cycle.

## Consequences of rigidity

Fix a linkage with rails $P,Q$, indexed in order from left to
right. A detour between **distinct** contacts on one rail,
otherwise avoiding both rails and using no rail edge, has the
same length as the interval it replaces. In particular there
are no chords. Also consider disjoint links from $P_i$ to $Q_j$
and from $P_u$ to $Q_v$ with interiors off the rails. When
$i<u$ and $j>v$, exchanging tails via the two links gives
another linkage. Thus the sum of the two link lengths is
$(u-i)+(j-v)$.

Any component $K$ off the rails has at least three distinct
contacts by 3-connectivity with the terminal clique. It has
at most two distinct contacts on each rail. Indeed three such
contacts can be joined as leaves of a tree with its interior
in $K$. The three pairwise distances strictly satisfy the
triangle inequalities, whereas distances along one rail do
not.

## No cyclic component

Suppose $K$ contains a maximal 2-connected subgraph $U$ of
order at least three. Every component of $K-V(U)$ meets $U$
by edges at only one vertex of $U$, since otherwise there is
an ear enlarging $U$. A vertex of $U$ **reaches** a contact
if it has a path there otherwise in $K$ avoiding the rest of
$U$. Such paths from distinct vertices of $U$ to distinct
contacts are internally disjoint from each other. Each
vertex of degree two in $U$ reaches some contact by its
third incident edge and connectivity after deleting that
vertex.

By Menger there are three disjoint paths from $U$ to the
rails. Truncate at the last visit to $U$ before the first
rail visit. The added terminal edges are never needed.
Two of the paths go to the same rail, say $P$, from
vertices $a,b$ of $U$ to distinct contacts. Every simple
$a$–$b$ path in $U$ has the same length, by extending it
between these contacts.

Use the [bipolar ordering argument](../../boundary035/gap/README.md#no-cyclic-component-outside-a-longest-cycle)
in $U$ from $a$ to $b$. Direct edges forward. Directed
prefix length is a well-defined rank, increasing by one
on edges, since any prefix can be completed by a common
directed suffix. Choose a shortest positive directed path
$F$ from any split (outdegree at least two) to any merge
(indegree at least two), say from $s$ to $t$. Such a path
exists since $a,b$ qualify. Interior vertices have degree
two by minimality. Another directed $s$–$t$ path $F'$
exists. Otherwise a directed prefix entering $t$ on a
different edge and a directed suffix leaving $s$ on a
different edge avoid the interior of $F$ by its forced
steps. They are disjoint since a meeting would supply an
alternative. Joining them via the reverse of $F$ gives a
longer simple $a$–$b$ path, impossible.

The two paths have equal length $r$ by rank, are internally
disjoint by the forced steps and have **all** interiors of
degree two by minimality. Their cycle has $r\ge3$ by
simplicity and exclusion of 4-cycles. Every interior
vertex has two different path lengths both to $a$ and
to $b$, using the unequal arcs to $s$ or $t$ and a
directed prefix or suffix disjoint by rank. Consequently
it cannot reach a $P$ contact, since one of the contacts
at $a,b$ differs from that contact. All interiors must
therefore reach $Q$.

Take consecutive interior vertices $w_1,w_2$ of $F$.
The two arcs between them have different lengths, so
both reach only the same single $Q$ contact $q$. If there
were another $Q$ contact, it would be reached from some
$z$ in $U$ by connectedness of $K$. Take a path in $U$
from $z$ to its first point of the cycle. At least one
of $w_1,w_2$ is distinct from this point and not antipodal
to it, since they are adjacent. Hence from $z$ to that
vertex two lengths are available, contradicting rigidity
between the distinct $Q$ contacts.

Thus each interior vertex of $F,F'$ must touch $q$ directly.
An off-$U$ component at such a vertex would be separated
by that vertex and $q$. Now $s$, its two successors on
the paths, and $q$ give a 4-cycle. This proves that $K$
is a tree.

## Only a double star could remain

Any vertex of $K$ has at most one neighbor on each rail,
since two on one rail would have interval length two and
give a 4-cycle. Thus $K$ cannot be a singleton, and every
leaf of $K$ touches both rails. Two vertices at distance
two in $K$ cannot both touch the same rail. A common
contact gives a 4-cycle. Distinct contacts give a detour
of length four and hence an 8-cycle.

Suppose a longest path in $K$ begins $u,v,w$.
The vertex $u$ is a leaf, so $w$ has no rail contact.
No neighbor of $v$ other than $u,w$ exists, since it
would be a leaf by longestness, at distance two from
$u$. Thus $v$ touches a rail. The vertex $w$ cannot be
a leaf and needs a third neighbor off the chosen path.
The branch there has depth at most two from $w$.
At depth one a leaf is impossible, being at distance
two from $v$. At depth two there can only be a single
leaf in this branch, since two siblings would violate
the distance-two restriction. Its parent must therefore
have a rail contact too, at distance two from $v$.
Hence the parent and $v$ touch opposite rails.

This is impossible as well. Name the leaf at depth two
$u'$. Suppose $v$ touches $P$. If its contact is the same
as that of $u$ then no second $P$ contact is possible.
Indeed distances from any other attachment vertex to the
adjacent vertices $u,v$ differ, contrary to rigidity of
paths to that second contact. If their contacts differ,
these two contacts delimit an interval of length three.
The $P$ contact of $u'$ must be one of the two, but
its detour to the other has length at least five. Thus
$P$ has only one contact. Applying the same argument
to $u'$ and its parent gives only one $Q$ contact, a
contradiction. This leaves $K$ consisting of just an edge
$uv$, with two contacts at either end.

## Switching a double star

At least one rail, say $P$, has distinct contacts at
$u,v$. Renumber by translation so that $u$ touches
$P_0$ and $v$ touches $P_3$. Write $Q_0,Q_b$ for
their respective other contacts. Then $b=0,3$ or
$-3$. The last is impossible because exchanging tails
via the two length-two links would replace six edges
by four.

Switch $P[0,3]$ to $P_0uvP_3$. By the classification
just proved for **every** linkage, the previous
$P_1,P_2$ now form a two-vertex off-rail component.
Thus originally there are direct edges $P_1Q_z,P_2Q_w$,
where $w-z$ is zero or three by the same ordering rule.

If $b=0$, neither $z$ nor $w$ can be zero, by a
4-cycle using $u$ or $v$. Comparing the link at $P_1$
with the length-two link at $P_0$ if $z<0$ and at
$P_3$ if $z>0$, the exchange rule yields
$z\in\{-2,1\}$. Likewise $w\in\{-1,2\}$. None of
the differences is zero or three.

If $b=3$, a zero
$z$ gives a 4-cycle and $z=-2$ gives an 8-cycle via
$P_1P_2P_3vuQ_0$ and $Q[{-2},0]$. No other negative
$z$ is possible by the exchange rule at $P_0$.
Symmetrically $w<3$. Hence $0<z\le w<3$ forces
$w=z$. But then applying the already excluded case
$b=0$ to the switched linkage gives a contradiction.
This excludes all off-rail components.

## Counting the remaining edges

The only further edges are direct rungs. Their index
pairs are nondecreasing in both coordinates when sorted
lexicographically, because an inversion would have gaps
summing to two by the exchange rule and give a 4-cycle.
Each nonterminal needs at least one rung by degree.
Consecutive pairs therefore advance by at most one in
either coordinate. A simultaneous advance gives a
4-cycle. Any two successive single-coordinate advances
also give a 4-cycle between the outer rungs, including
when one coordinate stays constant. This proves the
theorem.
