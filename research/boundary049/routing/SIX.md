# Exact routing at parents of boundary six or seven

Consider the [same 4-edge-connected multigraph](README.md)
$H$ with one exterior vertex $t$ of degree $d=6$ or $7$.
There are at least two children, each of degree four through
six. Assume $J=H-t$ is connected and bridgeless, as holds
when the parent is 2-connected. Select any even subset of
the edges at $t$ and pair them by an arbitrary outside
matching $M$. Include as virtual edges these pairs of selected
incidences at the children, counting loops twice.

We seek a connected spanning even subgraph on the children
using **all** virtual edges and some ordinary edges of $J$,
with degree at most four everywhere. This suffices to route
the prescription while visiting every child, even if they
can only handle two and four ends. At the end we give an
**exact test for actual routing** on 2-connected pieces, where
three visits might still work.

## The obstruction

Compress any group of at least two children with four or five
edges leaving it in $H$ into one child, dropping loops. Repeat
until none remains. The whole set has boundary $d$, so at
least two children remain. The graph stays 4-edge-connected
and deleting $t$ still leaves a connected bridgeless graph.
When lifting a solution, each compressed vertex has two or
four used incidences. Expand it with the [quota lemma](README.md)
on the group with everything else contracted to a root of
degree four or five. This keeps the incidences and gives
ordinary connectivity inside the group, with even total degrees
at most four. Conversely contraction of a solution gives a
solution since at most five edges leave the group and its used
boundary is even. Virtual edges incident there, even loops,
are counted via the selected original edges to $t$.

In **any** such final quotient, failure of the degree-four
test is equivalent to the following configuration.

* There is one degree-six child $x$. All other children are
  satellites. Each has exactly two edges to $x$ and two to
  $t$, with one satellite having **three** to $t$ instead
  when $d=7$. There are no other edges except $h=0,2$ or
  $4$ direct edges from $x$ to $t$. There are $(6-h)/2$
  satellites.
* All $h$ direct edges are selected. At each satellite the
  selected ends are paired among themselves by $M$.

Indeed every satellite then needs both its edges to $x$ by
connectivity and parity. Thus all six incidences at $x$ are
forced. For a version requiring connectivity **before**
adding the matching, replace the last sentence of the second
condition by requiring an even number of selected ends at
each satellite. Both versions follow from the proof below.

## Removing the last degree excess

We work in the final quotient and first require ordinary
connectivity. We use the following consequence of Catlin's
reduction. A connected bridgeless multigraph needing at most
one added edge to have two edge-disjoint spanning trees has a
connected spanning subgraph with any prescribed even odd set.
Indeed its reduction still needs at most one added edge, by
contracting in the two trees and pruning. By [the small
deficiency theorem and reduction argument](../ports/DEPTH.md#bounding-the-reduction)
the only nontrivial possibility is $K_2$, whose bridge lifts
to a bridge. The trivial reduction means collapsibility, as
claimed. The minimum number of added edges is the maximum
partition deficit $2(k-1)-e_J(\mathcal P)$ by matroid union
(one can add edges joining components of the two forests).

Write $n_i$ for the number of degree-$i$ children. If $n_6=0$,
the crossing estimate $\lceil(4k-d)/2\rceil\ge2k-3$ shows
that the preceding result applies. Prescribe odd vertices at
children receiving oddly many selected ends. Even total degree
then implies the bound four.

Suppose $n_6>0$. We can reserve one distinct ordinary incident
edge for every degree-six child while keeping two trees, except
possibly for **one freely chosen** degree-six child $x$. To
see this, use [formula (1)](README.md) with $S$ consisting of
degree-six children requiring reservations. First use the same
partition estimate at $S=\varnothing$ to check full rank
(the expression before minimizing is the partition surplus).
Any nonsingleton part disjoint from $S$ has boundary at least
six, so contributes at least one. Any nonsingleton part meeting
$S$ contributes at least $|A\cap S|+1$ by the two identities
following (1). Other parts pay at least $|A\cap S|$. Thus
even after the constant $2-d/2$ we have at least $|S|-1/2$,
enough by integrality. For the singleton partition we get
$$
                   2-d/2+n_6+n_5/2 .
$$
At $d=6$, $n_5$ is even, and at $d=7$ it is odd. This proves
full rank. Rado gives all the reservations unless $n_5=d-6$,
when omitting the demand at any one $x$ suffices.

With all reservations the two-tree parity construction works
at once. In the exceptional case let $B$ be what remains in
$J$ after reserving one edge for each degree-six child except
$x$. It has exactly $2|V(J)|-2$ edges by the degree sum, so
is the union of two edge-disjoint trees. Each reserved edge
has one designated owner. Suppose no ordinary connected
solution of maximum total degree four exists. The following
holds for **every** such choice of $x,B$ and owners.

1. All incidences at $x$ are present in $B$ or selected at
   $t$. Otherwise even degrees after parity correction already
   suffice everywhere.
2. Each edge $g$ of $B$ at $x$ belongs to a two-edge cut of
   $B$. Otherwise $B-g$ is connected and bridgeless, and
   adding $g$ restores the two trees. The preceding Catlin
   consequence gives the required parity while omitting $g$.
3. Every component of $B-x$ has exactly two links to $x$.
   Indeed take inclusion-maximal nonempty sets avoiding $x$
   with cut two in $B$. They cover the neighbors by step 2.
   Intersecting sets have union of cut two by submodularity
   and 2-edge-connectivity. Disjoint maximal sets have no
   edge between them since otherwise their union has cut at
   most two. Each set is connected since each component
   would cost at least two edges. If the $r$ sets leave any
   vertices of $B-x$ uncovered, partition into those sets,
   $\{x\}$, and the leftover. There is no edge from $x$ to
   the leftover. At most $2r$ edges then cross, while the two
   spanning trees need at least $2(r+1)$. Thus the sets are
   precisely the components of $B-x$, each with two links to
   $x$. Each of the two trees uses exactly one of
   the two links and restricts to a tree in each component.

Here is the key exchange. No reserved edge $e$ joins two
different components $A,C$ of $B-x$. Suppose its owner is
$u\in A$ and its other end belongs to $C$. Restore $e$ and
reserve instead an $xC$ edge $g$ with owner $x$. In the tree
using $g$, the removal of $g$ separates exactly $C$, so $e$
reconnects the tree. We have the same arrangement with $u$
now exempt. In $(B+e-g)-u$, the component containing $x$
contains all of $C$, via the other link. In $B[A\cup\{x\}]$
there are two edge-disjoint $u$–$x$ paths from the two trees.
Their first edges still link $u$ to that same component, as
does $e$. This contradicts step 3 at $u$.

Consequently every component of $B-x$ is also a component of
$J-x$ with precisely two links to $x$. Each needs at least
two links to $t$ by 4-edge-connectivity. If there are $q$
components, then $2q+h=6$, leaving exactly $d-6$ extra links
at $t$. Thus every component has boundary four or five. All
are singletons because of the initial compression. This is
exactly the asserted shape.

An odd selected count at any satellite allows a solution.
Keep one link there and at every other odd satellite, and
both at even satellites. The center has even total degree by
parity and uses fewer than six incidences. This proves the
ordinary version. When all counts are even but an edge of $M$
leaves a satellite, drop **both** its links to $x$, keeping
both links everywhere else. The matching still connects it,
and the center now has degree four. This proves the matching
version, including necessity by the forced links argument.

## What the obstruction means in the original graph

The six-edge center was never compressed. In the exceptional
case each satellite group is connected to it twice, and its
matched selected outlets, if any, are paired within the group.
In a single circuit visiting all children both links must be
used. Cutting at the center therefore leaves its two links to
each satellite paired, together with the prescribed pairs on
direct edges. No separate circuit is allowed. Conversely these
outside pairs can all be realized through their groups. At
each satellite add a temporary edge pairing the two center
links and use the expansion argument, with its other selected
pair if present. Open at that temporary edge.

Thus when the children are actual 2-connected pieces and need
only be visited, the only remaining question is whether the
center can realize three disjoint visits against **this one
matching**. Apply the [six-end characterization](../ports/README.md).
For recursive children one must also require the visits to
cover their designated descendants. This last property does
not follow from 2-connectivity. The [24-vertex control](CONTROL.md)
shows real failure for both a prescribed pair and a four-end
test. It also illustrates why a failure for one matching cannot
be used as a dyadic counterexample.
