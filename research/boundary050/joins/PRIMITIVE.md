# Induced cycles allow four links in a primitive carrier

**Theorem.** Let $Q$ be a finite simple 3-connected cubic graph in
which every three-edge cut isolates a vertex. Suppose a spanning
2-factor has the following properties.

* Each factor cycle is induced in $Q$.
* Contract the cycles and forget parallel multiplicities. The
  resulting simple graph $T$ is a tree of maximum degree three.

Then one simple cycle of $Q$ meets every factor cycle, using
**exactly two links per tree edge**. Here all edges between
distinct factor cycles are links. The multiplicity on each tree
edge is arbitrary subject to the hypotheses.

Indeed at every factor site the unique edge off its cycle is a
link, by inducedness and cubicity. Thus all link endpoints are
distinct. Every bundle on a tree edge is a cut in $Q$, with at
least one whole cycle on either side. It therefore has at least
four links. The [general selection lemma](BUNDLES.md#a-selection-lemma-on-a-circle)
by itself asks for five on a tree edge joining two degree-three
vertices. The [four-link obstruction](FOUR.md) has two-edge cuts.
We use primitivity to control *which* pairs of parent links fail.

## The graph of possible visits

A one-vertex tree is immediate. Otherwise root the tree at a leaf.
Write $C_v$ for the factor cycle of a tree vertex $v$. For each
nonroot vertex $v$ define its **feasibility graph** $F_v$ on the
parent links. A pair is adjacent when its two sites on $C_v$
can be joined in the subtree of $v$ by a simple path meeting
every factor cycle there and using two links per internal tree
edge. We prove by induction that

1. $F_v$ is connected,
2. every three vertices of $F_v$ contain an adjacent pair,
3. $F_v$ is complete when it has at most five vertices.

At a leaf any pair works. By induction, for each child $u$ put
$b_u=1$ when $F_u$ is complete and $b_u=2$ otherwise. Every
$b_u+1$ contacts of that child on $C_v$ supply a feasible pair.
There are at least $2b_u+1$ contacts, since in the second case
there are at least six. A pair supplies an excursion through
that child's whole subtree between the corresponding two sites
of $C_v$. Different child excursions are disjoint and have
interiors off $C_v$.

With one child, one of the two arcs between any two parent sites
contains at least $b_u+1$ child contacts. Replace the segment
between a feasible pair there by the excursion. Thus $F_v$ is
complete. With two children $B,C$, apply the selection lemma
with three colors, the third being any three parent sites with
all pairs allowed. This gives property 2 by deleting the virtual
edge on the chosen parent pair as in [the tree construction](BUNDLES.md#choosing-the-parent-links-and-expanding-the-paths).

## Where a pair can fail

Fix a failed pair of parent sites $x,y$ at a two-child vertex.
We claim that **all** contacts of $B$ lie on one open $x,y$ arc
and **all** contacts of $C$ on the other.

First, no feasible child pair can interlace $x,y$. Otherwise
choose that pair and any feasible pair for the other child.
Of the two alternate matchings of consecutive ends on these six
sites, at least one joins the three pairs into a single circuit.
Indeed, after identifying the ends of each pair the matching
gives a 2-regular multigraph on three vertices. It is disconnected
only if there is a loop, that is, a matched pair of equal colors.
If both matchings failed, we would have two such monochromatic
adjacencies at opposite parities in cyclic order. They are disjoint
since each color occurs just twice. Up to rotation the adjacencies
must then occupy positions $1,2$ and $4,5$, leaving positions
$3,6$ for the third color. No pairs interlace in this order.
This proves the assertion, since deleting the virtual pair $x,y$
from a single circuit gives a feasible path.

By connectivity of each child's graph, all contacts of that
child are therefore on the same open arc. If the two children
occupy the same arc, scan that arc from $x$ and take the first
completed feasible pair of either child. Before that stop the
other child $u$ lost at most $b_u$ contacts, or it would have
completed a pair strictly earlier. At least $b_u+1$ of its
contacts therefore remain strictly after the stop and before
$y$. They supply the second feasible pair. The two segments
between matched sites are disjoint on this one arc, and replacing
them by the two excursions gives a simple $x$–$y$ path.
This proves the claim.

## The two extra exits

Take the closed interval on the $B$ arc from the first to the
last $B$ contact and all cycles of the subtree of $B$. This set
has only two rim edges out, plus one link per **parent** contact
strictly inside the interval. Indeed it includes all the $B$
links, no $C$ contact occurs there, there are no chords, and
the only tree edge out of the child subtree leads to $v$.
Both the set and its complement contain whole factor cycles.
Its boundary is therefore at least four. So at least two parent
contacts occur strictly between the extreme $B$ contacts.
The same holds for $C$. Together with $x,y$ this forces at
least six parent links, proving property 3.

Moreover any one of those intervening parent contacts $z$ is
adjacent in $F_v$ to **every** other parent contact. To see this,
remove $z$ and read around the remaining linear order. Starting
just after $z$ one encounters a $B$ contact before the entire
$C$ block and another $B$ contact after it, if $z$ was internal
to the $B$ interval. No second parent site can cut this order
into two pieces separating all $B$ contacts from all $C$
contacts. For a site internal to the $C$ interval interchange
the names. The claim about failed pairs now proves the assertion.
Thus $F_v$ is connected whenever it has a failed pair, and
otherwise it is complete. This finishes the induction.

At the root leaf choose any feasible pair at its only child
and close the corresponding excursion by either arc on the
root cycle. All links have distinct endpoints, all arcs used
at a given cycle are disjoint, and the child paths occupy
disjoint subtrees. The result is the required simple cycle.

This uses every link of $Q$ in the cut counts. A spanning tree
of the quotient with extra links between other cycles would
not in general give those counts. The conclusion concerns
visits to cycles. No particular total length is asserted.
