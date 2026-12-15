# Shared witness cycles: exact pair conditions and small controls

15 December 2026. Supplementary local geometry. These explicit graphs are
subcubic and have degree-two vertices; they are not counterexamples to the
minimum-degree-three Erdős–Gyárfás conjecture. No cubic completion is claimed
or required for the controls below.

The existing simultaneous-contraction theorem is recorded in
[docs/CONTRACTION.md](https://github.com/Bropdrop/erdos64-lean/blob/f05e8bc2efb4aac80919dfce88c3563d8c4fb74c/docs/CONTRACTION.md).
It already requires selected chords to be excluded, in addition to the
cycle-length/intersection equation. This note keeps both conditions.

## 1. Exact coverage by one cycle

Let M be a matching and C a simple cycle. Partition M into

- A: matching edges on C;
- B: matching edges joining two vertices of C but not belonging to C;
- Z: all remaining matching edges.

For S subset M, contracting S maps C to a simple cycle of length P>=3 if
and only if

    S intersects B trivially, and P=|C|-|S intersect A|.

Indeed, a selected edge on C identifies two consecutive cycle vertices and
shortens the cycle by one. A selected chord identifies two nonconsecutive
positions and destroys simplicity of this projected cycle. Every other
selected edge identifies at most one cycle vertex with an outside vertex,
or misses the cycle. Because the selected edges form a matching, these are
all possible identifications. The assertion concerns the projection of C;
a quotient can also have other cycles with different lifts.

In a dyadic-cycle-free graph, when this projection is dyadic, its length P
is the power of two immediately below |C|. To see this, at most half the
edges of C can lie in a matching, so P>=|C|/2. Equality would make |C|=2P
dyadic, and P=|C| would make C itself dyadic. Thus P<|C|<2P. If

    r=g(|C|)=|C|-2^floor(log2 |C|),

the exact family of selections served by this cycle is

    {S: S intersects B trivially, |S intersect A|=r}.

Its cardinality is binomial(|A|,r)*2^|Z|, interpreted as zero if r>|A|.
If S is properly contained in T and one cycle serves both, every edge of
T minus S must belong to Z. Adding an edge on the cycle changes the required
intersection count; adding a chord destroys simplicity.

For matching size at most three, only the following cycle lengths can
serve a nonempty selection:

| Target r | Possible cycle lengths | Number of selected cycle edges |
| --- | --- | --- |
| 1 | 2^j+1 | exactly one |
| 2 | 2^j+2 | exactly two |
| 3 | 2^j+3 | exactly three |

Here j>=2. If all selected edges lie on no pentagon, target-one witnesses
have j>=3, because a target-one C5 would contain a selected edge.

For a pair M={e,f}, all nonempty coverage possibilities are therefore:

| Target | Cycle edges A | Selected-chord condition | Selections served |
| --- | --- | --- | --- |
| 1 | {e} | f is not a chord | {e}, {e,f} |
| 1 | {e} | f is a chord | {e} only |
| 1 | {f} | e is not a chord | {f}, {e,f} |
| 1 | {f} | e is a chord | {f} only |
| 1 | {e,f} | automatic | {e}, {f} |
| 2 | {e,f} | automatic | {e,f} only |

In particular, one cycle can serve both singleton obligations but cannot
then serve their pair obligation. Two overlapping cycles can nevertheless
serve all three obligations, as the next two examples show.

## 2. Two edges on a shared six-edge path

Take theta(3,4,6): three internally vertex-disjoint paths between the same
two endpoints, of lengths 3,4,6. Choose two disjoint edges on its six-edge
path. The complete cycle list has lengths

    7,9,10.

The C9 contains both selected edges and serves both singleton contractions,
each producing C8. The C10 also contains both and serves the pair
contraction, again producing C8. These two witness cycles share an entire
six-edge path. Their symmetric difference is the C7 formed by the shorter
two paths. All three subset obligations therefore coexist with no C3, C4,
C5, C8, C16, or indeed any dyadic cycle in the original graph.

The two selected edges can be chosen so that together they form a two-edge
cut. This also demonstrates why a cut-parity observation is not a
contradiction: singleton witnesses can be odd and pair witnesses even,
while both use the same two cut edges.

More generally, if {e,f} is an edge cut, every cycle uses zero or two of
these edges. Singleton witnesses must therefore be cycles of length
2^j+1 using both, and pair witnesses must have length 2^l+2 using both.
They cannot be one cycle. Theta(3,4,6) realizes these exact requirements at
j=l=3 under the stated subcubic hypotheses.

## 3. A pair witness need not use both contracted edges

Take theta(2,7,7). Let e lie on its shared two-edge path and f lie in the
interior of one seven-edge path, disjoint from e. Its complete cycle list
has lengths

    9,9,14.

One C9 contains both e and f and serves both singleton selections. The
other C9 contains e, while both endpoints of f are outside it. That second
C9 therefore serves the pair selection {e,f}, shortening by only one and
producing C8. The two witnesses share the two-edge path containing e.

Thus a requirement that the joint witness traverse every contracted edge
would be incorrect. Edges in Z are selected but do not affect that cycle.

## 4. Three edges and all seven subset obligations

Use four distinct branch vertices x1,y1,x2,y2. Between x1 and y1 place two
internally disjoint paths of lengths 3 and 4. Do the same between x2 and
y2. Join y1 to x2 by a five-edge path, and join x1 to y2 by a six-edge path
R. All introduced path interiors are mutually disjoint.

This graph has 23 vertices and 25 edges. Its only simple cycles are the
two local C7s and the four outer cycles of lengths

    17,18,18,19.

Choose three pairwise disjoint edges of R. Every outer cycle contains all
three matching edges. For any nonempty selection S, choose an outer cycle
of length 16+|S|. Its projection after contraction has length exactly 16.
There are no selected chords. This covers all seven nonempty selections:

- C17 serves all three singleton selections;
- either C18 serves all three pair selections;
- C19 serves the triple selection.

All these witnesses share R. The graph has no C3, C4, C5, C8, or C16, and
has no other dyadic cycle because the displayed list is complete. The C17
and C19 intersect in two disjoint paths, namely R and the five-edge
connector. Their symmetric difference consists of the two C7s. Thus the
intersection of two witness cycles must not silently be assumed connected.

In a subcubic graph, intersections of distinct intersecting simple cycles
are unions of nontrivial paths: each shared vertex has a common incident
edge because four distinct cycle incidences would exceed degree three.
The symmetric difference is a disjoint union of cycles. If the intersection
is one path of length h, that difference is one simple cycle of length
|C|+|D|-2h. If there are several intersection paths, the total length of
the symmetric difference is not by itself the length of one simple cycle.

## 5. Exact reproduction and scope

Run

    python3 -I verify_shared_cycles.py

The standard-library checker constructs the three graphs, enumerates their
complete simple-cycle lists, and checks all three or seven nonempty matching
selections by explicitly projecting cycles into their contracted graphs.
It independently compares those projections with the chord-aware formula
in Section 1. Graph edge lists, matchings, cycles, and coverage are written
to `shared_cycle_controls.json`.

These controls refute a disjoint-witness inference from subcubic degree,
the listed forbidden cycles, and pair/triple subset obligations alone. They
do not refute an argument that uses additional global minimum-degree-three
or counterexample-minimality hypotheses. The positive theta-region theorem
in the parent directory is a separate result with stronger global content.
