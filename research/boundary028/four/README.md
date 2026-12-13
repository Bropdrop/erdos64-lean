# Four-edge intersections suffice alongside single edges

Let a nonempty finite simple cubic graph of girth ten have a covering
of its edges by distinct ten-cycles, called faces. Assume every pair
of intersecting faces meets in a path of **one or four** edges. These
are restrictions on the selected covering. The argument does not
assume it contains all the ten-cycles.

**Theorem (written proof with a local finite check).** The graph
contains a simple cycle of length $2^k$ for some $k\ge2$.

In particular, in any dyadic-free example **every** ten-cycle
edge cover would contain two faces meeting along three or five
edges. As in [the rim argument](../../boundary027/rim/README.md),
the intersection of meeting faces is a path. Girth ten gives
length at most five and length two gives a 16-cycle.

## Outline

Assume there is no dyadic cycle. We first force a cyclic sequence
of $n\ge 5$ distinct pairs of faces. Each pair forms a theta with
three paths of lengths $4,6,6$. Call the length-four path its stem
and the theta a block.

* The stem of block $i$ has vertices
  $c_{i-1},x_i,c_i,y_i,z_i$ in this order. The $c_i$ and $x_i$ give
  a simple $2n$-cycle. The two length-six paths from $c_{i-1}$ to
  $z_i$ begin through $x_{i-1}$ and $y_{i-1}$.
* Two consecutive blocks intersect exactly in the two-edge path
  $x_i,c_i,y_i$ of the earlier block. All other intersections
  are confined to the nine internal vertices of the path of
  length ten between $x_{i-1}$ and $y_{i-1}$ via $z_i$ in each block.

The [arm lemma](arms.md) bounds the number of other blocks each
detour could meet. The [greedy proof](greedy.md) then chooses a
compatible set of detours simultaneously. The case when the
center cycle falls two short of a power of two uses a second
scale. Failed selections at all starting indices would pair up
an odd number of blocks.

## Forcing the next pair

If there are no four-edge intersections then no edge can have
multiplicity three. At an end of that edge two of the three faces
would use the same next edge. The
[one-or-two theorem](../../boundary027/rim/README.md) now applies.
Fix a four-edge intersection with vertices $0,1,2,3,4$ on faces
$A,B$. No turn (two incident edges) lies in three faces. Indeed on
the first face the two four-edge overlap intervals containing that
turn would either coincide or share a path of two or three edges.
If they coincide, the other faces must take the same exit at an
end by cubicity. If they differ, the common subpath is their exact
intersection since they diverge at both ends. Both are impossible.

A face covering the third edge at $1$, $2$ or $3$ must use a stem
edge. It cannot run through an endpoint of the stem. To see this,
if it runs $p$ steps to the endpoint then continues along one
six-edge side, the overlap with the other original face has length
$p$. Hence $p=1$ and the overlap with the chosen face has length
four. It follows the first three edges of that side. Its remaining
six-edge path has interior off both faces by the intersection
hypothesis. Closing it along the one stem edge, the whole opposite
side and the last three edges of the chosen side gives length 16.
So the face uses exactly one of the edges $12,23$, then departs.
The nine remaining edges have interior off both original faces.

In particular the third edges at $1,3$ force faces $D,E$ using
$12,23$ respectively. They share the third edge at $2$. Their
common path begins there. If its length is one, then $A,B,D,E$
are exactly the configuration in [check.py](check.py). The
remaining edges at the second and fourth internal vertices of the
first six-edge side cannot both be covered, as checked below.
Consequently $D,E$ share four edges starting at $2$. Each is
unique. Another choice for $D$ would have to share the same
initial turn of $E$, creating three faces on that turn. The
same applies with their roles exchanged.

There are exactly four faces through the center $2$. Their counts
on the three turns are $(2,1,1)$. There are exactly three through
either $1$ or $3$, with counts $(2,1,0)$. In particular each
of these vertices identifies its unique repeated turn and hence
its unique block. The stem edge multiplicities are $2,3,3,2$
and the edges leaving the stem at $1,3$ have multiplicity one.

## The finite check

Run from the repository root

~~~sh
python3 research/boundary028/four/check.py
~~~

The first side is $0,5,6,7,8,9,4$. The second is
$0,10,11,12,13,14,4$. The additional paths are
$1,15,\ldots,22,2$ and $3,23,\ldots,29,22,2$. At vertex $6$
choose any face using its third edge and start around that face
along one of its two known edges. Each step either follows an
existing edge or starts an excursion until the next known vertex.
All possible endpoints and positive lengths fitting the ten-edge
budget are tried. New interior vertices are numbered in order of
discovery. Every such excursion has a known endpoint since the
route returns to its start. A new excursion joining $u,v$ can
only create a cycle with an old simple $u,v$ path. Reject lengths
below ten, 16 and 32. This also prevents duplicating an edge.
No old vertex may be repeated before closure and no degree may
exceed three. The completed face must use the missing edge and
meet each earlier face in zero, two, five or six vertices. We
allow six here for the [extension](five.md). The latter
test only uses a necessary condition.

Exactly two routes survive, given in order by

~~~
6 7 30 19 18 31 32 24 25 33
6 7 30 31 20 19 32 25 26 33
~~~

Neither covers the third edge at $8$. Repeating the same test
there with **all** previously exposed vertices now known gives
zero routes for either choice. In particular an additional face
could have reused part of the previous excursion. No disjointness
of the requested faces was imposed.

## Periodicity and the remaining contacts

The successor rule on the nonempty finite set of blocks gives a
periodic orbit of distinct blocks. Give the stems the orientation
in the theorem, starting at the previous center. All the vertices
$c_i,x_i,y_i$ are distinct by their unique repeated turns.
Thus the center cycle is simple and has length at least ten.
The four pairwise intersections between the two faces of one
block and the two of its successor are exactly the prescribed
single edges by the successor construction.

No face occurs in two orbit blocks. On a common face, different
stems have disjoint edge sets since any overlap would include
an outer edge of at least one stem, of multiplicity two. Number
the face edges from zero, starting along its stem from the previous
center. The first four multiplicities are $2,3,3,2$. Edge 9
goes from a side vertex of the previous stem to its center, so
has multiplicity three. Edge 8 is the private third edge there.
A disjoint second stem must therefore occupy edges 4 through 7.
But neither neighboring edge has multiplicity three as required
on the incoming side of an orbit block. This proves the claim.
The face lists at each $c_i,x_i,y_i$ now show that these vertices
occur only in blocks $i,i+1$. This proves the asserted restriction
on all other intersections.

For period six, [one detour](short.md) increases 12 to 16.
For every other period apply the [arm lemma](arms.md) and
[greedy argument](greedy.md) to obtain the contradiction.
