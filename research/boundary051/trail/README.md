# The root of a minimal obstruction

Use the [enlarged terminal assertion](../../boundary050/ports/REDUCTION.md)
with the following root cut convention, denoting it by $R$.
Its input is a loopless multigraph with at least two marks.
A distinguished mark $t$ has degree four or five. Every
other mark has degree four and every unmarked vertex has
degree at most three. Each cut separating two marks has at
least four edges. Every cut with $t$ as the only mark on
one side must cost at least its full degree, including when
that degree is five. Prescribe two or four incidences at $t$
and a matching on these incidences. We seek a single closed
trail visiting all marks using exactly those incidences at
$t$ with the prescribed turns.

**Theorem.** Suppose $R$ fails and minimize the number of
marks, then the order, then the number of edges. In the
reduced hypergraph of pairs and triples the following all
hold.

* The root has degree **five**.
* Every unselected incidence at $t$ is direct. Every
  **selected** incidence at $t$ belongs to a triple.
* Form a graph on the other marks by replacing each selected
  triple $txy$ by $xy$. This graph is a forest, even when
  parallel pairs count as cycles of length two.

Further arguments give [at least seven triples](WEIGHTS.md),
[at least five triples avoiding the root](THREE.md) and
[no direct adjacency between endpoints of selected and
unused incidences](DISTANCE.md). Together these imply
[the full protected assertion through seven marks](SEVEN.md).

[Two consecutive direct links](TWO.md) between those endpoint
sets force a leaf of the selected forest and three tight six-cuts.

These restrictions concern a minimum counterexample to the
enlargement. The unrestricted assertion for degree-four
roots remains open. In reducing a smaller problem the root
degree may increase. The [more general root reduction](../sparse/ROOT.md)
allows other marked degrees by minimizing the excess over
four before the order.

We use the [previous reduction](../../boundary050/ports/REDUCTION.md).
There are at least four marks. Direct edges between marks
are simple. Unmarked vertices are independent cubic centers
each incident to three distinct marks, so we record each
as a triple. Every bipartition with at least two marks per
side costs at least **six hyperedges**. Placing each center
with a majority of its neighbors realizes the hypergraph cut
in the graph, and all other placements cost at least as much.
In particular the same lower bound holds in the graph.
At degree five any unselected triple at $t$ was already
excluded by shortening it.

The additional root cut condition matters before reduction.
Without it the degree-five assertion on arbitrary
multigraphs as phrased in packet 050 is false. Take four
parallel links between two marks and attach one pendant
unmarked site at the root. All cuts separating the marks
cost at least four, but prescribing the pendant edge is
impossible. The degree-four problem already has the needed
condition.

For clarity on using the previous proof, suppression and
cut contraction preserve the root condition by lifting.
Before deleting an edge between nonmarks, handle any
five-edge cut isolating a degree-five root among the marks.
If its root side has additional vertices, take five edge-disjoint
paths from $t$ to the opposite side contracted to one vertex,
by Menger. The internal vertices are nonmarks, so the paths
are internally disjoint. Replace that root side by one
degree-five root, transferring the prescription by these
paths. The root condition still holds since every cut
isolating that new root lifts to one isolating $t$. When
the opposite side has a single vertex its degree four could
not support a cut of size five. Thus a nonmark edge can
indeed be deleted at the relevant minimal stage.

For the previous split on a five-edge cut separating two
marks from at least two others, a cut isolating the new root
on the second side lifts to one separating those original
mark sets, costing at least five at that stage. The operations
decreasing a nonroot degree at the other contraction, or
replacing a square, leave ordinary edges and stars on distinct
members. A retained root of degree five therefore has every
cut isolating it of size at least five by majority placement.

## Splitting a compulsory mark

Suppose a selected incidence at $t$ is a direct edge $tx$.
Split $x$ into two **unmarked** vertices joined by an edge,
distributing the four former incidences in two pairs, in
any way. This decreases the number of marks by one. We
keep the same prescription on the incidences at $t$.

We verify the mark cut condition. Any cut separating
remaining marks that keeps both copies together lifts to
an old cut of equal size. If it separates them, place $x$
in the original graph on the side of a majority of its four
neighbors, counting a tie either way. This contributes at
most two crossing edges compared with at least one arising
from the split, the new joining edge. A failure is therefore
possible only if the old cut has exactly four edges and
the new one exactly three.

For a violation of the additional root condition the old
root has degree five. An old cut with $x$ on the root side
costs at least six, since there are at least two remaining
nonroot marks on the other side. Thus a violation could
only come from an old cost five, with $t$ the sole mark
on its side, dropping to four.

For either violation the placement of $x$ must be a tie,
with exactly two neighbors on each side. But the old cut
isolates one mark among the marks. That mark cannot be
$x$ since the cut separated two remaining marks. The sole
mark on its side is **alone on that side in the graph**.
Indeed the singleton mark already costs its full degree,
and putting any unmarked center with it instead of on the majority side
strictly increases cost.
There are no other unmarked vertices. The isolated mark
can thus account for at most one neighbor of $x$ by direct
simplicity, a contradiction to the tie.

Apply minimality. Contract the new joining edge, dropping
it from the resulting trail if used. All other edges retain
their distinct identities, and the prescribed turns are
unchanged. The restored mark $x$ is visited because $tx$
had to be used. This proves that no selected direct edge
is possible.

## Increasing the root degree

If $t$ has degree four, take a selected triple $txy$.
Replace its star by two direct edges $tx,ty$. No cut of the
marks decreases, since the two edges together connect the
three original members. Degrees at the other marks are
unchanged, and $t$ now has degree five. Prescribe $tx$ in
place of the selected incidence, with the same turn. Leave
$ty$ unused. This reduces the number of vertices, so the new
instance still has root cut minimum five by majority
placement, and has a solution by minimality. Lift $tx$ through the
old center. Since the other edge was unused, this gives the
required trail, a contradiction.

## Orienting selected triples

Suppose the graph on the other endpoints of the selected
triples has a cycle of length $h$, where $2\le h\le4$.
Choose a shortest such cycle and orient it consistently. Replace each triple on that
cycle by one direct edge from $t$ to the head of its oriented
edge. These new edges inherit the selected incidences and
their turns. Every mark on the cycle loses exactly one degree
and becomes an unmarked vertex of degree three.

If at least two marks remain, the cut bound persists. To
check a cut of the new graph separating marks, consider
the bipartition of all the old marks at their current
vertices, including the newly unmarked ones. In this
bipartition the replacements can lose only those crossing
triples whose head lies with $t$ and whose tail lies on the
opposite side. Their number is at most $\lfloor h/2\rfloor$
by the cyclic orientation. This loss of at most two is
affordable on any cut with two original marks per side. If
one side has a single old mark, that mark must still be
marked, and its boundary in the projected hypergraph is
unchanged. Actual cuts cost at least the projected bound.

In fact at least two **nonroot** marks remain. No cycle
vertex can be a direct neighbor of $t$, as their pair
would have cost at most $5+4-2-2=5$ from the direct link
and two shared triples. Hence all unused direct links lead
outside the cycle, to distinct vertices. Only the case of
four selected triples with just one noncycle nonroot mark
$v$ needs checking. Then $tv$ is direct.

* For $h=2$ both remaining selected triples would have to
  involve $v$. The cycle pair already lies in two triples,
  and a third would violate its cut bound. Two triples
  through $v$ contradict the bound on $t,v$.
* For $h=3$ the fourth triple uses $v$ and one cycle mark
  $x$, since parallel pairs were excluded by shortest choice.
  Now $x$ shares a triple with every other nonroot mark,
  always with third member $t$. No direct edge to any of
  them is allowed, nor any triple through $x$ avoiding $t$,
  by the two-nonroot-mark restriction of packet 050. Yet
  $x$ requires one more incidence.
* For $h=4$ each cycle mark still needs two incidences.
  Consecutive marks cannot occur together again off $t$ by
  the same restriction. For each opposite pair, either use
  their direct edge and two direct links to $v$, or use
  two copies of their triple with $v$. Indeed without a
  common edge or triple each would require two parallel
  links to $v$. With a triple through $v$ no direct link to
  $v$ is possible. Either way $v$ needs two incidences per
  opposite pair besides $tv$, impossible.

It remains to check the additional root condition after
demotion. If no cycle mark lies with $t$, the root
incidences retain their cut cost of five. Otherwise the old
bipartition had at least two marks per side. A loss of one
is affordable. A loss of two is possible only when $h=4$
and the root side contains two opposite cycle marks. Their
cut together with $t$ cost at least seven. Indeed sum their
degrees $5+4+4$, subtract one per selected triple for the
repeated incidence in this set, and subtract at most two
more for common nonroot links or triples of the opposite
pair. This proves the required bound of five in all cases.

By minimality there is a trail with the new prescription.
All demoted marks are visited, since each is the head of
a selected edge. Restore each edge through its own original
center. The resulting trail solves the original instance,
a contradiction.
