# A finite calculation on series-parallel networks

The three conclusions below concern an arbitrary finite
simple graph $F$ containing no subdivision of $K_4$ and
no cycle of length $4,8,16$. Call vertices of degree two
in $F$ **low**. All paths are simple. Use nested sets
$Z_0\subseteq Z_1\subseteq Z_2$ satisfying the following
path restrictions.

* No path of length in $E=\{2,6,14\}$ between low vertices
  avoids $Z_0$.
* For $i=0,1$, no path of length in $H=\{1,3,7,15\}$ from
  $Z_i$ to a low vertex has every vertex except its start
  outside $Z_{i+1}$.

In an individual nontrivial block (a maximal 2-connected
subgraph of order at least three), call the vertices
belonging to $Z_2$ or shared with other blocks special.
Bridges count as separate blocks. We prove these facts.

1. A nontrivial block with a specified root and no special
   vertices other than possibly the root is impossible.
   There is also an unrestricted rooted version. In any
   nontrivial 2-connected graph without a $K_4$ subdivision
   or a cycle of length $4,8,16$, there is a path of length
   $2,6$ or $14$ between two degree-two vertices **other
   than** a specified root. The path in this version may
   go through the root.
2. A block with $k$ special vertices has order $O(1+k)$
   with an absolute constant.
3. Consider a chain of blocks with successive distinct
   joining vertices, including one vertex at each end.
   Each block has two distinct specified vertices, its
   left and right ends. Only consecutive blocks intersect,
   in the right end of one and the left end of the next.
   No vertex of the chain lies in $Z_2$, and all vertices
   except the two ends of the whole chain have no further
   incident edges in $F$. Then there are at most seven
   blocks.

The computation [check.py](check.py) uses only the Python
standard library. From the repository root run

    python3 research/boundary042/packing/check.py

The expected output is

    clean profiles by pole types: [1, 1, 1, 1, 1, 3, 1, 3, 55]
    maximum clean interior order: 9
    strip profiles after 22 joins: 0
    rooted leaf expressions checked explicitly: 100
    chain profile counts: [7, 12, 9, 6, 5, 4, 2, 0]

The tests use necessary conditions. No acceptance of a
profile certifies existence. We give the coverage proof
because the graph orders and degrees are unbounded.

## Construction universe

Delete any edge $st$ of a nontrivial block and use $s,t$
as the ordered poles. What remains admits an expression
starting from single edges with these operations.

* Series joins identify the right pole of the first child
  with the left pole of the second. This creates one new
  interior vertex.
* Parallel joins identify corresponding poles, with no
  other intersections.

Indeed consider a connected network with poles $s,t$
whose completion by $st$ is 2-connected and contains no
$K_4$ subdivision. Allow a single edge as a base case.
If $st$ is present, set it aside as a parallel branch.
The rest is connected since the edge is not a bridge.
If there is a cut vertex, it is internal and separates
exactly two sides, one containing each pole, since adding
$st$ recovers 2-connectivity. Split in series there.
Each child's completion is 2-connected or a single edge.
This follows by replacing outside excursions by the pole
edge, also after any one vertex deletion. Its new edge
can be expanded by an outside path using $st$ and the
other child, so it cannot create a $K_4$ subdivision.
If instead there are several components after removing
the two poles, split them in parallel with their edges
to the poles. They each reach both poles, and the same
completion property follows by shortening excursions.

In the only remaining case $st$ is absent, the network
is 2-connected and the interior is connected. Take two
internally disjoint $s$–$t$ paths. Both have interiors.
Join their interiors within the network minus the poles
by a path meeting the two interiors only at its ends.
These paths and the completion edge give a $K_4$
subdivision, impossible. This proves the construction
by induction. In the expression for an actual block
every interior vertex at any node has all of its block
incidences at that node.

## Recorded information

A pole has type 0 if in $Z_0$, type 1 if in $Z_1-Z_0$
and type 2 otherwise. Thus type 2 is deliberately allowed
also on $Z_2-Z_1$. Every new vertex made at an ordinary
series join must be nonspecial, so has type 2 and is
outside $Z_2$. Joins creating special vertices will be
handled separately.

A profile $(a,b,l,p,q,u,v)$ records the following information.

* $a,b$ upper bound the degrees at the left and right poles
  respectively, with degrees capped at two.
* $l$ gives guaranteed lengths between the poles.
* $p,q$ give guaranteed lengths from the left or right pole
  to an interior low vertex.
* $u,v$ do the same with the **opposite pole avoided**.

Only lengths through 16 are kept. In all these path lists
the interior vertices of the network used on a path,
including its low target, must be nonspecial. For the chain
calculation we explicitly allow visits to the clean chain
junctions, using the actual low status determined by both
incident blocks. A listed path may visit a network pole,
subject to the opposite-pole restriction above. Only one
path of a given length is required. The initial edge has
degrees one, $l=\{1\}$ and all other lists empty.

With left and right pole types $i,j$, the function
'allowed' checks the $H$ restriction at each pole of
type 0 or 1. At the left pole, use $u$. Also use $p$ if
$i=0,j=2$, since then the opposite pole is outside $Z_1$.
Apply the reflected test at the right pole.

## The joins

Use child profiles $(a,b,l,p,q,u,v)$ and $(c,d,m,r,s,w,z)$
in that order. Sums of lists below are pairwise sums
truncated at 16. A conflict means two lists have some
pair summing to a member of $E$.

At a series join the new vertex is outside $Z_2$.
Use $q$ from the first side, reduced to $v$ when $i=0$,
and $r$ from the second, reduced to $w$ when $j=0$.
A conflict gives a forbidden low-to-low path across the
junction. If $b+c=2$, the junction itself is low, so
neither of these lists can meet $E$. In this case enlarge
$p$ by $l$ and $s$ by $m$. The result has degrees $(a,d)$
and lists
$$
 l+m,\quad p\cup(l+r),\quad s\cup(m+q),\quad
 p\cup(l+w),\quad s\cup(m+v).
$$
For instance the fourth list allows a target in the first
side by any recorded path to it, since the new right
pole was never in that side. If the target is in the
second side the path there must avoid that right pole.

At a parallel join reject a repeated edge and any pair
from $l,m$ summing to $4,8,16$. For $i\ne0$, reject
a conflict at the left pole between $u,w$ if $j=0$,
and test both $u,r$ and $p,w$ otherwise. Thus at least
one path avoids the opposite pole and the two paths
meet only at the joining pole. If the opposite pole
has type 0, both paths must avoid it. Use the reflected
test at the other pole. The result has degrees $(2,2)$ and lists
$$
 l\cup m,\qquad
 p\cup r\cup(l+z)\cup(m+v),\qquad
 q\cup s\cup(l+w)\cup(m+u),\qquad
 u\cup w,\qquad v\cup z .
$$
For example a path through the second side to the right
pole continuing in the first side must avoid revisiting
the left pole, explaining $m+v$. Paths confined to one
side need no such concatenation. All series and parallel
results are subjected to the pole checks.

## Closure and rooted blocks

The function 'saturate' starts all nine rows with the
single edge and repeatedly applies every join in each
order. For every resulting profile it records the largest
interior order obtained, adding the two child orders plus
one for series, plus zero for parallel. It stops only
at equality of the **whole table including orders** with
the preceding iteration. Thus by induction it covers
every network with nonspecial interior, of arbitrary
expression depth. The largest recorded order is nine.

For a nontrivial block rooted at $s$ take an incident
edge $st$ and use the expression for its deletion. If
$s\in Z_0$ and every other vertex is nonspecial, the row
of type $(0,2)$ contains only the single edge, impossible
after deleting $st$ in a simple graph.

Otherwise, with all vertices other than the root
nonspecial and $s\notin Z_0$, no low-to-low path of the
prohibited lengths can occur even via the root. Use the
free row $(2,2)$ ignoring the other pole restrictions.
This same argument proves the unrestricted rooted version
by assigning both poles type 2 and treating only the root
as exempt from being low. No low status is used for the
root of the entire expression.

In 'check_leaves' restore $st$. Exclude a duplicate edge
or a cycle of length $4,8,16$ using that edge and $l$.
If $b=1$, the pole $t$ now has degree two, so also test
$q\cup(1+u)$ against $E$. To finish, generate every
expression surviving these tests from the table, going
backwards over **all** pairs of profiles yielding each
entry. This terminates since the pair (maximum interior
order, presence of length one) strictly increases
lexicographically from either child to its parent, which
is checked on every production. At the base of this
recursion is the single edge. For every final expression
construct the graph with root 0, second pole 1 and restored
edge. Each series join creates a distinct new numbered
vertex. Depth-first enumeration of simple paths certifies
a path of length in $E$ between distinct degree-two
vertices other than the root in every case. This proves
both assertions of conclusion 1.

## A linear bound for a block with special vertices

We use the following safe weakening. For fixed pole types,
a profile with larger degree bounds and smaller lists can
replace one with smaller degree bounds and larger lists.
All the rejection tests weaken monotonically. In particular
a degree increase can cause a junction to go unmarked,
dropping its path guarantees. Each output update is
monotone in the same direction. The function 'prune'
keeps a subset of profiles so that every discarded one
has such a weaker representative. The proof does not
require any representative to be realizable.

Now consider a chain of joins going upward in an expression.
Start from any one subtree, with no information on its
interior. At each join the other child has nonspecial
interior and the join creates no special vertex. The
function 'check_strips' starts with degrees bounded by
$(2,2)$ and all lists empty for the unknown subtree, for
each possible pair of pole types. Thus no path guarantee
goes through the interior of that subtree. It computes
every extension in either order with a clean sibling,
using the table and the safe weakening. No profile survives
22 steps. The bound applies even if a single special pole
persists throughout the chain, and even if both initial
poles are special.

In an expression for a block minus one edge distinguish
the series nodes creating special interior vertices. There
are at most $k$ of them. If there are none the clean bound
applies. Otherwise keep the tree of their paths to the
root. Its leaves are distinguished, so it has at most
$k-1$ branching nodes. The remaining nondistinguished
nodes with one kept child form $O(k)$ chains of at most
21 nodes, by the preceding check. Thus the kept tree has
$O(k)$ nodes. Each missing child has at most nine interior
vertices, while a kept node contributes at most one new
vertex. Adding the two poles proves conclusion 2.

## A chain of blocks

The function 'check_chains' reads the blocks from right
to left. At a current left endpoint store $(d,P)$, an
upper bound on its capped degree in the processed part
and guaranteed lengths to interior low vertices of
that part. Initially use $(2,\varnothing)$, ignoring any
degree loss or low status at the extreme right end.
After each step keep weaker profiles as before.

For a bridge prepended to this endpoint, the new profile
is $(1,1+P)$. If $d=1$, the old endpoint is low. Reject
an entry of $P$ in $E$ and add length one to the new list.
For a nontrivial block, call its left pole $s$, its right
pole $z$ (the old endpoint), and choose an incident edge
$st$ of the block. Use the free expression for deletion
of $st$. The vertex $z$ has degree at least two in this
block alone and has an incidence in the following block
if there is one. We never count it as a new low vertex,
including in the first step. Allow the following two cases.

* If $t=z$, use any clean profile and restore $st$.
  Check duplicate edges and forbidden cycle lengths, and
  reject a conflict between $P$ and $q\cup(1+u)$. The
  latter paths reach interior low vertices of the new
  block from $z$. The new left list is
  $p\cup(1+v)\cup((l\cup\{1\})+P)$.
* Otherwise $z$ is created at a series join. Both children
  there have nonspecial interiors. At the join reject a
  conflict of $P$ with $q\cup r$ in the child notation.
  Include the following block's contribution by increasing
  the right degree bound of the first child to two and
  extending its $p$ by $l+P$ and its $q$ by $P$. This
  never forces $z$ to be low. The extra paths use a new
  part meeting the two children only at $z$. It is safe
  to leave $u,v$ unchanged, omitting some available paths.
  Apply the ordinary series rule. Enumerate all further
  joins with clean siblings in either order. At most 21
  are possible by the unknown-subtree check, and the
  program checks exhaustion again here. At any such stage
  we can restore $st$. Test for duplicate edge and forbidden
  cycles, and if $b=1$ apply the check for low $t$ just
  as in 'check_leaves'. The new list is $p\cup(1+v)$,
  enlarged by $l\cup\{1\}$ if $b=1$.

In both cases the new degree bound is two. The two cases
cover every placement of the other articulation, even
when the block would cease to be series-parallel on adding
an artificial edge **between the two articulations**.
The expression here always uses a genuine deleted edge.
All paths to lows beyond the join are valid individually
and can only be combined with paths in a fresh part.
No profile remains after eight blocks, proving conclusion 3.
