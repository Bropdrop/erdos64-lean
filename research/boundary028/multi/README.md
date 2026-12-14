# Heavy edges, a five-face exchange and the opposite turn

Let $G$ be a finite simple subcubic graph of girth ten avoiding simple
cycles of lengths 16 and 32. A face is a simple ten-cycle. A turn is a
pair of incident edges. At a cubic endpoint of $e$ the opposite turn is
the pair of edges other than $e$.

**Theorem.**

1. From any selection of faces one can obtain a selection covering
   exactly the same set of edges, using each turn at most four times
   and each edge at most eight times. The procedure strictly decreases
   the number of faces at each step. In particular these bounds hold
   for every **cardinality-minimum** face cover of the edges, when one
   exists.
2. In the family of **all** faces, an edge of multiplicity at least
   six has at most one face through the opposite turn at each end.
   For multiplicity at least seven there is none. The edges of
   multiplicity at least six form a matching. This conclusion also
   applies to any selection.
3. The [local examples](controls.md) show the eight bound for a
   minimum cover and the ten bound for the full family are sharp
   even if every vertex in an arbitrarily large prescribed neighborhood
   is cubic and every edge of the graph lies on a face.

The first assertion has a short written proof. The second uses a finite
check that also classifies all through-edge configurations, including
multiplicities three to five. These are local results. They do not
guarantee that a finite cubic graph admits a cover of multiplicity two.

## The exchange

Two different faces sharing a vertex share an edge by subcubicity.
Their intersection is a path. Indeed every common vertex is within
four steps on the first face of one end of the shared edge. The
short arc to this end must coincide with a shortest arc on the
other face, since together they have length at most nine. The two
complementary paths beyond the intersection give a simple cycle,
so its length $20-2k$ for $k$ shared edges implies $k\le5$ and
$k\ne2$.

Suppose at least five selected faces use one turn and fix five of
them. They share a three-edge path $P$. To see this, each extends
the turn by an edge at either end. Each pair agrees on at least
one extension since $k\ne2$. If two disagree on the left they
agree on the right and every further face must also agree on the
right. Otherwise the left extension is common.

Orient $P$ from $a$ to $b$. Each complementary path has seven edges
from $a$ to $b$. On the first steps from $a$, some edge occurs at
least three times. Call this the heavy choice. Do the same at $b$.
If two faces make both heavy choices, they share five edges, each
used by at least three of the chosen faces. Remove those two faces
and add the ten-cycle formed by their complementary five-edge paths,
unless already selected. Every edge of the shared path remains covered,
and the new cycle covers all other edges of the removed faces.
The covered set is unchanged.

Otherwise precisely one face $E$ makes both heavy choices by
inclusion-exclusion. The counts of the five faces by first steps from
$a$ and from $b$, heavy choice first, must be
$$
                       \begin{pmatrix}1&2\\2&0\end{pmatrix}.
$$
The two faces using only the heavy choice at $a$ differ on their
second steps from $a$, or they would already share six edges
including $P$ and their first step from $b$. So one, $F$, shares
its first two steps from $a$ with $E$. Likewise $D$ making only the
heavy choice at $b$ shares two steps from $b$ with $E$.

As in the [two trees for a three-edge path](../../boundary023/README.md#at-most-five-faces-through-a-turn),
the first three steps from $a$ and from $b$ form disjoint trees,
each face crossing by its middle edge. A repeated short route would
violate girth. The two trees cannot meet because that gives an
external return of at most six edges against $P$. The depth-three
vertices used by different faces at a given end are distinct since
otherwise they would share six edges. Traverse from $a$ down to the
leaf of $D$, across $D$'s middle edge, two steps to the leaf of $E$
on that side, across $E$'s middle edge, two steps to $F$'s leaf,
across $F$'s middle edge and up to $b$. Close on $P$. On the $a$
side the root path for $D$ takes the other first branch from $E,F$,
and likewise on the $b$ side for $F$. Thus the cycle is simple and
has length $3+1+2+1+2+1+3+3=16$, impossible.

Consequently any turn used five times permits an exchange.
Termination follows by decreasing the finite size of the selection.
Each edge is in at most two turns at either endpoint. A covered edge
therefore has multiplicity at most eight at termination.

## All through-edge configurations

For a fixed edge $uv$, the complementary paths of any selection of
faces on it have length nine. The first four steps from $u$ and the
first four in reverse from $v$ again form disjoint rooted binary trees.
Two different routes in a tree to one vertex would give a cycle of
length at most eight. A meeting of the trees would give an external
path of length at most eight against $uv$. The middle edges of the
paths thus join leaves of the trees. A leaf can be on **two** middle edges. This means its paths share
$uv$ and the first four edges on that side, permissible when the
other side branches immediately. Three would exceed degree three.

Number the two choices at any branching by bits. A path is specified
by its two four-bit leaf labels $x,y$ in the full binary trees. For
two pairs let $i,j$ denote the common prefix lengths on the two
sides. Since the shared path has length $1+i+j$, we require
$i+j\in\{0,2,3,4\}$. In particular the same pair never occurs twice.

[check.py](check.py) starts at zero pairs and grows one pair at a time.
The following reductions account for every possibility.

* On each side a leaf used once remains a candidate. For unused
  leaves, retain one representative per vector of prefix lengths
  against the occupied leaves. Equal such vectors mean the new leaf
  exits the existing subtree at the same vertex into the same unused
  branch. All leaves in that branch are equivalent under switches
  fixing existing leaves. For the empty tree there is one choice.
* Check the prefix condition and remove duplicates by a canonical
  form. Try either direction of the root edge. On the left, list
  leaves in increasing order for every choice of the order of two
  occupied child subtrees. Put a sole occupied child first, since
  this lowers its label and preserves the list order. Try both
  orders when two pairs share a left leaf. On the right, assign
  bit zero to each first encountered child at a vertex, making
  the resulting right labels lexicographically least for that
  order. Take the least list of pairs overall. These operations
  give only equivalent configurations, and reorienting the two
  trees or interchanging them leaves the minimum unchanged.
* Build the whole union by labeling the roots 2 and 3, with
  children $2v,2v+1$ at each vertex $v$. The middle edges are
  $32+x,48+y$. Enumerate simple cycles from their least vertices
  without repeating a vertex before closure, using the direction
  with smaller second than last vertex. Reject a cycle shorter
  than ten or of length 16 or 32. Every rejection persists upon
  further additions.

Every through-edge configuration therefore occurs up to these
symmetries. The converse is only a statement about the union itself.
Passing does not give a cubic extension. The [list](cores.txt)
contains the number of pairs, a bit indicating use of both first
branches on each side, a bit indicating a five-edge exchange in
this union, and the pairs written with one hexadecimal digit
per label. The exchange bit is one when two chosen faces share
five edges each used by at least three chosen faces.

| Pairs | Candidates | Pass | Split at both roots | Split and no exchange |
|---:|---:|---:|---:|---:|
|1|1|1|0|0|
|2|8|8|1|1|
|3|21|17|8|8|
|4|87|39|27|26|
|5|116|32|30|28|
|6|126|39|39|34|
|7|110|28|28|20|
|8|101|22|22|13|
|9|57|5|5|0|
|10|19|1|1|0|
|11|2|0|0|0|

The last two columns apply to a maximum-multiplicity edge of
a cover of a cubic graph, the last if the cover is cardinality
minimum. Indeed if all selected faces using the edge continue
by $f$ at one end, covering the remaining third edge needs a
further face using $f$. That would contradict maximality.
For six or more pairs every passing configuration has distinct
leaves on either side. For seven or more only two of the four
combinations of first bits occur, on opposite corners of the
two-by-two table.

## Testing the opposite turn

Fix at least six faces through the root edge, and use their union
as the core. Consider a further face $T$ at one root using the
other two incident edges, one from each first branch. It misses
the root edge. Each core face meets $T$ along a path starting
at the root because it shares exactly one of those two incident
edges and the intersection is connected. These paths cover the
whole intersection of $T$ with the core. Their union is thus a
prefix on each branch of some lengths $d,e$ in $\{1,3,4,5\}$.
Each is contained in a single core face by taking the longest
prefix on its branch. The two prefixes cannot cover $T$. That
would require $d=e=5$ with equal ends, whereas crossing the
middle edge reaches a different leaf on the opposite side for
each face. Hence $T$ adds one path with fresh interior of length
$10-d-e$ between two degree-two vertices of the core.

For each root independently, `opposite` tries every such pair of
prefixes, and `gap_allowed` rejects exactly when the new path
closes a forbidden simple cycle with a simple core path. For
lengths up to 32 the search may end as soon as the target is
reached or when already at 32 without reaching it.
Only three cores admit even one of these possibilities.

~~~text
00 14 42 88 aa cc
00 14 42 88 ac c9
00 22 44 88 aa cc
~~~

In each case $uv$ has six faces in the core, with three through
each of the two opposite cells. The new path has length at most
three. Given both prefixes there can be just one such path by
girth. Finally the checker tests each pair of different possibilities
at the same root. On each branch they share the common initial
part of their two prefixes. When the prefixes are identical they
must also share the first edge of the new path there, since
there is just one unused incidence at that vertex. The sum of
these lower bounds over the two branches is always at least six.
The paths counted from the two branches are initial parts of
the same ten-cycle traversed from the root in opposite directions.
Thus the two faces share at least six edges, impossible.

This proves the opposite-turn bound. For the matching claim recall
that at most [five faces use any given turn](../../boundary023/README.md#at-most-five-faces-through-a-turn).
At an edge used at least seven times the adjacent edges therefore
have multiplicity at most five, since the opposite turn is absent.
At an edge used six times the same argument applies unless an
opposite turn occurs. Then the forced three-plus-three split gives
adjacent multiplicities four at that endpoint.

Run from the repository root to reproduce the census, check the
stored list and verify the finite examples.

~~~sh
python3 research/boundary028/multi/check.py
~~~
