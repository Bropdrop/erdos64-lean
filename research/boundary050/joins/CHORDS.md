# Removing the induced-cycle condition

**Theorem.** Let $Q$ be finite simple cubic and 3-connected,
with every three-edge cut isolating a vertex. Suppose it has a
spanning 2-factor for which contracting cycles, deleting loops
and merging parallel edges leaves a **tree of maximum degree
three**. Then one simple cycle of $Q$ meets every factor cycle,
using exactly two links per tree edge. Chords of the factor
cycles are unrestricted.

This improves the [induced case](PRIMITIVE.md). In particular
the number of links on each tree edge may be just four. The
hypothesis concerns all links between distinct cycles. We
cannot simply drop additional links between nonadjacent tree
vertices for this proof.

## An interval lemma

Let $I$ be a finite path with some additional edges. Let $B$
be a set of at least two sites such that after deleting any one
site every remaining component contains a member of $B$. Give
$B$ a connected graph $F$ of feasible pairs. For any two distinct
sites $p,s$ of $I$ there are disjoint paths in the augmented
path from $p,s$ to the ends of **some edge of $F$**. Zero-length
paths are allowed.

First we can reach two distinct sites of $B$ by disjoint paths,
by Menger's theorem. Indeed after any one deletion a surviving
start can reach a surviving member of $B$. Call two distinct
members of $B$ compatible if they can be reached disjointly
from the two starts in either order. Fix one reachable pair
$a,b$. Put $a$ and all members incompatible with $a$ in a class
$S$. This excludes $b$. For any $u$ outside $S$ take paths
reaching $a,u$. For $v\in S$ distinct from $a$, go from $v$
to the first point of these paths encountered along a shortest
route to their union. If that point is on the path to $u$,
we can reach $a,v$ disjointly, a contradiction. If it lies
on the path to $a$, we can reach $u,v$ disjointly instead.
Thus every pair across $S$ is compatible, including pairs
with $a$. Connectivity of $F$ supplies an edge across $S$.

## Growing the interval

Use the same [three induction assertions](PRIMITIVE.md#the-graph-of-possible-visits)
on the parent-link graph $F_v$, allowing chords in the simple
paths. The proof up to and including [the separation of the
two child sets](PRIMITIVE.md#where-a-pair-can-fail) only needs
the ring order and feasible excursions, so applies unchanged.

At a binary node suppose $x,y$ fail. Thus all contacts of
one child, denoted by $B$, are on one open $x,y$ arc and
those of the other, $C$, on the opposite arc. Use the same
letters for their contact sets. Cut the ring order at a
**fixed** member of $C$. In this linear order start with the
closed interval from the first to last member of $B$. Repeatedly
enlarge it if a chord with one end in the interval has the
other outside. Take the smallest interval containing the old
one and that end. Fix the choice order once for this node,
independently of any failed pair. A cycle site has only one
edge off its cycle. The interval extremes are always either
contacts of $B$ or ends of chords already used in enlargements.
Consequently the inner end of any enlarging chord is strictly
interior.

At every stage the interval with its internal chords has the
deletion property in the interval lemma. This holds initially
because the extreme sites are in $B$. An enlargement adds a
path from an old extreme through the new sites and back by the
chord to a distinct old site. Deleting one old site leaves
an attachment for the added path. Deleting one new site leaves
each surviving portion attached to the old interval. Extra
chords cannot invalidate the property.

**No enlargement can first leave the open arc containing $B$.**
Otherwise the chord goes from some strictly interior site $s$
of the current interval to a site $t$ of the opposite open arc,
since $x,y$ already have links. At least one of the two sections
from $t$ to $x$ or $y$ on that arc contains $b_C+1$ contacts of
$C$, using the count $|C|\ge 2b_C+1$ in the induction. Use the
corresponding excursion to join $t$ to that endpoint along this
section. From the other parent endpoint go along the $B$ arc up
to the first extreme $p$ of the current interval. By the lemma
at $p,s$ and connectivity of the child's feasible graph we can
join $p$ to $s$ in the interval and the child subtree using a
feasible $B$ excursion. The two constructions are disjoint.
Joining them by $st$ gives a simple path between $x$ and $y$
meeting all descendants, a contradiction.

## Counting the exits

Thus the final interval is in the open $B$ arc and has no
chord leaving it. Take it together with all factor cycles in
the $B$ subtree. Its boundary consists of the two rim exits
and the parent links at sites in the interval. Each side
contains at least one whole cycle, so the boundary costs at
least four. The interval therefore contains at least two
parent sites. Its construction is independent of the failed
pair, and for **every** failed pair it is strictly on the arc
of $B$. Hence all these parent sites are adjacent to every
other parent site in $F_v$. The same argument with $B,C$
exchanged gives at least two more in the opposite arc.

Together with $x,y$ there are at least six parent sites in
the event of failure. This proves both connectivity and
completeness through five parent links, finishing the induction.
Close at the root as in the induced case.

## Consequence for dyadic cycles

For this family, every $m$-site region $U$ with $b$ outgoing
edges and dyadic-free expansion under any of the seven assignments
satisfies $m\le C_0(1+b)$ for an absolute non-effective $C_0$.
Indeed in a sequence with $m\to\infty$ and $b=o(m)$, there
would be linearly many factor cycles wholly in $U$ by [the
restriction argument](BUNDLES.md#local-bound-on-primitive-cores).
The simple cycle meeting them all, restricted to $U$ and
opened once if needed, would give at most $1+b$ disjoint
paths meeting all those cycles. This contradicts the [carrier
path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
As elsewhere, a cycle meeting every factor cycle has no
automatic power-of-two length.
