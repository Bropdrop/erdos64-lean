# A private edge with a repeated opposite turn is necessary

Let $G$ be a nonempty finite simple cubic graph of girth ten
with no simple cycle of dyadic length. Suppose a family of
distinct ten-cycles, called faces, covers every edge of $G$.
Write $m(e)$ for the number of selected faces containing $e$.
A private edge has $m(e)=1$. At an endpoint of a private edge,
the **opposite turn** is the pair of the two other incident edges.

**Theorem.** If $m(e)\le3$ on all edges, some private edge has
an endpoint at which **two** selected faces use the opposite turn.
In particular an inclusion-minimal edge cover, if one exists,
has such a turn or an edge on at least four of its faces.
The proof does not need minimality.

The [local examples](README.md) give the required repetition
at every endpoint on one face. They explain why a purely local
exclusion of repeated turns near private edges cannot finish
the argument.

## Incidences under the contrary assumption

At a private edge, only its own face can use it. The third edge
at each end must be covered, so the opposite turn must occur.
Assume the opposite turn always occurs just once. The three
incident edge counts are then $1,1,2$. If none is private, the
counts are at least two and have even sum, so are either $2,2,2$
or $2,3,3$. These three lists determine the turn counts. In
particular each edge of count two uses each possible continuation
once at **each** of its ends. At a vertex of type $2,3,3$,
the straight turn between the two triple edges occurs twice.
Each turn using the double edge occurs once.

If there is no triple edge the
[one-or-two cover theorem](../../boundary027/rim/README.md)
gives a contradiction. Otherwise the triple edges form a union
of vertex-disjoint cycles. Fix one such cycle $J$ and orient
it. At each vertex $v$ of $J$ let $P_v$ be the pair of faces
using the straight turn. Call $uv$ a switch if $P_u\ne P_v$.
Both pairs are subsets of the three faces using the edge. At
a switch there is one common face going straight at both ends,
one leaving the pair and one entering it.

Two switches cannot be consecutive. At their common vertex the
two faces using the straight turn would continue differently
at both ends of this turn, contrary to
[forced continuation](../../boundary022/general/README.md).
There is at least one switch, since two distinct faces cannot
both contain the whole cycle $J$. Split the cyclically ordered
vertices into maximal runs of constant pair. Every run therefore
has at least two vertices.

## Clean triples

A clean triple at $v$ consists of three faces, one using each
turn there, such that every pair meets exactly in its common
incident edge and the two endpoints. By the
[five-edge obstruction](../../boundary022/general/FIVE.md),
on any face two centers of clean triples containing that face
cannot occur three steps apart. The two triples need not use
the same auxiliary faces.

At a vertex of $J$, the faces using the double edge always
meet cleanly along it. Indeed their continuations differ at
both ends, and distinct ten-cycles with a common edge have a
connected intersection by girth. On a nonswitch triple edge
both straight faces continue straight at the next vertex and
the remaining face uses the double edge there. Hence either
straight face meets that remaining face cleanly. At a switch,
the remaining face uses the double edge here and continues
straight at the other end. Thus it meets cleanly the straight
face that uses the double edge at the other end.

Consequently, at any vertex of $J$ we can complete both faces
using the double edge to a clean triple. When there is no
incident switch either straight face works. With an incident
switch we choose the straight face that is **not** common to
both pairs across the switch. In particular the only occasion
on which this argument fails to give a clean triple containing
a specified face is at an end of a switch on which the face
goes straight at both ends.

## Following the two faces of a run

At each switch $uv$ in forward order, start tracking the unique
face in $P_v\setminus P_u$. It uses the double edge at $u$,
then $uv$, then goes straight at every vertex of the next run.
Follow it from run to run until it leaves the pair, crossing
the final switch to use the double edge at the following vertex.
It must leave, since the starting switch has a pair not
containing this face. A face belonging to every pair would be
$J$ itself. The count below simply omits it.

If the tracked face goes through just one run, all vertices of
the run and the flanking vertex at each end give clean triples
containing this face. These are at least four consecutive
centers, impossible. If it goes through exactly two runs, then
it passes straight through the switch separating them. The
vertex immediately before that edge's first endpoint and the
vertex immediately after its second endpoint are both clean
centers on the face. Indeed both lie in the two runs since each
has size at least two, and the only other possible switches
there are entry and exit switches. These two centers are three
steps apart, again impossible.

Thus every tracked face goes through at least three runs. There
is one start per run, but each run belongs to at most two of
these traversals. Indeed it has only two straight faces, and
each tracked occurrence of one of them has a unique most
recent entry into the pair. This is a contradiction.

## How often the repetition is needed

Under the same hypotheses and $m(e)\le3$, let $K$ count the
vertices where the opposite turn at a private edge is repeated.
If $G$ has order $n$, then
$$
                           n\le 11026K.
$$
Here is a quantitative version of the preceding argument.

The additional vertex type is $1,2,3$, with a repeated turn
using the double and triple edges. Thus the triple edges now
form cycles and $p=K/2$ paths, with endpoints of this new
type. At each endpoint let $P_v$ denote the pair of faces
using its repeated turn. Keep the same definitions of switch
and run, orienting every path from one end. Write $R$ for
the total number of runs. Interior runs have size at least two
as before. A singleton run must contain a path endpoint, so
the sum of the run sizes is at least $2R-K$.

Mark every path endpoint and every vertex of type $2,3,3$
whose double edge leads to a path endpoint. There are at most
$2K$ marks. At each unmarked vertex on the triple edges the
clean-triple argument works unchanged, since each face on the
double edge uses a different continuation at its far end.
This also holds when a neighboring triple-edge vertex is a
path endpoint. Its repeated pair uses the double edge there,
the other face the private edge, so the same test for different
continuations applies.

Track faces over runs as above. On a path start both faces of
its initial pair, and start one more after each switch. Stop a
traversal on leaving the pair or reaching the end of the path.
On a cycle use just the switch starts as before. There are
$R+p$ traversals with a total of at most $2R$ runs counted
with multiplicity.

Every traversal of only one or two runs has a mark in it or
at the vertex just outside one of its boundary switches.
Otherwise all the clean centers in the preceding contradiction
would still be available. In particular if a traversal reaches
a path endpoint that endpoint already gives the mark.
A vertex can occur within at most two traversals, and can be
just outside at most one more. Indeed it is on at most one
switch, and just one member enters or leaves across that
switch in the specified direction from the vertex to the
other end. Thus at most $6K$ traversals are short. Counting
the remaining ones at length at least three gives
$$
                2R\ge3(R+p)-12K,\qquad R\le21K/2 .
$$

Process the runs in any order. If both faces of a run still
remain, delete one of them. At a run of size $s$ the two faces
share at least $s+1$ edges. Indeed they share the $s-1$
edges inside the run and one more edge at each end, using
the double edge at a path endpoint. The two end edges are
distinct, since the common edges of different ten-cycles form
a path by girth. At most $9-s$ newly uncovered edges result.
Every repeated turn was accounted for by a run, so none
remains. By the [uncovered-edge bound](../../boundary027/rim/count.md)
the remaining family misses at least $n/148$ edges. Hence
$$
               n/148 \le 9R-(2R-K)\le149K/2
$$
as asserted.

## Arbitrary edge multiplicities

There is also a bound without a multiplicity cap. Count by $X$
the vertices incident to at least one edge of multiplicity at
least four. Count by $K$ the vertices of type $1,2,3$ as above,
excluding those in $X$. Then
$$
                        n\le11026K+32856X .
$$
In particular every edge cover, minimal or otherwise, has linearly
many vertices of these two exceptional kinds together.

To see this, leave the faces unchanged and take as the graph for
tracking only the triple edges between vertices of type $2,3,3$
or $1,2,3$. Retain even isolated vertices of these types, counting
each as a one-vertex path. The number $p$ of path components is
at least $K/2$, since every vertex of type $1,2,3$ has degree
at most one. Mark as before and additionally mark every tracked
vertex adjacent in $G$ to any of the $X$ vertices. This gives
at most $2K+3X$ marks and includes all path endpoints. Each
unmarked vertex has the same clean-triple argument available.

Thus at most $3(2K+3X)$ traversals are short. The run count and
the number of edges lost in processing them satisfy
$$
   R\le12K+18X-3p,\qquad
   9R-\sum s\le7R+2p\le149K/2+126X .
$$
Here a run ending at a deleted triple edge still has two faces
using that edge. Even a singleton isolated in the tracking graph
gives a common turn. Hence the bound $9-s$ applies as before.

Only the $X$ vertices can still have repeated turns. At each such
vertex each of the three turns was used at most five times by the
[five-face bound](../../boundary023/README.md#at-most-five-faces-through-a-turn).
Delete faces using still repeated turns until there are none.
Each deletion uncovers at most eight edges and at most twelve
deletions per exceptional vertex suffice. The total number of
uncovered edges is then at most $149K/2+222X$. Applying the
same uncovered-edge bound proves the claim.

## Improved constants from the vertex count

The same procedure gives the stronger bound
$$
                    n\le1596K+3344X.
$$
Each deletion above removes a face using a repeated turn.
There are at most $R$ such deletions in the runs. At any
exceptional vertex the total turn excess is at most eight.
Indeed for maximum edge multiplicity at most five the total
face count there is at most seven by summing edge counts.
At six the [opposite turn bound](../multi/README.md) again
gives at most seven. Above six there is no opposite turn,
and each of the other two turns has count at most five.
Thus at most $8X$ excess units remain after the runs.
Each subsequent deletion removes at least two units, by
[the three-edge observation](../pruning.md). Consequently
at most $R+4X$ deletions suffice in total.

For a full cover, the [vertex count](../pruning.md) bounds
$n$ by 19 times eight times the number of deletions, since the
initial turn excess was at least twice that number. Finally
$R\le12K+18X-3p\le21K/2+18X$, proving the bound.
