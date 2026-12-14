# Missing turns on each individual ten-cycle

Let $G$ be a finite simple cubic graph of girth ten with neither
a 16-cycle nor a 32-cycle. A face means a simple ten-cycle. A
turn is an unordered pair of incident edges. It is missing if
no face uses that pair. Write $n$ for the order and $U$ for the
number of missing turns.

**Theorem (computer-assisted).** Each face $A$ contains the centers
of at least **four missing turns**, counting the turns themselves.
Every seven consecutive edges of $A$ include an edge belonging to
such a turn at one of its endpoints. Globally,
$$
                              U\ge n/6.
$$
The first two assertions also hold for a face whose ten vertices
are cubic in any subcubic graph of girth ten avoiding 16 and 32.
The first bound is sharp with this local degree hypothesis.

The local statements concern the actual vertices and edges on each
face. There is no hypothesis about nearby vertices lying outside
all eleven-cycles. This strengthens the global
[earlier estimate](../../boundary023/README.md). No minimality,
partition or order bound is needed.

## Why the contact test is exhaustive

Number the vertices of $A$ by the residues modulo ten. At each edge
$i,i+1$ there are two requests, one at either endpoint. The left
request asks for a face using the edge together with the edge leaving
$A$ at $i$. The right request asks for the same at $i+1$. The twenty
requests list exactly the turns centered on $A$ other than its own
ten turns, once each. These third edges leave $A$ by girth.

Any other face containing an edge of $A$ intersects $A$ in one
path. Indeed for every common vertex there is an endpoint of the
shared edge at distance at most four on $A$. The short arc to it
must be common to both cycles. A different shortest arc on the
other cycle, of length at most five, would give two distinct
paths with the same ends and total length less than ten. This
proves connectedness, and the intersection is proper. Its length
$k$ is at most five since the complementary arcs give a simple
cycle of length $20-2k$. The same cycle excludes $k=2$.

Thus a left request can be fulfilled by an exterior path from
$i$ to $i+k$ of length $10-k$, with $k\in\{1,3,4,5\}$, and a
right one by such a path from $i+1-k$ to $i+1$. The interiors
avoid $A$. If $k=1$ one path does both jobs. All exterior paths
are simple. Different paths may intersect arbitrarily.

Suppose at most three requests are missing. At most three edges
then have either request missing. At least three consecutive edges
have both requests met. Otherwise the at most three runs between
exceptional edges account for at most six ordinary edges, fewer
than the required seven. When there is no exceptional edge any
start works. Rotate to make edges $0,1,2$ ordinary. We also test
a run of seven ordinary edges by inspecting the census at the
seven-edge stage with zero misses.

[check.cpp](check.cpp) starts with $A$ alone, and processes pairs
of requests in this cyclic order. Its invariant for completeness
is that the current graph can be embedded into the supposed
example, with $A$ fixed, on at least one branch.

1. If a one-edge contact is already present, skip both requests.
   Otherwise try every way to realize such a contact. Keep a
   separate branch for an example with no one-edge contact here.
2. On that branch treat the two requests separately. For each,
   any existing longer contact of the specified form suffices.
   Adding extra paths for a request already met is unnecessary.
   Otherwise try each of the three possible longer contacts.
   Also try omitting that request at cost one when permitted.
   The first three edges do not allow omissions, and the total
   cost cannot exceed three. If omitted requests later become
   covered this does not invalidate the lower bound.
3. To add a path, every internal step can follow an existing edge,
   add an edge to any existing vertex outside $A$, or use a new
   vertex. For the last alternative, numbering by first appearance
   suffices. The final step uses the prescribed endpoint. A local
   visited set for this path ensures simplicity and places no
   constraints on intersections with previous paths. Each recursive
   branch undoes only the edges it added. The vertex array permits
   ten root vertices plus eight new ones for each of twenty requests.
4. Reject degree above three, duplicate edges and edges forming a
   cycle shorter than ten or of length 16 or 32. For a proposed
   edge the code enumerates simple paths of up to 31 edges between
   its ends in the existing graph, checking their length plus one.
   Such rejections persist in every supergraph. Every permitted
   step of a witness path in the example is among the cases above.
   The search therefore maintains the stated invariant.

The [exact census](counts.txt) gives the counts of surviving
branches after each number of processed edges, in order of costs
$0,1,2,3$. At seven edges the first column vanishes. At ten all
four columns vanish, proving both assertions. These are counts
of branches, with possible repetitions, and carry no graph
isomorphism claim.

## The global count

Write $k_v$ for the number of missing turns at $v$ and $S_v$ for
the number of faces through $v$. A face contributes at least four
when we sum the $k_v$ on it. Counting incidences yields
$$
                 0\le\sum_v(10k_v-4)S_v .
$$
For $k_v=0$, the three covered turns imply $S_v\ge3$.
For $k_v>0$, [at most five faces through a turn](../../boundary023/README.md#at-most-five-faces-through-a-turn)
gives $S_v\le5(3-k_v)$. Thus for $k_v=0,1,2,3$ respectively
the summand is at most $-12,60,80,0$. Each bound is at most
$72k_v-12$, so $72U\ge12n$. This proof uses only the five-face
lemma of the earlier argument. The local census does not need it.

## A sharp local example with simultaneous witnesses

[control.txt](control.txt) gives a simple graph on 52 vertices as
an edge list. The cycle $0,1,\ldots,9,0$ has all vertices cubic.
Exactly four of its exterior turns are missing, with centers
$4,5,8,9$ and respective neighbors on the face $3,6,7,0$.
The graph has 18 cubic vertices and **34 vertices of degree two**.

The [independent checker](control.py) traverses all simple cycles
by starting at their least vertex, forbidding repeats before
closure, and counting the orientation with smaller second than
last vertex. It verifies girth ten and absence of 16 and 32,
which here excludes every dyadic length. Of the 88 turns, 11
lie on no ten-cycle. Every turn lies on a 17- or 33-cycle and
also an 18- or 34-cycle. In particular **every missing turn lies
on both a 33-cycle and a 34-cycle**. Thus the two paths forced by
[the minimality test](../../boundary022/README.md) can exist at the
same power 32 simultaneously at all missing turns under these
local degree hypotheses. This graph does not have minimum degree
three.

From the repository root run

~~~sh
python3 research/boundary024/density/check.py
~~~

This rebuilds the C++17 enumeration in a temporary directory,
verifies its census and runs the independent Python control.
