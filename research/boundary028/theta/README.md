# Five-edge contacts and compatible replacements

Let $G$ be a simple cubic graph of girth ten in which every edge
lies on a ten-cycle. Assume there are no simple cycles of lengths
16 or 32. Count **all** simple ten-cycles as unoriented edge sets,
and write $m(e)$ for the number through edge $e$.

Consider a theta $T$ with three internally disjoint paths of
length five between the same two vertices. Call the paths rails.
There are three ten-cycles in $T$. Such a theta arises whenever
two ten-cycles meet in a path of length five. Call a rail edge
marked if some other ten-cycle meets $T$ in just this edge and
its ends. Its complementary path of length nine allows a length
increase of eight wherever that path has free interior. Let $a$
count the marked edges and $h$ count the edges of $T$ with
$m(e)\ge4$.

## Conclusions

1. At least two different rails have marks, and $a+h\ge6$.
   If $h\le4$, all three rails have marks.
2. Suppose $m(e)\le3$ on $T$. Number the vertices of each rail
   from 0 to 5, with the common ends numbered 0 and 5. Every
   exterior ten-cycle meeting $T$ does so in just one edge
   and its ends. On each rail the edges $12$ and $34$ are marked,
   each by a unique exterior ten-cycle. There may also be a
   mark on $23$. Every other theta with the same rail lengths
   is vertex-disjoint from $T$.
3. Among the six forced nine-edge paths in (2), **at most one
   pair intersects**, and such a pair uses different rails.
   In fact this holds whenever the six replacements exist,
   with no multiplicity cap, for any choice of one per edge.
   Thus one can replace five edges simultaneously on the theta
   and still have three internally disjoint rails. Each rail admits lengths 5, 13 and 21. On a ten-cycle
   of two rails there are at least three independent increases
   of eight, and on at least two of the three ten-cycles there
   are four. When using these paths in a larger cycle one must
   separately ensure that the rest of the cycle avoids their
   interiors.

The finite checks in (1) and (3) are reproduced by
`python3 research/boundary028/theta/check.py`. The proof of
(2) is direct. For all three results it suffices that the third
edges at the twelve internal rail vertices lie on ten-cycles.

## How an exterior ten-cycle meets the theta

Each segment of such a cycle leaving $T$ and next returning to $T$
has distinct ends at internal rail vertices. The ends of the rails
already use all three edges in $T$. Distinct returning segments are
separated by nonempty portions of $T$, by cubicity. Since $T$ has
diameter five, a returning segment together with a shortest path
in $T$ gives a simple cycle, forcing the segment to have length
at least five. Two such segments cannot fit on a ten-cycle.
Thus there is just one exterior path, called a detour. If its ends
have distance $d$ in $T$, the detour has length exactly $10-d$
and the contact inside $T$ is a shortest path. **Every** such
shortest path with this detour gives a ten-cycle.

A contact of length two is impossible. The three rail pairs give
ten-cycles covering every two-edge path of $T$. The alternative
arc of length eight, together with the detour of length eight,
gives a simple 16-cycle.

## The multiplicity-three case

Any contact of length at least three traverses some internal rail
vertex using both rail edges there. These two edges each belong
to two original ten-cycles as well as the exterior one. A ten-cycle
covering the third edge at that vertex must use one of the two rail
edges, raising its multiplicity to at least four. Hence under the
cap only single-edge contacts remain. The first and last edges
of each rail have an end at a common terminal, so they cannot
support a detour. The third edges at positions 1 and 4 therefore
force marks on $12$ and $34$. Each mark has exactly one exterior
cycle under the cap.

If a second theta meets $T$, cubicity gives a common edge. Each
theta contributes two ten-cycles there, so the cap forces a common
ten-cycle. Another ten-cycle of the second theta shares an entire
five-edge rail with this one. It must be one of the original
ten-cycles of $T$ by the single-edge conclusion. Two such cycles
determine their entire theta. This proves (2).

## Pair tests

For the computation the common terminals are vertices 0 and 13.
The three lists of internal vertices are $1,2,3,4$, $5,6,7,8$
and $9,10,11,12$. A weighted edge represents a path whose interior
is new and disjoint from every other represented path. To check
a proposed additional edge of weight $k$, search all simple paths
between its ends in the preceding graph of weight at most $32-k$.
Reject a total below ten or equal to 16 or 32. These are genuine
simple cycles after expanding the paths. Every relevant cycle is
tested when its last edge is inserted. The initial theta itself
has only ten-cycles. The function `admissible` uses this test.
The counts of single admissible detours are as follows.

| Length | 5 | 6 | 7 | 9 |
|---|---|---|---|---|
| End pairs | 6 | 12 | 3 | 9 |

Two distinct ten-cycles in this graph meet, if at all, in a single
path of length one to five. Indeed, a common vertex forces a common
edge by cubicity. Each excursion off the first cycle has length
at least five, by comparing it to the shorter arc of the first.
Two excursions plus a common edge cannot fit. The common arc
therefore has length at most five.

Apply this to two detours with different end pairs, by taking
one corresponding ten-cycle for each. If the detours have one
common end they share a nonempty prefix there, since both use
the same third edge. The common part ends before the other end
of either detour and has length at most five. It cannot restart
in the exterior, since the corresponding ten-cycles share just
one path and the detours have only one common end in $T$. If
the end pairs are disjoint, any exterior intersection consists
of a single common internal path of length one to five. In that
case there is no shared terminal through which to connect it
to another intersection. The function `intersections` enumerates
disjoint detours where possible, all prefix lengths in the first
case and all internal positions, lengths and relative directions
in the second. It retains both ends of each shared path as
vertices and compresses the remaining disjoint paths. Hence
every actual pair passes the compatibility test.

## Covering the twelve third edges

Choose an inclusion-minimal set of detours whose ends cover
all twelve internal vertices. Such a set exists by edge coverage.
Different detours in this set have different end pairs. The
function `covers` lists pairwise compatible sets. Take the least
uncovered vertex and try each available detour incident with
it, forbidding earlier choices at this step in later branches.
Any desired completion belongs to the branch of its first such
choice. Keep only sets in which each member has at least one
end covered by no other member, exactly the minimality test.

For a set let $s$ count the length-nine detours. They produce $s$
distinct marks. For each detour count one hit on every edge of each
shortest path between its ends in $T$. The ten-cycles counted are
distinct since the exterior detour and interior route can both
be recovered from the cycle. Each edge with at least two hits
therefore has $m(e)\ge4$, counting the two original cycles.

| $s$ | Pairwise compatible sets | Minimum rails marked | Minimum edges with two or more hits |
|---|---|---|---|
| 0 | 2 | excluded below | |
| 1 | 0 | | |
| 2 | 18 | 2 | 5 |
| 3 | 21 | 3 | 3 |
| 4 | 99 | 3 | 2 |
| 5 | 141 | 3 | 1 |
| 6 | 65 | 3 | 0 |

For each of the two sets with no marks, the checker verifies
that there are six length-six detours and that **each pair**
admits only the disjoint placement. Inserting all six together
then fails the cycle test. This rules out those sets. The table
for the remaining sets, with $a\ge s$, proves (1). Pair tests
alone give necessary conditions. The other rows carry no claim
that each listed set can occur.

## Simultaneous test of six replacements

Take the six paired marked edges in order $12,34$ on each rail.
The ends of their detours are all distinct. For each pair,
`matching_positions` gives all individually admissible lists of
identifications between positions on their nine-edge paths, using
the preceding pair test. An empty list permits disjoint paths.

The function `extend` starts each new path with eight fresh internal
vertices and merges it in turn with each previous path according to
one of the allowed lists. It rejects a changed old identification,
an unlisted meeting with a path already processed, or any repetition
within the new path. Checking the size of each intersection suffices
once all specified equalities hold. This allows common vertices of
three or more paths when consistent. Every actual placement is
represented by taking its true lists, so the numbering of fresh
vertices entails no symmetry assumption.

Split the new path at all old vertices. A unit step on an existing
edge reuses it. Every other segment has fresh interior and needs a
free incidence at each end. Test the segments first individually,
then with all previous segments of the new path in place, using the
same cycle test in `blocked`. An individually forbidden segment
would still be forbidden after adding the others. The simultaneous
check leaves one placement with no meeting and 78 with a single
intersecting pair. In each of the latter, the two detours are on
different rails. This proves (3) because replacing disjoint edges
by their disjoint exterior paths preserves simplicity and adds
exactly eight per replacement.

## Why an arbitrarily deep local test cannot exclude every theta

Starting with the theta, place six disjoint fresh nine-edge paths
at the paired edges. On each path, pair its eight internal vertices
consecutively and repeat at the four paired edges, always with fresh
interiors. Every edge lies on a ten-cycle, and at each stage the
only degree-two vertices are in the newest paths. Their distances
from the theta grow by at least one per stage. All ten-cycle
multiplicities are at most three.

Indeed a simple cycle using a newest path either closes with its
paired edge, giving length ten, or contracts along that path to a
simple cycle in the preceding graph. The paired edges are disjoint,
so these contractions work simultaneously. Each contraction
subtracts eight. Thus every cycle has length congruent to two
modulo eight and the only new ten-cycles are the explicit ones.
The infinite union is cubic. Each finite stage has boundary
vertices of degree two, so this gives a local obstruction only.
A finite cubic argument must also control how the extensions
eventually meet.
