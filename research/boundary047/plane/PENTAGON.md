# Pentagonal runs allowing marked edges

Use the [normalized plane graph](README.md). A pentagon
means a primal face of length five avoiding the root.
Consider three labels, counting every hub as a singleton.

* $A$ has five singletons.
* $B$ has four singletons, one site of order three and no
  marked edge around the face.
* $C$ has the same sites and one marked edge around the
  face. This exhausts the possibilities on these sites,
  since a site of order three has at most one mark.

At a dual vertex of degree $d\ge7$ with $b$ gaps
(nontriangular incident faces), count angles between
successive neighbors **only across triangular faces**.
Let $a$ count those with both neighbors in $\{B,C\}$
and $a'$ those with both in $\{A,B,C\}$. If $s$ counts
neighbors of type $A$, then
$$
         5a\le3(d+b),\qquad 5a'\le3(d+b)+2s,
                  \qquad 3a'\le2(d+b).
$$
The first inequality extends the [unmarked angle bound](../angles/README.md)
to a marked label at no extra cost.

## Three pentagons force two marks

Take three pentagons from $\{B,C\}$ inducing a path in
the dual. Suppose the two shared edges have singleton ends.
**At least two pentagons have label $C$.**

The boundary of this patch is a simple cycle of eleven
vertices. As in the [three-face geometry](../angles/README.md#three-faces-and-two-denials),
replace the two shared edges of the middle face by the
other two four-edge paths. Distinct faces intersect in
at most an edge with its ends, or a vertex. In particular
the two end faces cannot meet outside the middle face.
Indeed closing the two dual spokes through such a common
vertex would separate a side away from the root at cost
at most three, one per crossed edge and one for restoring
or omitting the common vertex. By (2) of the normalization
this side is a singleton. Both crossed edges then touch it,
giving the end faces a second common vertex despite their
nonadjacency. The geometry is independent of marks.

The three sites of order three are private to their faces
since neither shared edge meets them. With $k\le1$ marks
in the three pentagons the interval (3) of the normalization
is $[14-k,17-k-\rho]$. Avoiding 16 requires at least one
denied request. The [pair test](ADJACENT.md) shows that
the middle face cannot participate. Indeed an exterior
marked chord within either pair is impossible, as are
two marked requests at a common off-cycle hub from sites
of one pair. The shared internal edges are unmarked.
There must therefore be at least one of the following
links with contacts private to the **opposite end faces**.

* A marked edge from a triangle site to a visited hub.
* A marked edge joining the two triangle sites via a
  suppressed hub, represented by one marked edge.
* Two marked edges from the two triangle sites to one
  new exterior hub.

It suffices to test just one link. In the union of the
patch and this link, take any simple cycle with $n$
vertices, $t$ triangle sites and $j$ marked edges.
In the normalized graph this cycle offers at least
$$
                             [n+t-j,\ n+t].
$$
Indeed its usual upper endpoint is $n+2t-j$, and at
least $j$ distinct triangle sites use their marks,
since each marked edge touches a triangle site here
and a triangle site has only one mark. The other sites
make at most $t-j$ requests altogether. This argument
allows arbitrary untested edges elsewhere. The new
hub, if present, cannot be the root.

## Exact finite test

The [checker](pentagon.py) enumerates the eleven boundary
vertices in order $0,\ldots,10$. Label the first shared
edge $0,4$ with the left end face using $0,1,2,3,4$.
The right end face uses $j,j+1,\ldots,j+4$ modulo
eleven, with $j=4,5,6,7$. These are exactly the four
splits of the three remaining boundary edges between
the two end faces, allowing a common endpoint. The
triangle sites occur in positions $1,2,3$ of each end
path and any remaining position off the two shared
edges on the middle pentagon. Try no mark or one marked
rim edge at a triangle site, and each of the three link
types above when its triangle sites still have a free
mark. There are no other possible marked edges among
the tested edges. The third link uses vertex 11.

For each graph the recursion extends simple paths from
each possible smallest vertex, never visiting a smaller
vertex or a repeated vertex before the final return.
It tests closed cycles of at least three vertices, using
the order of the two neighbors of the smallest vertex
to retain one orientation. A single hit of 4, 8 or
16 in the guaranteed interval rejects that graph.
Every case is rejected. Reproduce from the repository
root with the command below.

~~~text
python3 research/boundary047/plane/pentagon.py
0 outside 54
0 suppressed 54
0 visited 216
1 outside 108
1 suppressed 108
1 visited 864
~~~

The first column counts original rim marks. These are
counts of tested placements, with no claim of uniqueness
up to isomorphism.

## Four and five consecutive pentagons

Consider a consecutive run of the three labels around
the dual center with triangular angles between successive
terms. Any subrun of three or four induces a path,
since a chord would give a nonfacial dual triangle.
Its boundary is simple by the [same geometry](../angles/README.md#counting-angles).
More explicitly, if two nonconsecutive terms met off
the central face, closing their two spokes through that
meeting would give the same mixed separation as before.
The singleton conclusion would require consecutive
spokes, impossible. This also works if the center is
a boundary vertex since both spokes have nonroot ends
on both arcs of the central primal face.

Call a shared edge $S$ when it touches a triangle site
and $O$ otherwise. The [pair formula](ADJACENT.md)
gives the following table up to reversal.

| Pair | Possible edge |
| --- | --- |
| $AA,AC$ | none |
| $AB,BC$ | $O$ |
| $BB$ | $O$ or $S$, unmarked |
| $CC$ | $S$, marked |

Indeed $AA,AC,CC$ across $O$ all allow eight, as does
$BC$ across $S$. At $CC$ across $S$ the two marks must
be on the same edge since the common triangle site has
only one. Consecutive $S$ edges are impossible since
their common pentagon's sole triangle site would make
the two end faces adjacent.

For four terms the boundary has fourteen vertices.
If $t$ is the number of non-$A$ terms minus the number
of $S$ edges, and $k$ the number of $C$ terms minus
twice the number of $CC$ pairs, the boundary contains
$t$ triangle sites and $k$ marks. Thus
$[14+t-k,14+t]$ must miss sixteen. This leaves only
the following words:

| Four terms | Three edges |
| --- | --- |
| $ABBA$ | $OSO$ |
| $BABB,BBAB$ | $OOO$ |
| $BBBB,BCCB$ | $OSO$ |

Here are the details. With two $A$ terms the only
way to avoid $t=2$ is the $ABBA$ row. With one $A$
we need $t=3,k=0$, so all others are $B$ and no
$S$ occurs. The three-pentagon result excludes an
end $A$. With no $A$, a double $O$ forces $CBC$
on its three terms by that same result and the pair
table. Thus three $O$ edges are impossible. Two $S$
edges give $t=2$. With exactly one $S$ we must have
$k=0$, so all $C$ terms are paired across the $S$.
An end $S$ leaves a double $O$ requiring an unpaired
$C$. This proves the last row.

Overlapping two rows in three positions, including
the shared edge types, leaves just $BBABB$ with all
four edges $O$. Two copies of this word cannot overlap
in four positions. Thus every run has length at most
five, or at most four without $A$.

Insert a separating symbol at each gap. The expanded
cyclic list has length $d+b$. A run of $j$ counted
vertices contributes $j-1$ angles and uses $j+1$
positions including the next uncounted symbol. For
$j\le4$, $5(j-1)\le3(j+1)$. At $j=5$ the excess
is two and the run contains an $A$. Also
$3(j-1)\le2(j+1)$ throughout. Summing proves all
three inequalities.

## An ordinary pentagon must have another kind of neighbor

Every $A$ has a dual neighbor outside $\{A,B,C\}$.
Suppose not. The pair table makes all five neighbors $B$.
At a center of degree five the same run arguments apply
to subruns of length up to four: the two ends of a
four-term run are still nonconsecutive on the rim. There
are at most two gaps, since high vertices are independent.
With at most one gap there would be a gap-free run of
five $B$ terms, contrary to the four-term table on its
two overlapping subruns.

With two gaps the five neighbors split into runs of
lengths three and two. Choose the center and all neighbors
except one member of the two-term run. This patch has
six internal edges, four spokes and two rim edges, and
its cut is one simple cycle. Indeed the
[wheel cut argument](../../boundary046/irregular/NINE.md#which-patches-give-simple-cycles)
applies directly. The only possible obstruction there
was a nontriangular face containing two nonconsecutive
neighbors. Closing through that face would isolate a
proper set away from $v$ with deficit at most three
containing at least two vertices of the primal face of
the center, contrary to (2) of the normalization.

The three-term run has exactly one $S$ edge, by the
three-face result and the prohibition of adjacent $S$
edges. Thus the boundary has $25-2\cdot6=13$ vertices,
of which $4-1=3$ are triangle sites. There is no marked
boundary edge. Its lower endpoint is therefore exactly
16 regardless of any losses at the upper endpoint,
a contradiction.
