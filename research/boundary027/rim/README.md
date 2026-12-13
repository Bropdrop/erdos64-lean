# A ten-cycle edge cover with multiplicity one or two

**Theorem.** Let $G$ be a nonempty finite simple cubic graph
of girth ten. Suppose one can select distinct ten-cycles so
that every edge is in **one or two** of them. Then $G$ contains
a simple cycle of power-of-two length at least four.

The selected cycles, called faces, need not be all the ten-cycles
of $G$. No matching, girth of the intersection graph, connectivity,
or order bound is imposed. The proof combines a local finite
exclusion with [the three-contact theorem](../README.md).

## Reduction to three faces meeting at a vertex

Two faces sharing a vertex share an edge by cubicity. Their
intersection is connected. Indeed, given a common edge, any
common vertex is within four along the first face of one end
of the edge. Its shortest route to that end on the other face
has length at most five and must agree, since different simple
paths of total length below ten would violate girth.
The intersection of distinct faces is therefore a path.
If it contained two consecutive edges then the third edge at
the middle vertex would have to be covered. That face would use
one of the path edges as well, making its multiplicity at least
three. So the intersection is exactly one edge and its endpoints.

At each vertex there are two or three faces. They use different
pairs of incident edges. If there are just two at every vertex,
they have exactly one common incident edge there. The edges
used twice form a perfect matching, so along every face they
alternate with the edges used once. The three-contact theorem
applies with five shared edges.

Suppose instead that three faces meet at $v$. Their union is a
24-cycle with three spokes from $v$ to equally spaced vertices
of that cycle. Indeed each pair meets along a different incident
edge, leaving three paths of length eight with no additional
intersections. We prove the following local assertion by the
[finite check](check.py).

**Rim lemma.** These three faces and the selected faces that
meet their union already force a 16- or 32-cycle.

## What must be covered

Number the rim vertices $0,\ldots,23$ in cyclic order. Spokes
end at $0,8,16$. Call the edge from $i$ to $i+1$ edge $i$,
with indices modulo 24.

An additional face cannot use a spoke, since both copies are
accounted for. Its intersections with the three initial faces
are determined by the rim edges it shares, at most one per
eight-edge segment. At a spoke end it must use both incident
rim edges or neither. If it shares just one edge with the
whole rim, replace that edge by the other nine edges of the
additional face, producing a simple 32-cycle. There are no
other intersection vertices by the intersection property.
Thus in a failure any face meeting the three has two or three
rim edges. Each rim edge belongs to at most one additional face.

At each of the 21 rim vertices $j$ other than the spoke ends
there is a third edge that the three faces do not cover. A
face covering it must use edge $j-1$ or $j$. Thus each of these
21 requests must be met. When two different additional faces
use the two incident rim edges they have a **forced** common
edge, the third edge leaving the rim at $j$.

## Why the finite check is exhaustive

1. Enumerate one rim edge or none on each eight-edge segment,
   retaining two or three total and respecting the spoke ends.
   Group consecutive edges into runs. A run has length one or
   two. Choose the traversal starting with the first run in
   its forward direction and try every permutation of the
   remaining runs and either direction on each. In particular,
   for three runs both possible orders must be tried. Fixing the
   first direction while also fixing the other runs' order would
   miss six surviving three-run patterns.
2. Insert all positive gap lengths completing ten. These gaps
   expand to paths with fresh interiors, because the marked
   rim edges account for every intersection vertex. To test a
   new gap, search the previously built weighted graph for a
   simple path between its ends giving total length less than
   ten, 16 or 32 with the gap. Any such path rules out this
   placement. Positive weights permit stopping above 32.
   The initial rim with spokes has girth ten and no forbidden
   length. Each newly excluded cycle uses a last inserted gap.
   The test yields 3 placements with a two-edge run, 168 with
   two separate runs, and 6 with three separate runs.
3. Different placements sharing a rim edge cannot coexist.
   For placements using consecutive edges at $j$ the forced
   common edge determines their entire intersection. Split
   the two gap paths leaving $j$ after their first edge. If
   one length is one then both must be one and have the same
   rim endpoint. Otherwise use a fresh common neighbor numbered
   25, with 24 the hub. The remaining path interiors from
   the two placements must be disjoint. No other common rim
   vertex is allowed. Run the weighted graph test again.
   This accounts for all identifications in a genuine pair,
   even when the common edge has both ends on the rim.
   Nonconsecutive placements with disjoint rim edges are always
   allowed together in this test. Ignoring further conflicts
   can only enlarge the candidate set.
4. Search for a pairwise compatible set covering the 21
   requests. Choose a remaining request with fewest allowed
   candidates. Branch on the first of those present in a
   putative cover, excluding earlier options, keeping only
   compatible placements and deleting the requests just met.
   The branch following any genuine cover therefore remains
   available until every request has been met. No branch
   reaches that state. The numbers of calls at depths zero
   through seven are $1,6,9,18,64,145,166,56$.

This proves the rim lemma and completes the theorem. The code
also verifies a control. If the girth cutoff is weakened to nine,
six placements pass the relaxed pair tests and cover all requests.
They are printed by the checker. This only shows a limitation
of those local tests. It does not establish their simultaneous
realizability or give a counterexample.

Run `python3 research/boundary027/rim/check.py` to reproduce
the computation.
