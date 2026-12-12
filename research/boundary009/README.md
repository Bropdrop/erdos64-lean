# From a smaller graph to a forbidden terminal path

The [joint selection test](../boundary008/README.md) is necessary.
Its controls show that coverage and the terminal degree pattern can
coexist. This packet proves a structural implication in a specified
class. It uses the actual graph left by deleting the root. There is no
assumption that counting witnesses alone can rule out the class.

## The terminal theorem

Write $D(B)=\sum_v\max(0,3-\deg_B v)$ and let a dyadic cycle mean a
simple cycle of length $2^k$ with $k\ge2$. Suppose that

* $B$ is a finite nonempty simple graph with $D(B)\le1$ and every
  nonempty smaller simple graph of deficit at most one has a dyadic
  cycle,
* $r$ is a vertex for which $K=B-r$ has no dyadic cycle,
* the vertices of $B$ can be partitioned into singletons and triangles,
  with at least one triangle.

Mark a vertex if it has neighbors in **two distinct classes other than
its own**. Suppose no edge between different classes has both ends
marked. Then $K$ contains a **simple path of length $2^k-2$ between
two distinct neighbors of $r$**.

This is [`Erdos64.triangle_terminal_path`](../../Erdos64/TriangleReduction.lean).
The [independent comparison](../../TransferChallenge.lean) includes all
the local conditions. In the [exact terminal formulation](../../docs/TERMINAL_SELECTION.md),
the smaller-order hypothesis is supplied by the choice of a minimum,
and the neighbors of $r$ are precisely the terminals. Thus the
configuration contradicts minimality in both cases, even if every
admissible selection has a witness. There is no degree upper bound.

For example, in a minimum failure all vertices of degree at least four
are independent, since an edge joining two of them could be deleted.
A vertex on a chosen triangle needs degree at least four to be marked.
Consequently **a vertex partition entirely into triangles is impossible
in either minimum case**, regardless of the maximum degree. More
generally it suffices that the vertices left outside disjoint triangles
be independent with no edges to high vertices of the triangles.

## Proof

Contract each class, with one quotient edge between adjacent classes.
If $B$ has a 4-cycle, it already works. Otherwise two external edges
cannot join the same two classes. With four distinct endpoints the
internal clique edges would complete a square. With a common endpoint
on one side, the third triangle corner on the other side would complete
one. The quotient does not acquire extra deficit. For a class of size
$m\le3$, the number of external incidences plus the sum of the original
deficits there is at least $m(4-m)\ge3$. The incidences give distinct
neighbors, proving the [degree estimate](../../Erdos64/TriangleDegree.lean).
This smaller quotient therefore has a simple dyadic cycle.

On any simple quotient cycle of length $n$, call a visit short if the
two external links use the same original vertex. Such a vertex is
marked. No two short visits are consecutive, including at the return.
Use one original vertex at a short visit. At the **next** visit take
the two-edge detour through the third triangle corner, using three
vertices. At all other visits take the direct edge between different
corners, using two vertices. The total is exactly $2n$. No vertex can
repeat before closure, since the classes are disjoint and each is
visited once with distinct local vertices. This is the
[detour expansion](../../Erdos64/DetourExpansion.lean).

The resulting dyadic cycle in $B$ must contain $r$. Rotate it to
start there, remove the two incident steps and take the remaining
path in the induced graph $K$. [Terminal opening](../../Erdos64/TerminalOpening.lean)
proves this using Mathlib's `IsCycle` and `IsPath`. In particular a
cycle containing the root only once cannot open to a repeated vertex
or to equal terminal endpoints.

## Other structural exclusions

These applications and extensions are **written proofs**.

* [Overlapping triangles](CLUSTERS.md) allow arbitrarily many triangles
  sharing a vertex when distinct high vertices have distance at least
  four. The degree-four case with two triangles per high vertex also
  works under just independence of high vertices. The general
  [turn-dependent transfer](../../Erdos64/TurnExpansion.lean) proves
  exact doubling for its local port rule.
* [Triangles plus simultaneous contractions](global/README.md)
  force a signed edge count on an actual cycle after every permitted
  deletion. In the cubic case **at least seven vertices must be
  outside all triangles**, inducing at least five edges. This uses
  the absence of C4 and C8 and separate five- and six-vertex analyses.
* [Blocked terminals](blocked/README.md) exclude four high-degree
  configurations at the seven-vertex obstruction and force path
  intersections when a port is retained.
* [Power paths](blocks/README.md) must admit different turns at both
  ends. In case C, at every root, at least [half](blocks/HALF.md) of the vertices
  at distance at least three admit a power-length path from the root
  longer than the girth. The two-terminal case allows high-degree
  vertices and additional changes to their incident edges.
* [Hexagon exteriors](hexagon/README.md) exclude certain color patterns.
  With a bipartite six-port exterior in the stated girth-six cubic case,
  all fifteen matchings together force at least eight systems of two
  disjoint paths on at least five endpoint sets.

## What remains

In a minimum failure every proper partition of the specified kind
must have an edge joining two marked vertices in different classes.
This still permits a triangle-free graph, where no such partition
exists. It also permits many consecutive short visits in graphs with
triangles. A sufficient next step is to force a smaller eligible
quotient with a dyadic cycle having at least as many visits with two
distinct triangle contacts as short visits. The compensation argument
then works by choosing an arbitrary distinct long visit for each loss.
In a graph without triangles a different source of detours, or a
different contradiction, is needed. This packet does not prove
Erdős 64 or supply a counterexample.
