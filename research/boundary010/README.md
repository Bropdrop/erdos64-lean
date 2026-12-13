# Forcing paths and constructing cycles

Starting point is the [terminal problem](../../docs/TERMINAL_SELECTION.md)
at commit `537b60e`. The full Erdős–Gyárfás conjecture remains open in
this work. The pentagon theorems below are Lean results. The additional
proofs are written arguments. Computations certify specific finite
steps where indicated. No priority claim or external peer review is
implied.

## A terminal path forced without a matching search

Let $B$ be nonempty and finite, with total degree deficit at most one.
If its vertices partition into pentagons, there is a simple cycle of
length $2^k$, $k\ge2$. Thus if $B-r$ contains no such cycle, two
distinct neighbors of $r$ are joined in $B-r$ by a simple path of
length $2^k-2$. The proof permits triangles, high degrees and
disconnected graphs. No smaller graph assumption enters.

In fact just a finite collection of disjoint pentagons suffices if
each corner has a link to another pentagon in the collection, with
one exception where a single link suffices for the entire pentagon.
Thus a dyadic-free graph cannot contain such a collection, even
deep inside a much larger graph.

**Proof guide.** On visiting a pentagon, record the two corners
and the number of vertices used by an internal arc. Coincident
contacts contribute one vertex. Adjacent contacts allow two or five
vertices, and the other distinct contacts allow three or four. In a
ring of disjoint pentagons all these choices are simultaneous, with
no vertex repetition. A path choosing nonadjacent contacts every
third step controls the attainable sums. Powers of two modulo seven
rule out the last gaps in long intervals. Two failed returns to
different earlier blocks force a four-block ring. A double link
can instead force both exits back to the same corner two blocks
earlier. Skipping one block changes which turn is prescribed.
A second longest path then forces an eight-cycle with contributions
$1+2+2+3$. See [the calculation](periodic/IRREGULAR.md) and
[the full multiple-link proof](periodic/BUNDLES.md).

| Lean source | Role |
|---|---|
| [VariableRing](../../Erdos64/VariableRing.lean), [PentagonExpansion](../../Erdos64/PentagonExpansion.lean) | Enumerate distinct vertices, check the last link and obtain a Mathlib simple cycle with the exact sum of the lengths. |
| [ThirdSum](../../Erdos64/ThirdSum.lean), [TraceSuffix](../../Erdos64/TraceSuffix.lean) | Prove the residue calculation and restrict the failed returns. |
| [NoTwo](../../Erdos64/NoTwo.lean), [NearExit](../../Erdos64/NearExit.lean), [FarExit](../../Erdos64/FarExit.lean) | Treat different targets, altered arrivals and forced double links. |
| [PentagonCover](../../Erdos64/PentagonCover.lean) | Take the shortcut, prove the three public conclusions and open the cycle at the root. |
| [Independent statement](../../PentagonChallenge.lean), [configuration](../../pentagon-comparator.json) | Compare the linked collection, spanning partition and terminal path against Mathlib-only statements. |

## When no partition is given

**Forced decomposition.** [Cycles with attached trees](heptagon/ANCHORS.md)
uses the extraction and chain bounds below. Every hypothetical failure
of total degree deficit at most one has a spanning system of disjoint
cycles with attached trees. The cycles have length $O((\log\log n)^2)$,
and mean tree depth is $O(\log\log n)$. At maximum degree three
there is a matching of short paths between a constant fraction of the
corners for all sufficiently large orders. Its lengths are
$O(\log\log\log n)$. The exact tree-distance formula gives a sufficient
test for a simple dyadic lift. The necessary circuit is still missing.

**General sufficient condition.** [Extraction](heptagon/EXTRACTION.md)
forces long cycles and short connections from an upper bound on
the number of edges of small induced subgraphs. It applies to graphs
with unbounded degrees and allows sparse global cuts. The proof
extracts an expanding piece, controls lost neighbors by counting
walks, finds long paths by depth-first search, and uses
[subset sums of arc differences](heptagon/SCATTERED.md) to realize
a power of two. The odd-return case needs a third simple ring built
from both connections. The [expansion-only construction with an
additive local bound](heptagon/EXPANSION.md) explains the earlier
version. The [purely additive bound](heptagon/THRESHOLD.md) would
be impossible at the extraction scales. The revised condition
[holds for typical large cubic graphs](heptagon/NONVACUOUS.md).

Consequently in either terminal case a sufficiently large failure
requires disjoint sets of at most
$O((\log n)^3(\log\log n)^3)$ vertices each, with the explicit
edge excess and boundary or volume requirement in section 5 of
the extraction proof. In case C these sets must cover
$\Omega(n/\log\log n)$ vertices. [Minimal violations](heptagon/CORES.md) force a collection
of induced subdivisions with chain lengths $O(\log\log n)$. A
three-edge subdivision control shows why keeping the exterior edges
matters. The proof has large constants.
It does not supply a small-order bound.

**Simultaneous witnesses.** [Ball exteriors](patch/MATCHINGS.md)
give a choice of one matching and a bit per pair in the two minimum
cases at girth at least ten. Unless at least $2t-3$ of the port
pairs admit both specified lengths, one choice excludes *all*
single-path witnesses at once. Here $t$ is the odd number of ports.
Systems of several disjoint paths on one cycle remain possible.
[Long paths](shell/README.md) and [small separators](switch/CORE.md)
give further necessary conditions. The [one-edge bipartite
case](switch/README.md) has stronger simultaneous conditions.

**Pentagons and overlaps.** In a cubic graph it is enough for
every vertex to lie on some pentagon. The [proof](shell/MIXED.md)
also permits one degree-two vertex. It uses [the local structure
of overlaps](patch/README.md), including the theta formed by two
pentagons sharing a path. See also the [one high vertex in the
triangle-free case](shell/HUB.md), [one uncovered vertex](patch/SINGLETON.md)
with [its parallel links](shell/PARALLEL.md), [an uncovered edge
or triangle](patch/PAIR.md), and [a small exceptional clique with
disjoint pentagons](periodic/SMALL_ROOT.md). In particular a cubic
counterexample has two nonadjacent vertices on no pentagon.

**Without pentagons.** A finite nonempty cubic graph of girth at least
six whose every edge belongs to a hexagon has a dyadic cycle. Use the
[local turn bound](shell/TURNS.md) and [switches on a signed
cycle](shell/STRICT.md). A separate proof covers [bipartite
hexagon factors](hexagon/README.md) at unbounded degrees.
[Two returns](hexagon/TWO_RETURNS.md) force one of five exceptional
ring profiles when the coloring is unavailable. There is also a
[heptagon result](heptagon/README.md) with its own link assumptions.

## Reproduction and limits

Run `python3 evidence/replay_boundary010.py` at the project root.
The eight scripts check local path extensions, internal routes, switches,
and finite length sets. The associated proofs explain the enumeration
and the remaining cases with arbitrarily many vertices. These scripts
do not search all graphs or establish a general terminal theorem.

The next difficulty is an exterior admitting several disjoint-path
witnesses for every choice, with many small regions exceeding the
local edge bound. A positive edge excess may come from a subdivision
with long chains of degree-two vertices. Suppressing the chains loses
length information. The reduction still needs to produce a simple
cycle in the original graph, or the precise terminal path.
