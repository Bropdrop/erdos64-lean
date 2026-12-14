# No deep region of small vertices

In the setting of [the small-neighbor certificate](SMALL.md), every
dual vertex is at graph distance **at most seven** from the set $Z$
of boundary vertices and vertices of degree at least seven.

Write $r(x)$ for distance to $Z$. Along each edge the two distances
differ by at most one. If $r(x)\ge2$, then $x$ and all its neighbors
are small. By the certificate $x$ has one of the six zero-bound labels.
Apply the same test three more times.

| Minimum distance at center | Allowed neighbor labels | Excluded center label |
| --- | --- | --- |
| 3 | Six zero-bound labels | `00001:1` |
| 4 | The preceding six except `00001:1` | `01111:0` |
| 5 | The preceding five except `01111:0` | `00011:2` |

For each row the neighbors are subject to the previous row's
restrictions, including all earlier exclusions. The last loop of
[small.cpp](small.cpp) tries all wheels for the indicated center
with exactly this allowed label set and no unknown neighbor.
The coverage argument of [SMALL.md](SMALL.md) applies unchanged.
No wheel survives, with respective node counts 122, 2 and 91 as
recorded in [counts.txt](counts.txt).

Thus from distance five onward only three labels remain:
$A=00000:0$, $B=00001:0$, $D=000111:0$.
Their facial intervals are $[5,5],[6,7],[9,12]$. By the
[pair test](../plane/ADJACENT.md), two $D$ vertices cannot
be adjacent. Even if both ends of the common primal edge
are triangle sites, the upper endpoint is at least
$24-6=18$, and the lower endpoint is at most $18-2=16$.
A $B,D$ edge with both ends singleton would give
$[13,17]$, also impossible.

* At distance at least six a $D$ vertex has only $B$ neighbors.
  Indeed no primal edge on its face can have two triangle sites,
  since a neighbor across it would need at least two such sites
  and cannot be $D$. The three triangle sites on this hexagon
  must therefore alternate with the singletons. This leaves no
  edge for an $A$ neighbor.

  In fact this eliminates $D$ at distance at least six.
  Take the center and two nonconsecutive neighbors. They
  give a single simple cycle by the [patch argument](SMALL.md#patches-that-give-simple-cycles),
  with no rim edge between the two neighbors. At each shared
  edge the sum on the two endpoint sites is $[3,4]$. The
  resulting interval before exterior losses is
  $$
                  [9,12]+2([6,7]-[3,4])=[15,18],
  $$
  using coordinatewise operations. Each selected neighbor
  has its sole triangle site on the central face. At each
  of the three triangle sites there, both central boundary
  edges are unmarked and the third edge is unmarked too:
  it belongs to a neighboring $B$ face, since a triangle
  site is cubic. Thus no visited site can make a request
  and the interval really contains 16.
* At distance at least seven an $A$ vertex could consequently
  have only $A,B$ neighbors. This contradicts the
  [ordinary pentagon result](../plane/PENTAGON.md#an-ordinary-pentagon-must-have-another-kind-of-neighbor).
* At distance at least eight a $B$ vertex would have three $B$
  neighbors across the three edges with two singleton ends,
  since $D$ is impossible across those edges. Two of these
  neighbors are nonconsecutive on the five-term rim and hence
  nonadjacent. With the center they give an induced path of
  three special faces, neither shared edge touching a triangle
  site, contrary to [the special angle theorem](README.md).

This proves the bound for the marked normalization, allowing
unbounded degrees. It does not bound the number of vertices in
$Z$ or exclude regions near $Z$.
