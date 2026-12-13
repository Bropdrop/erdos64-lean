# When the ends of a four-face path meet

Use the [contact hypotheses](README.md) without any size bound on
the components of $H$. Let $C$ count four-vertex path components
of $H$ whose end faces meet. Call each such union of four faces a
**closed piece**. Let $F$ count all faces, $F_0$ the isolated
vertices of $H$ and $T$ its two-vertex components.

**Result.** The first and fourth of four consecutive distinct
faces of $H$ are disjoint unless they belong to a closed piece.
The closed pieces are pairwise vertex-disjoint. Each requires
six distinct neighbors among the isolated faces and isolated
pairs of $H$, with no reuse between pieces. In each connected
component of the original graph,
$$
               F_0+T\ge 6C,\qquad F\ge13C.
$$

In particular, if the only components are isolated faces, isolated
pairs and four-face paths whose ends meet, then
$$
                4T \ge 3C + 8 + (e+h)/2 .
$$
Indeed the [selection count](../../boundary030/selection/count.md)
with $F_1=2T+2C$, $F_2=2C$, $r=C$, $s=q=0$ gives
$F_0+8+(e+h)/2\le3T+3C$. Here $e$ counts the isolated doubles
between distinct isolated pairs and $h$ is the matching size
specified there. These are necessary conditions, with no
assertion of realizability.

## Four faces and their marks

Faces at distance two along the path are disjoint. Otherwise
traversing the two length-seven paths and the two gaps on their
common neighbor gives a cyclically nonbacktracking walk of length
18 with a repeated vertex, impossible by girth ten. The argument
uses only the two prescribed intersections with the common neighbor.
The first and fourth faces cannot be wide partners by the
[ring bound](../../boundary030/chains/README.md#rings). Any extra
meeting is therefore a single edge, and there is at most one.

With that meeting the four shared intervals in order have widths
$1,3,3,3$. On the two interior faces the arcs between intervals
have lengths one and three. On each end face their lengths are
one and five or three and three for a singleton run, and two and
four if the shared edge is the center of a second wide run. Both
ends cannot be wide there. In particular a singleton on an end
face with two wide runs necessarily has gaps one and five. These
statements follow by inserting one private edge between runs.

Run `python3 -B research/boundary031/chains/four.py`.
The [checker](four.py) uses the [earlier core enumeration](../../boundary030/chains/check.py).
Orient each face independently with the shorter gap first, breaking
ties arbitrarily, then try both orientations of identification at
every shared interval. For each of eight ordered gap choices there
are sixteen twist assignments. The weighted graph replaces each
gap or shared interval by an edge of its length. The routine
`issue` traces simple cycles through length 32 from their least
numbered vertex in both directions. Reject lengths below ten, 16,
32 and any extra ten-cycle. Every new cycle has a gap, hence uses
a private edge of a specified face and cannot be another ten-cycle.
Indeed each gap contains a private edge even at a center contact.

Only four assignments pass, all with both end gaps three and
three. Thus the end faces have no second wide partner, and the
shared edge is an isolated double. This proves the assertion
for arbitrary consecutive faces, including in rings.

Expand the four cores to unit edges. Each has 26 vertices.
The middle edges of the three wide runs and of the six gaps of
length three are exactly the nine marks where exterior faces
meet the piece. Call the first three centers and the last six
singletons. A center requires a narrow exterior face. A singleton
requires either a second singleton or the two wide owners of
a triple. No other intersection with an exterior face is possible
by the contact rule and the fact that all wide partners of these
four faces are already included.

## An exterior face or wide pair meets at most one mark

The function `lengths` traces all simple paths between specified
ends in the expanded core. A fresh path between distinct marks
can have no length $d$ if some such internal path between the
same endpoints has length $n$ with $n+d\le10$ or $n+d=16,32$.
The paths form a simple cycle, and travelling between distinct
contacts inside the piece uses a private edge there. This rules
out equality to ten as well.

If one exterior face meets at least two marks, there is a fresh
gap of length at most four between successive marks, by averaging
around the face. The checker rules out every endpoint pair at
lengths one through three, and allows four only between centers.
But at centers the exterior face uses singleton runs, so the gap
is odd. Indeed all runs start at the same parity. This proves
the assertion for one face.

Take any exterior wide pair, possibly part of a longer chain.
Its union has three paths of lengths $3,7,7$ between its terminals.
An intersection on the short path must be its central edge and
already accounts for both exterior faces. Otherwise two different
meetings must lie on the two different long paths. On each long
path allow edges $2,\ldots,6$ from a common terminal, since edges
1 and 7 are private. **Include** positions 3 and 5, which can be
the center of a wide run with another exterior partner. At a
center of the closed piece only even positions are possible
since the exterior face must use a singleton.

Choose an unordered pair of core marks and use them in index
order on the two interchangeable rails. Try all allowed positions
$r,s$ and both endpoint identifications on each rail. From the
ends of the first marked edge the distances away from the mark
to the respective terminals are $r-1,7-r$ and similarly for
$s$. Connect selected endpoints via those terminals, adding the
short path of length three if the terminals differ. Apply the
fresh path test to all four choices. Of 10,752 placements only
16 pass. For those glue the whole pair along the specified marks.
All other vertices are fresh by the single-face result. A direct
simple cycle search `obstruction` finds a length below ten, 16
or 32 in each union. This proves the assertion for a wide pair.

## The global count

Every singleton of the piece has an internal simple return path
of length 19 between its ends, verified by `lengths`. No exterior
wide pair can touch it on a long rail. The two long rails form
a 14-cycle, giving a return of length 13 disjoint from the first
return in its interior. Their union would be a simple 32-cycle.

If an exterior face meets this singleton as another singleton
then any wide partner of that face would put the meeting on a
long rail. Thus the exterior face is isolated in $H$. If two
wide owners meet it at their center, neither can have a further
wide partner, for the same long-rail reason applied to that
other pair. They constitute an isolated pair in $H$. These six
neighbors are distinct by the preceding section.

Two closed pieces cannot meet. A meeting involving any singleton
has just been excluded and two centers would require four faces
on the same edge. Suppose now an exterior face met two different
closed pieces. At every mark the checker finds a return of length
14 and at least one of lengths 10 and 12. Choose returns summing
to 24, using 10 and 14 when possible and otherwise 12 and 12.
Their interiors avoid the exterior face by the single-face result
and are disjoint because the pieces are disjoint. Replacing the
two mark edges gives a simple cycle of length $10-2+24=32$.

Consequently no exterior face is reused. A required isolated pair
meets the piece on both its faces, so it too cannot be reused.
This proves $F_0+T\ge6C$. Counting the four original faces and
at least one new exterior face at each of the nine marks gives
$F\ge13C$.
