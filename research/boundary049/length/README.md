# Actual lengths in a complete bipartite minor

The [previous theorem](../../boundary048/topology/README.md)
forces arbitrarily large $K_{3,t}$ minors in growing sequences of
surviving primitive cubic cores with negligible boundary. We give
a restriction on the lengths in **every** model, including one
extracted from each sufficiently large minor. The proof uses no
degree or connectivity assumption once the following diagram is
present as a subgraph.

## The diagram and the conclusion

Use three disjoint simple paths called rails. Each has $n\ge2$
points in order, one in each column. At column $i$ a new center
is joined to the three points there by paths of lengths
$a_i^1,a_i^2,a_i^3\ge1$. Call these the arms. The arms are
internally disjoint from one another, all centers and the rails.
Between columns $i,i+1$ the three rail segments have lengths
$d_i^1,d_i^2,d_i^3\ge1$. Lengths count edges, including every
subdivision. There can be arbitrary additional graph edges.

**Theorem.** Fix a bound $B$ on all these lengths. Suppose each
column has
$$
 \gcd(a_i^1,a_i^2,a_i^3)
 \ \in\ \{1,2,4,8,\ldots\}\ \cup\
 \{p\text{ odd prime}:2\text{ generates }(\mathbb Z/p)^\times\}.
$$
There is a constant $K_B$ such that if $n>K_B$ and the diagram
contains no simple cycle of length a power of two at least four,
there is a **single odd prime** $p$ from the second set with
both properties below.

* All but at most $K_B$ columns have arm gcd exactly $p$.
* In all but at most $K_B$ gaps **each of the three rail
  lengths is divisible by $p$**.

The number of exceptions is bounded independently of $n$ and
of their positions. In particular when all arms have length at
most five the gcd assumption is automatic, and the prime must
be three or five. If the rail segments too have length at most
five, all except boundedly many of the individual lengths are
**equal to that same prime**. If every column has a unit arm,
a sufficiently long diagram must already contain a dyadic cycle.
So must any sufficiently long diagram in which the lengths
are bounded by $B$, the gcd hypothesis holds, and each eligible
prime fails to divide a positive fraction of the individual
lengths.

**Ambient degree consequence.** If the arms have length at
most five and the rail segments have any fixed bound, a dyadic-free finite
simple 3-connected cubic graph containing the diagram must have
$$
                 \Omega(n^2\log\log\log n)
$$
vertices. No assumption on the placement of additional edges
is needed. The [ear argument](EARS.md) tests even distant
pairs of contacts simultaneously. [Disjoint external balls](VOLUME.md)
then give the volume bound for lengths through five. The
[variable-length argument](VARIABLE.md) handles arbitrary
bounded gaps and some larger arm lengths.
[The infinite version](INFINITE.md) prohibits these ordered
contacts on rays altogether in any 3-connected cubic
dyadic-free graph. A [stronger fan argument](ALL.md) on rays
allows **arbitrary bounded arms and gaps** and forces
**every sufficiently large even cycle length**.

The arithmetic proof has three parts.

1. [The cost identity and interval lemma](COSTS.md) give actual
   simple cycles at every sufficiently central cost in a prescribed
   residue class, using independent four-column changes.
2. [The exceptional gaps](RIGIDITY.md) are bounded in number.
   The proof places a power across a short interval containing
   many incompatible divisibilities. It then controls the
   cumulative residues throughout each remaining run.
3. [The same proof](RIGIDITY.md#one-prime-for-the-whole-diagram)
   rules out two different primes on unbounded runs.

In particular this proves an inverse statement for nonunit arms
in the [three-rail construction](../../boundary041/corridor/SWITCH.md).
No step requires counting a walk with self-intersections as a cycle.

## Extracting the diagram

Let the original graph be subcubic and let a $K_{3,t}$ minor
be specified by disjoint connected branch sets. Choose one edge
for each required adjacency. Within each large-side branch set
join its three chosen contact points by a minimal tree. Use the
median as the center $y_j$ of that set, allowing a repeated
contact point as median. The three paths from the median to the
contact points are disjoint except at the median. Continue by
the three chosen edges to the three small-side branch sets.
For each of these small-side sets separately take a minimal
tree joining the points thus obtained and attach the paths
from all $y_j$ going to it. This gives three subcubic trees,
each having precisely the same $t$ leaves $y_j$ for $t\ge3$,
and otherwise disjoint. A multiple contact inside the small-side
set still respects the degree bound in the original graph.

Root all three at the same one extra leaf $y_0$ and order the
other labels arbitrarily. In any increasing triple there is a
unique outlier in each rooted tree. At the last common ancestor
of the triple, two leaves proceed in one direction and one in
the other. Color each triple by the three outlier positions,
using at most $27$ colors. For $t\ge1+R_3(n+2;27)$ the finite
Ramsey theorem gives a homogeneous set of $n+2$ leaves. The
notation here is the monochromatic set threshold for colorings
of triples by $27$ colors.

In any of the three trees the common outlier position cannot
be the middle. In four ordered labels $a<b<c<d$ the triples
$abc,abd$ would put $a,c,d$ together below a split separating
$b$, contradicting the outlier $c$ in $bcd$. If the outlier is
always first, take the path from $y_0$ to the last homogeneous
leaf. Each earlier leaf attaches by its unique arm to this path,
and the attachment points are strictly increasing by applying
the triple test with the last leaf. The arms are disjoint since
their first meetings with the path are distinct. If the outlier
is always last use the path to the first leaf and reverse its
orientation. Discard the two extreme labels and trim the three
paths to their retained attachment points. They now avoid all
common leaves and give the three disjoint rails. The arms at
the remaining $n$ leaves give the required diagram with their
actual lengths.

Equivalently one may start directly with recurrent disjoint
tripods on three rays in the order of their contacts. Finite
segments obey the same theorem. For an infinite diagram
satisfying the hypotheses, an infinite subsequence of finite
prefixes has the same exceptional prime since there are
finitely many choices. Thus outside a finite prefix **all**
remaining lengths are divisible by that prime.

## What the assumptions do and do not give

A common odd divisor really does obstruct all simple dyadic
cycles in this subgraph. For instance subdivide every edge of
the unit diagram into three edges. Every cycle has length a
multiple of three by suppressing the degree-two vertices.
Even changing just one of those lengths from three to two
still forbids dyadic cycles. In the unit diagram color the
rail vertices by the parity of their column and the centers
by the opposite parity. Its cycles are even. Those using the
changed edge become odd after the replacement, and the other
ones still have length divisible by three.

The gcd restriction also matters. Take every arm of length six
and the three rail lengths in each gap all equal, alternating
one and five in successive gaps. A simple cycle crosses each
occupied gap twice, since there are only three edges in that
cut after suppression and a cycle uses an even number. Every
traversed center contributes twelve edges. Consequently cycle
lengths are congruent to $0,2$ or $10$ modulo twelve, from
twice a consecutive sum of the alternating numbers. None of
these residues is possible for $2^k$ with $k\ge2$. The only
prime dividing all arms is three among the odd primes, and
it divides no rail length.

These controls are subdivided diagrams with degree-two vertices.
They do not give primitive cubic counterexamples. The extraction
proves existence of the ordered diagram, with no bound on how
far successive contacts are. To use the theorem unconditionally
one would still need to control those distances and exclude
the divisibility patterns using additional edges of the ambient
graph.
