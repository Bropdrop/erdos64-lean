# Forcing a cycle from the positions of terminal paths

Checkpoint 007, following [the spanning lemma](CHECKPOINT.md).
Use the same hypothetical H of minimum order n, then minimum size,
among nonempty finite simple graphs with total degree deficit at
most two and no dyadic cycle. Write x,y for its two degree-two
vertices and d for their distance. The order comparison is among
all graphs, including irregular ones. Every ordinary counterexample
would imply the existence of such a minimum. No exterior component,
three-edge cut, upper degree bound, order-64 computation or cycle
factor is assumed.

Let R be **all** simple x,y paths of power-of-two length at least
two. For every edge, at least one path in R avoids it, by applying
[avoid_one](SpanningReturns.lean) with the old set {x,y}. We say
a family of paths oriented from x to y is aligned if every vertex
shared by two occurs at the same index in both. All shortest paths
are aligned since their prefixes are shortest.

## Main results

1. If R has just one length P and is aligned, **P ≥ 16**. Some
   internal vertex lies on every member and has degree four or
   at least six. The distances along a path between consecutive
   such vertices, including the terminals as ends, are nonpowers
   at least three. The first and last distances are at least five.
2. **If d = 8, there is a simple x,y path of power length at least
   16.** Otherwise all paths in R would be shortest of length eight.
   More generally if H is subcubic, a member of R must be strictly
   longer than d. In particular when d is itself a power, this
   member has length at least 2d.
3. If 5 ≤ d ≤ 7 and no member of R reaches 16, H contains a six-cycle
   or two distinct odd cycles of total length at most 16. When d = 7
   it necessarily has the odd pair. Thus an obstruction at d = 7
   requires an odd cycle of length at most seven even when degrees
   are unbounded. The two odd cycles need not be disjoint.

None of these statements by itself closes an arbitrary long
terminal path to a dyadic cycle. In particular the single-length
and alignment conditions in part 1 are substantive hypotheses.

## The cycle construction

Suppose there is a family of length-P paths, aligned, and no
interior layer consisting of a single vertex. From the observed
steps between layers one can assemble two tracks, choosing distinct
vertices in every layer. The paths used to supply the steps may
themselves all intersect.

Here is a direct induction on the number of interior layers. Allow
any coloring of the last layer with at least two colors, and require
the final vertices to have different colors. One layer is immediate.
For the inductive step choose two last steps differing in starting
vertex and end color. Indeed, start with two of different end colors.
If their starting vertices agree, any step from a different starting
vertex works with one of them. Choose one successor for every
penultimate vertex, respecting those two choices. Color the
penultimate layer by the colors of the chosen successors. Induct
and then take those successors. For the original problem give the
last layer distinct colors.

Alignment makes the tracks simple and internally disjoint, including
across different layers. Restore x and y, then follow one track
forward and the other backward. This is a **single simple cycle of
length 2P**. The proof works on each interval between consecutive
singleton layers as well. When P is a power this forces a singleton.
Two consecutive singleton positions one edge apart would force a
common edge. Every internal singleton therefore has at least two
predecessors and two successors, all distinct by alignment.

[Layers.lean](Layers.lean) proves the two-track construction
`OzzyLayers.tracks`, the exact simple cycle `cycle_of_wide`, and
the dyadic conclusion or common high vertex `cycle_or_high`.
Indices in Lean start at zero on the first interior vertex, so
n+1 interior layers correspond to n+2 edges.

## Why an aligned family at length eight forces a cycle

Assume all paths in R have length eight and are aligned. The two
neighbors of x and the two of y are four distinct vertices, since
a common neighbor would give length two. Identify x,y to a vertex
w. This simple graph F has order n−1, all degrees at least three
and degree four at w. Every dyadic cycle in F must pass through
w using one edge from each terminal. Otherwise it would occur in H.
It thus opens to a member of R.

Every internal singleton z has degree at least four in F. Deleting
one edge at w and one at z costs at most two deficit in total,
even if their other ends coincide. Indeed each selected center can
absorb one incidence loss. Minimality still forces a dyadic cycle,
hence a path avoiding both deletions. At a singleton of degree at
least five one can instead delete any two of its incidences, so
both the incoming and outgoing sets there have size at least three.
This excludes degree five.

Positions one and seven vary by one-edge avoidance. If position
two were fixed, the two first edges would give a square. If
position three were fixed at z, prescribe a first neighbor a by
deleting the other edge at x. From a first route through a, also
delete its edge entering z. The two-deletion rule produces another
route through a, with different predecessor at z. This gives a
square between a and z. The same argument works from the right.
A singleton at position four now yields an eight-cycle on the
first four steps by the track argument. With no singleton the
whole family gives a sixteen-cycle.

The Lean theorem **`OzzyLayers.eight`** proves the simple 4-, 8-
or 16-cycle from alignment, adjacency, interior and endpoint
conditions and the two `EndChoice` hypotheses. Each says that
the first neighbor has two choices, and if the third vertex is
fixed one may simultaneously exclude one first and one second
vertex. The deduction of those hypotheses from minimality above
is a written argument. For P = 2 or 4 the general singleton argument
already rules out an aligned single length, since it would require
at least two gaps of length at least three.

[Short gaps](SHORTGAPS.md) gives more restrictions, including the
case of two gaps of unequal lengths and a bounded enumeration of
the four possible patterns on four chosen routes in a six-edge
gap with two choices at each end.

## When the positions disagree

With 5 ≤ d ≤ 7 and no dyadic terminal path reaching 16, every
member of R has length eight. By the preceding argument some vertex
z occurs on two of them at different positions i < j. Combining
the shorter prefix and shorter suffix gives a walk of length
8−(j−i), so j−i ≤ 8−d. Consider the symmetric difference of the
two prefixes as one edge set and that of the two suffixes as
another. Both are nonempty since their constituent paths have
different lengths. Both are even-degree graphs, so decompose each
into edge-disjoint simple cycles. Their sizes are at most i+j and
16−i−j respectively and agree with those bounds modulo two.

For odd j−i each set contains an odd cycle. The cycles are distinct.
Any edge in both differences must be in both original paths, as
the prefix and suffix of each path are edge-disjoint. Hence the
common edges form a subgraph of a simple path. The two odd cycle
lengths sum to at most 16. When d = 7 only this case can occur.

For even j−i the smaller edge set has positive even size at most
eight. If its decomposition has an even cycle it must have length
six by dyadic exclusion. Otherwise at least two odd cycles occur,
of total length at most eight. This proves part 3.

[check_misaligned.py](check_misaligned.py) independently enumerates
all 130,922 partial bijections between the seven interior positions
of two length-eight paths. Of these, 128 are aligned, 115,812 more
fail the terminal-neighbor checks, 10,877 more have squares and
2,289 more have other dyadic cycles. Direct enumeration of simple
cycles verifies both parity conclusions in the remaining 1,816.
The distances in the path unions are 3,4,5,6,7 in respectively
183,492,459,326,356 cases. Extra edges in H could shorten distances.

## Two tests of the hypotheses

[check_layers.py](check_layers.py) enumerates every cycle and every
terminal path in these controls. Both are 2-connected and have
nonadjacent degree-two terminals with four distinct cubic neighbors.
Each individual edge can be avoided by a dyadic terminal path.

* Take two disjoint arms of length three from x to z and two of
  length five from z to y, disjoint except at their ends. Join
  the two neighbors of x to the respective neighbors of y by two
  fresh seven-edge paths. The 27-vertex graph has four shortest
  eight-edge paths through z and no other power-length terminal
  paths. Its simple cycle lengths are 6,10,13,15,17,18,20,24.
  The degree-four vertex z blocks the cycle construction. The
  deficit is 22. Simultaneously deleting the first edge on one
  left arm and the edge at z of the other kills every such path.
* For each power P ≥ 4 take triangles xacx and ybdy and add fresh
  disjoint a,b and c,d paths of lengths P−3 and P−2 respectively.
  Terminal lengths range from P−1 to P+2, with exactly three
  paths of length P. Apart from the triangles, cycles use both
  connectors and have lengths 2P−3, 2P−2 or 2P−1. The graph is
  subcubic of deficit 2P−5. At P = 8 this gives the distance-seven
  control. The code checks P = 4,8,16,32 and the packet 007 bead.

These examples show why one-edge avoidance alone is insufficient.
Neither meets the global deficit bound of two.

## Other cuts and verification

[Mixing](MIXING.md) counts disjoint interiors, different powers and
odd endpoint cycles across arbitrary terminal-free regions. It
proves a second unit of weight for every region of order at most
twice its cut size. In the exceptional single-level case, if the
shortest return between opposite colors has length P, both paths
from its two-hub argument have length at least P after the outside
edges are restored. They are unequal and sum to a power, so their
sum is at least 4P. Consequently the region needs at least 4P−2
vertices. This uses at least three outside vertices.
[Longest paths](LONGEST.md) gives an independent upper-end gap
result, valid even for a spanning longest path. Its second proof
works for any prescribed edge in a 3-connected square-free graph.

Run the repository entry point at the root, then follow the
[standalone Lean setup](DEVINE.md#replay) with the compiled
OrdinaryEG modules on LEAN_PATH. Let d denote this directory.

    python3 scripts/verify_lean.py --fetch-cache
    cd "$d"
    build=$(mktemp -d)
    export LEAN_PATH="$build:$LEAN_PATH"
    lean -o "$build/Layers.olean" Layers.lean
    printf 'import Layers\n#print axioms OzzyLayers.tracks\n#print axioms OzzyLayers.cycle_of_wide\n#print axioms OzzyLayers.cycle_or_high\n#print axioms OzzyLayers.eight\n' | lean --stdin
    python3 -I check_layers.py
    python3 -I check_misaligned.py
    python3 -I check_six_gap.py
    python3 -I check_mixing.py
    python3 -I check_terminal_gap.py

The standard repository build does not include these research
files. The minimum reduction, deductions from the merged graph,
odd-cycle analysis, short-gap enumeration, mixing and longest-path
arguments are outside Lean. The background replay is separate.
See [resumption instructions](CHECKPOINT.md#continuing-the-through-64-replay).
