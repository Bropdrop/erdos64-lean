# Separating selected outlets from unused outlets

Continue in the [minimum failure](README.md). Let $X$ consist
of all nonroot endpoints of selected triples and $Z$ of the
other ends of unused direct edges at $t$. These two sets are
**disjoint and no direct edge joins them**. We use that the
number of marks is at least five, already implied by the
[seven-triple lower bound](WEIGHTS.md) and the degree sum.

## They cannot intersect

Suppose $txy$ is selected and $tx$ is unselected. Replace
the triple by two direct edges $tx,ty$ and delete the old
unused $tx$. Transfer the selected incidence to the new
$tx$, keeping its turn, and leave $ty$ unused. Demote $x$
to an unmarked vertex since it now has degree three.

For a cut separating remaining marks, use the old mark
partition given by their positions together with $x$.
Expansion of a triple into a two-edge star never decreases
the cost, and the edge deletion loses at most one. The
old bound of six is thus sufficient on every bipartition
with two marks on each side, even for the additional root
condition. On an old singleton cut the singleton must still
be marked and keeps its degree. Actual placement of the
remaining centers cannot lower these bounds. Thus we have
a smaller instance. Its prescribed visit to $x$ lifts via
the old triple center, solving the original problem.
This proves $X\cap Z=\varnothing$.

## A direct edge between the two sets

Suppose $txy$ is selected, $tz$ is unused and $xz$ is
direct, with $x,y,z$ distinct. Expand the triple to direct
edges $tx,ty$. Transfer the prescribed incidence and turn
to $tx$, leaving $ty$ unused. Delete $tz$. At $x$ pair
$tx$ with $xz$, and pair the two remaining incidences with
each other. Replace $x$ by two separate unmarked vertices
of degree two realizing these pairs. Demote $z$ as well
since its degree is now three. All other marks retain their
degrees. We verify all cut conditions in this smaller graph.

An arbitrary cut separating remaining marks fixes the sides
of all old vertices except $x$ and the removed center.
In the intermediate graph with $tx,ty$ and before splitting
$x$, place $x$ on a majority side of its four neighbors,
specifying ties below. In the original graph put the
removed center on a majority side of $t,x,y$. Keep the
positions of all other vertices. Compare the old cut cost
to the new one.

* If $t,z$ are opposite, the two paired paths through the
  split vertices cost at least the contribution of $x$
  before splitting. Indeed $t,x,z$ as a path costs one
  regardless of the position of $x$, which can minimize
  the contribution of the other two links. The deletion of
  $tz$ costs one and the expansion of the triple cannot
  decrease cost. The total loss is at most one.
* If $t,z$ are together the deletion is free. The loss is
  at most two since at most two edges at the majority
  placement of $x$ cross. A loss of two requires both
  remaining neighbors of $x$ opposite $t,z$, giving a tie.

### Ordinary bound of four

Both losses are affordable if both old sides have at least
two marks. If $t,z$ are opposite, any old singleton side
would isolate $t$ or $z$ among the old marks. It cannot
isolate $z$ as the new cut separates remaining marks. The
cost of at least five at $t$ suffices.

Suppose $t,z$ lie together and choose $x$ with them in a
tie. This is a majority placement. The only possible old
singleton is some other mark $w$. If the new cost were
less than four, the old cost would be at most five.
With just $w$ among the marks of its side, each center
on that side already adds at least one to the cost four
from the singleton mark. Thus the only other vertex there
could be one center incident with $w$. At old cost four
there is no center there, and at most one neighbor of $x$
can lie there by direct simplicity. The loss is zero
since a lone opposite neighbor contributes one in the
paired paths too. At old cost five, a loss of two would
put both remaining neighbors of $x$ there. This would
require the direct edge $xw$ and a triple containing both
$x,w$, forbidden by the [nonroot pair restriction](../../boundary050/ports/REDUCTION.md).
The ordinary cut bound follows.

### Additional bound of five at the root

Suppose the new cut has $t$ as the only remaining mark on
its side. If $t,z$ are opposite then the loss is at most
one. When $x$ is with $t$, both old sides have at least
two marks. Otherwise the old singleton $t$ has cost at
least five, and expanding the triple to $tx,ty$ increases
cost by one because $x,y$ are opposite $t$. This offsets
the deletion.

If $t,z$ are together a loss of at most one is affordable.
For the potential loss of two place $x$ opposite $t,z$
in the tie. The old root side now has exactly $t,z$ among
the marks. Their hypergraph cut costs $5+4-2=7$ since
$tz$ is direct and they have no shared triple by the first
part. This suffices for the bound of five.

## Lifting

Minimality now gives a prescribed trail. The selected $tx$
forces the first split vertex to use $xz$ too, so $z$
has been visited. Identify both split vertices back to $x$.
All edges retain their distinct identities and the visits
to $x$ are allowed to be repeated. Replace $tx$ by its path
through the old center, since $ty$ was unused. All prescribed
turns hold and both removed marks were visited. This is a
contradiction, proving the separation.
