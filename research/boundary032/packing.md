# Quadratic growth forced by every long ring

Use the [ring theorem](rings/README.md) and its hypotheses
throughout. Count every simple ten-cycle in our cubic graph of
girth ten as a face. Each edge belongs to one to three faces,
each vertex has a missing turn and we assume there is no simple
dyadic cycle. In the graph $H$ joining wide partners let the
orders of the rings be $m_i$. Define
$$
 a(m)=
 \begin{cases}
 1 & m<45,\\
 \min\{\lfloor(3m-87)/2\rfloor,\lfloor(9m-28)/8\rfloor\}
      &m\ge45 .
 \end{cases}
$$

**Theorem.** With $F$ faces and $n$ vertices,
$$
 F\ \ge\ \sum_i m_i(1+2a(m_i)),\qquad
 n\ \ge\ \sum_i \big(12m_i a(m_i)+10m_i\big).
$$
In particular a ring on $m\ge87$ faces requires at least
$12m^2+10m$ vertices. These bounds allow cutsets and exterior
parts attached along just one edge. The proof uses both paths
between different marks and return paths at a single mark.

## The distance between different attachments

Fix a ring of order $m\ge45$. Its $2m$ marks are the middle
edges of its rungs and of its long rails. Look at the graph on
faces outside this ring, joining two when they meet. Among
paths of these faces from one mark to **any different mark**,
take one with the fewest faces, denoted by $X_1,\ldots,X_e$.
If any such path exists then
$$
                         e\ge 3m-86.                         \tag{1}
$$

Indeed each outside face meets at most one mark, and faces at
different marks are disjoint by the [exterior face result](rings/README.md#the-exterior-faces-and-exclusion-of-even-orders).
Thus $e\ge3$. The interior faces avoid the ring, even at marks
other than the two specified, since otherwise a shorter path
would suffice. Nonconsecutive $X_i$ are disjoint. The first
and last faces each meet the ring just in the specified mark.
There are no other vertex intersections to account for.

In the subdivided incidence spine of the ring a rail mark
attaches at its face node and a rung mark at its contact node.
The two different attachment nodes cut off two possible ring
arcs. Either arc, together with the outside path and the two
links at the marks, forms a simple incidence circuit. Their
symmetric difference is the unbalanced ring, so choose the
balanced one. Write $s$ for the number of ring faces used,
$1\le s\le m$, $p=s+e$ for the total order, and $k$ for the
number of one-edge joins. There are at most $e+1$ such joins.

### Prescribing an extension

Use the [one-arc construction](../boundary029/lifts/README.md#scheduled-contacts).
On each face choose one of the two arcs between its two
scheduled common paths. At a join traverse the common path
when the ends differ, and otherwise just use their shared
endpoint. Balance gives even lengths.

* If $s\ge m-1$, use no extension. When the omitted span has
  length one or two in the incidence graph, it may create one
  extra wide meeting, exactly as in the [ring cut](parallel/README.md#cutting-a-ring).
  At the face end of that span prescribe the arc avoiding its
  unused wide run. If there is no extra meeting no prescription
  is necessary.
* If $s\le m-2$, start at one end of the chosen ring arc. At a
  rail mark prescribe the arc containing the unused outer rung
  of that face. The other scheduled contact on that face is
  distinct from this rung. In particular if $s=1$ the other
  attachment must be the other rung. Now traversing the three
  edges of the unused rung can be replaced by the other seven
  edges of the next omitted face, gaining four.
* At a rung mark in the same range, write $abcd$ for the rung.
  The exterior face meets it on $bc$. Prescribe the arcs at
  the ring and exterior positions to make this join empty,
  say at $b$. The lift uses just $ab$ on the rung. It avoids
  $c,d$ because the arc leaves on the $a$ side, the exterior
  arc avoids $c$, and the other wide face is omitted. Replace
  $ab$ by the other nine edges in that omitted face, gaining
  eight.

In the last two cases each further face replaces a complete
rung by seven edges for a gain of four. Take any number through
$m-s-1$ of the omitted faces. Leave one face unused to avoid
closing the gap at the other end. Every step is simple, since
the ring has no internal link and no other meeting with the
exterior chain occurs. The largest gain is at least $4(m-s-1)$,
and the gains start at zero with gaps at most eight. This
lower bound on the largest gain also holds when $s\ge m-1$.

### Varying the length while reserving exterior marks

Suppose $p\ge12$. There are at most two prescribed consecutive
positions. Reserve ten others in succession, including both
boundary joins. For each assignment outside the block the
[ten-position lemma](../boundary030/chains/README.md#the-length-interval)
gives all block costs of the required parity from $\min(40,M+4)$
through 47, where $M$ is the mean arc sum there. In particular
these include four consecutive values of that parity.

The mean arc sum before any choices is $2p+2k$. On the outside
string leave joins between free positions empty. Randomize
between the two complementary choices on each maximal free
substring. At a fixed position with adjacent widths $u,v$,
the loss relative to using the mean arc cost and empty joins
is at most
$$
             (10-u-v)/2-1+(u+v)/2=4 .
$$
Indeed a fixed-to-free join costs half its width in expectation
and a fixed-to-fixed join is charged at both ends. This supplies
an outside assignment of cost at most $2p+2k-M+8$. Thus some
initial length is at most
$$
                        L=2s+4e+16 .
$$
Here we used $k\le e+1$ and allowed for parity rounding.

Conversely fill every join between free positions, with the
same randomization. The outside mean plus all its internal
widths is at least $5(p-10)-3$. Each fixed position can again
lose at most four. Take an outside assignment attaining at
least this expectation after losses. Its highest block choice
gives a total at least $5p-16$. Interpolate between the two
outside assignments by flipping one free arc at a time. Each
step changes the outside cost by at most eight. The block
always supplies the translates of the required parity in
$[40,47]$, so the resulting intervals cover without gaps in
the even integers. At the high assignment also use the successive
extensions above. Their step sizes are at most eight, so again
the intervals cover. On the final extension we still have four
consecutive even totals at the top.

Now count marks of the ring available on **each** of these four
cycles. Of the $s-1$ internal rung joins of the chosen ring
arc, at most eleven are charged to the block and at most three
other joins touch the fixed positions. The rest are full. Each
of the added faces also uses its long rail since both rails
are traversed in an extension. This gives at least $m-16$
distinct marks, all different from the attachment marks.

At each such mark choose one exterior face. These are pairwise
disjoint and avoid $X_1,X_e$. A chosen face meeting $X_i$ for
$3\le i\le e-2$ would give a shorter path from its mark to
the last mark via $X_i,\ldots,X_e$. Only $X_2,X_{e-1}$ can
interfere. Each can meet at most five candidates, by its number
of contacts and disjointness of the candidates. We have at
least $m-26$ simultaneous detours, each increasing the length
by eight. Each is simple since the exterior face meets the
lift in just that one mark. Applying the detours to the top
four totals covers all even lengths up to at least
$$
 U=5p-16+4(m-s-1)+8(m-26)=12m+s+5e-228 .
$$
In particular if $U\ge2L$ a power of two is forced. But
$U-2L\ge9m-3e-260$. Avoidance implies (1).

For $p<12$, $s\le8$ and there are at least two consecutive
free exterior positions. Use the first positive extension and
vary those two exterior choices. The alternating sum of the
four costs is twice the intervening odd width up to sign, since
all one-position terms cancel. Thus both even residues modulo
four occur. Choose a length divisible by four. It is at most
$8p+8\le96$, counting each arc with its entering join.
There are at least $m-s-2\ge35$ further increments of four.
This gives 128, a contradiction. This proves (1) in all cases.

## When the exterior attaches only once

The following is a special case of the [four-path identity](terminal.md).
Here is a direct proof for finite simple
graphs. Suppose a graph is a union of cycles, starting with a
cycle through an edge $xy$ and adding cycles meeting the earlier
union in at least one edge. Suppose every vertex except $x,y$
has degree at least three, and $x,y$ have degree two. Then
**some simple $x$–$y$ path avoiding $xy$ has length other than
one modulo four**.

Delete $xy$. Order the vertices of the first complementary
path from $x$ to $y$. At each addition insert the internal
vertices of every new segment between consecutive old vertices
of that cycle, in order between its two ends in the existing
linear order, reversing the segment when needed. The ends are
distinct because the cycle shares at least one edge. Old
comparisons are unchanged. Direct all remaining edges forward.
Every internal vertex has an earlier and a later neighbor.
Hence each vertex is on a directed $x$–$y$ path.

Suppose all simple terminal paths have length one modulo four.
Directed paths from $x$ to any vertex then have a common length
modulo four, by appending a fixed directed suffix to $y$.
The resulting potential increases by one modulo four on every
directed edge. An internal vertex has at least two outgoing
edges or at least two incoming edges. The first internal vertex
of a directed terminal path has at least two outgoing edges
since $x$ has only one remaining neighbor and all vertices
are reachable from $x$. Likewise the last has at least two
incoming edges.

Choose an edge $u\to v$ from a vertex with two or more outgoing
edges to a vertex with two or more incoming edges, minimizing
the gap in the linear order. Such a transition must occur
along the path just considered. There is no other directed
path from $u$ to $v$, since it would have such a transition
with smaller gap. Take a directed prefix to $v$ entering by
another edge and a directed suffix from $u$ leaving by another
edge. They cannot intersect. Any common vertex would give
an alternative directed path from $u$ to $v$, including when
the vertex is $u$ or $v$. Join them by traversing $vu$ backwards.
This simple terminal path has length three modulo four since
the reversal adds two relative to the potential difference.
This proves the fact.

Now let $m\ge45$. Take a component of exterior faces meeting
the ring at only one mark $xy$. Its union consists of cycles
that can be added in the required order, by connectedness and
cubicity. Its intersection with the ring is exactly $xy$.
Away from $x,y$ every incident edge is present by coverage,
since any other face there would be in this same component.
At $x,y$ the ring uses two edges and the union uses the mark
and the third edge. Thus the fact applies.

Let $d$ be the length of the resulting terminal path. We claim
$d>9m-29$. If $d$ is even, use the even ring returns of the
[ring theorem](rings/README.md#separation-of-distinct-rings),
which cover $[2m+8,5m-12]$ in even steps. For the top four
even lengths, the original one-lap cycles before removing the
mark each use at least $(4m-18)/3$ marks. Indeed each long
rail adds two to the baseline $m$ and each switch adds three,
one mark in either case. At least $m$ marks besides $xy$ are
therefore available. Their exterior faces are disjoint and
outside this entire exterior component. By steps of eight the
combined lengths cover all evens from $d+2m+8$ through
$d+13m-13$. If $d\le9m-29$ this interval spans a factor two.

Otherwise $d$ is three modulo four. A chain of $j$ consecutive
ring faces gives a boundary cycle of length $4j+6$ using the
mark, for each $1\le j\le m-1$. At a rung mark take the rung
as the initial boundary, and at a rail mark take its face first.
The two rails on every face and the two boundary rungs form
this simple cycle. Removing the mark gives a return of length
$4j+5$. At each of the last two values of $j$ at least $m-3$
other long rail marks are available for the same exterior
detours. Thus all multiples of four from $d+9$ through
$d+12m-23$ occur. This again forces a power of two if $d\le9m-29$.

It follows that the exterior component supplies at least
$9m-29$ vertices off the ring, by the simplicity of the path.
It supplies at least $(9m-29)/8$ faces, since each new face
meeting the union along an edge adds at most eight vertices,
starting from $xy$.

## Simultaneous counting

For each ring and each mark take the exterior faces reachable
from that mark by at most $a(m)$ exterior faces, counting
the first face. These neighborhoods for different marks of the
same ring are disjoint even as sets of original vertices.
For $m<45$ this follows from the first-neighbor result. For
larger $m$, any meeting would connect two distinct marks by
at most $2a(m)<3m-86$ faces. Likewise the neighborhoods for
different rings are disjoint, by the [distance between rings](rings/README.md#extra-detours-on-both-returns).
Indeed $a(m)\le d(m)-1/2$ for the separation function there.
No neighborhood intersects another ring.

A neighborhood that reaches an exterior component attached
also at another mark contains an initial shortest path of
$a(m)$ faces. The first contributes eight vertices off the
ring and each later one at least six fresh vertices, since
nonconsecutive faces are disjoint and consecutive faces share
at most a three-edge path. The same count works for an exterior
component with just one attachment if the neighborhood has
not reached all of it. When the entire component is reached
use the terminal bound instead, since $9m-29\ge 6a(m)+2$
and $9m-29\ge8a(m)$ for $m\ge45$, using that $m$ is odd. For smaller orders just
use the initial exterior face.

Each ring thus accounts for $m$ original faces and $6m$
vertices, plus at least $a(m)$ faces and $6a(m)+2$ additional
vertices at each of $2m$ marks. Summing proves both bounds.
