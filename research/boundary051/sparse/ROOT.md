# A corrected rooted terminal theorem

Work with finite loopless multigraphs and at least two marks.
A prescribed root $t$ has degree four or five. Unmarked
vertices have degree at most three. Every cut separating marks
has at least four edges. Call a pair of root incidences accessible
if two edge-disjoint paths starting with those edges reach other
marks, with no return to $t$. The paths may end at the same
mark. Stop on first reaching another mark. Their interiors are
disjoint by the degree bound.

**Correction to packet 050.** In the original
[degree-five enlargement](../../boundary050/ports/REDUCTION.md)
the cut condition alone was insufficient. Join two marks by four
edges and put a pendant edge at the root. Any prescription including
the pendant edge fails. A cut with only $t$ among the marks on one
side may have size four even though $t$ has degree five. The
degree-four root test and its previous certificates are unaffected.

**Theorem.** Suppose every pair of root incidences is accessible.
Up to the [certified number of marks](../cert/README.md), prescribe
any two or four incidences at $t$ and any pairing of them. There
is one closed trail visiting every mark and using precisely the
prescribed incidences at $t$ with those turns. Nonroot marked
degrees can be arbitrary. In the applications they are at most
five so the trail visits each at most twice.

Pair accessibility is necessary for this conclusion for **all**
prescriptions. A closed trail for just two incidences, followed
from each end up to the first other mark, supplies the paths.

This is a computer-assisted theorem. The reduction below works
for any bound on the number of marks. The finite step uses no
bound on the number of unmarked vertices.

## First use the full root cut condition

Require for now that each cut with $t$ as the **only mark** on
one side cost at least $d(t)$. At degree four this is automatic.
With just two marks the required disjoint paths exist by Menger
for all $d(t)$ incidences at once. Use the desired paths and
choose transitions at the other mark to obtain one circuit.

Minimize a counterexample first by mark count, then by total
excess $\sum_{v\ne t,\,v\ {\rm marked}}(d(v)-4)$, then vertex
count and then edge count. The following details justify using
the [six-edge reduction](../../boundary050/ports/REDUCTION.md)
under the corrected hypothesis.

* Suppress unmarked degree-two vertices, delete unmarked vertices
  of smaller degree and discard loops. Minimum cut sizes for fixed
  divisions of the marks are unchanged by majority placement, so
  no root incidence is lost.
* Split on a size-four cut separating marks with at least two
  vertices on each side. Solve the side of the root first,
  contracting the opposite side to one new mark of degree four.
  Its used incidences and the outside segments prescribe the
  turns for the second problem. Each problem has at most the
  original mark count, and the new root in the second has degree
  four. The first preserves the full root cut bound by lifting.
  Total nonroot excess cannot increase. Substitute the actual
  segments to get one trail, allowing segment reversals.
* At a degree-five root also split on any tight five-edge cut
  isolating just the root among the marks, if that side contains
  another vertex. On this side contract the rest to one mark.
  Five disjoint paths realize every prescription as above. Solve
  the remaining side with the first side contracted to a new
  root of degree five. Its full root cut condition holds by
  lifting, and the vertex count decreases at unchanged excess.
  This step matters before deleting edges.
* Now an edge between unmarked vertices can be deleted. Every
  relevant tight four-cut crossing it would have allowed a
  split. A tight five-cut for the root crossing it would also
  have allowed the preceding split. Thus the remaining unmarked
  vertices form independent cubic stars. A center with two
  neighbors the same mark can be replaced by a direct edge
  between its distinct neighbors, or removed for only one
  neighbor. Majority placement preserves the required cuts,
  and all solutions lift. Repetition at $t$ would violate
  its full root cut bound.
* Represent the remaining stars by triples on distinct marks.
  If a nonroot mark $v$ has degree above four, shorten any
  incident triple to the pair of other members. If there are
  only direct edges there, replace $vx,vy$ with $x\ne y$ by
  the triple $vxy$. If the only neighbor is $x$, delete one
  copy of $vx$. In the last case $x$ cannot be $t$ for more
  than two marks, by the cut of $\{x,v\}$ and $d(t)\le5$.
  Also $d(x)\ge d(v)+4$ then. In every case nonroot excess
  decreases. A cut loses at most one, every nonsingleton
  division of marks cost at least five, and the singleton
  root cut in the hypergraph retains its full cost. Incidences
  at $t$ keep their correspondence. Lift a new passage $x,y$
  through the two old edges at $v$, and a new passage ending
  at $v$ through the corresponding old edge. A shortened edge
  uses the old center. This preserves the trail and can add
  an extra visit to $v$.

We now have precisely the input to packet 050 with other marked
degrees four. The minimum cost for a fixed division of marks is the number
of crossing pairs and triples,
placing each star center with its majority. In the five-cut
reduction the new root of degree five has full singleton cost
in the projected hypergraph. The changes to the side of the
old root leave its singleton cost unchanged. This also holds for
the shared-triple reduction. Shortening an unselected root triple
at degree five reduces the root to degree four. These operations
thus apply with the stated full root condition. They give the
[certified reduced cases](../cert/README.md).

## Replacing the full cut condition by accessibility

It remains to handle a degree-five root with some four-cut
isolating it among the marks. Contract the opposite side to a
mark $u$ of degree four. Any pair of root incidences is still
accessible, by stopping the paths upon crossing the cut.
We only need to solve this two-mark instance. On the other side
contract the first side to a degree-four root and use the theorem
just proved with the turns supplied by the first solution. Mark
count has not increased.

With two prescribed incidences use accessibility directly.
With four, find four edge-disjoint $t$–$u$ paths by Menger.
One prescribed pair $B$ has both its incidences among the
four starts, and the other pair $A$ has at least one. Keep the
two paths for $B$.

Send the two $A$ starts to $u$ or to the **first hit** on the
interior of either kept path. The two routes must be disjoint
except at $t,u$. They exist by stopping the accessibility paths
for $A$. Moreover we may require at least one arrival at $u$.
Indeed start with the original path for a start of $A$ reaching
$u$. Augment this unit flow to value two. Use vertex capacity
one away from $t,u$, allow only the two specified start edges,
make the kept interiors absorbing with capacity one per site
and give $u$ capacity two to a common sink. Disallow incoming
edges at $t$ and further travel from $u$. The initial arc
from $u$ to the sink retains its unit since a simple augmenting
path does not leave the sink. Remove circulations. Parallel
edges, including direct ones to $u$, are distinguished.

If both reach $u$, there are four disjoint routes and we can
pair at $u$ differently from the root. Otherwise join the
route hitting a kept path to the initial portion of that
path back to $t$. Discard its unused suffix. The other two
routes join through $u$. These two connections both run from
an $A$ incidence to a $B$ incidence, so together with the
prescribed turns they form one closed trail visiting $u$.
This finishes the repair.
