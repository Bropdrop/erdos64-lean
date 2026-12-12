# What the matching constraint cannot force on its own

For a nonempty matching $M$ of edges lying on no triangle, call a simple
cycle $C$ a **witness** if

$$
 |C|=2^k+t,\qquad t=|E(C)\cap M|,\qquad 0<t<2^k,\qquad k\ge 2
$$

and no chord of $C$ belongs to $M$. The last requirement ensures that
contracting $M$ sends $C$ to a simple cycle of length $2^k$. Each
matched edge on the cycle identifies just one consecutive pair, and no
other identifications of cycle vertices take place.

A proposed way to reach a contradiction is to select an $M$ with no such
witness. There are three limitations on sufficient hypotheses for this
selection. In each example **every** admissible nonempty matching has a
witness, simultaneously including all qualifying cuts. The examples have
actual dyadic cycles. They leave the minimal-counterexample case open.

* The [finite certificate](matching.txt) below works on a simple cubic,
  triangle-free, Hamiltonian graph with no C4 or C8. It has a matching
  cut, a C16 and the neighborhood witnesses at every vertex.
* For any fixed cutoff, the cubic construction below avoids every dyadic
  cycle up to that cutoff. It has triangles and nonempty matching cuts.
* The [high-girth argument](HIGH_GIRTH.md) dispenses with the triangles.
  It gives minimum degree at least any fixed constant, with all witnesses
  of gap one and neighborhood witnesses through **every** turn. The degree
  need not be three and there are no nonempty matching cuts.

## A triangle-free cubic example

Use the 34-cycle on vertices 0 through 33 and add the following chords.

    0-23  1-27  2-25  3-18  4-32  5-10  6-12  7-30  8-21
    9-14  11-31  13-26  15-19  16-22  17-33  20-29  24-28

This example was found by varying a chord matching and rejecting short
cycles. It makes no assertion about smaller orders or other graphs.
An explicit C16 is
$0,1,2,3,4,5,6,7,8,9,14,13,26,25,24,23$ with closing edge to 0.
The [independent checker](verify.py) verifies the graph, exhausts simple
paths up to ten vertices to check the excluded lengths 3, 4 and 8, finds
a pentagon whose boundary is a matching cut and verifies through each
vertex a C6 or C10 meeting its neighborhood in just its cycle neighbors.

### Coverage and format

Number the 51 edges in lexicographic order starting at zero, smaller
endpoint first. Each row of the certificate is a hexadecimal bit mask for
a partial matching $A$, then a list of vertices in cyclic order (implicit
final return). The checker verifies that $A$ is a matching, that each
listed cycle is a witness for $A$ with quotient length four or eight and
that all required children exist.

The roots are all singleton edges. At a row let $C$ be its cycle. For
every additional edge $e$ with both endpoints on $C$ and neither covered
by $A$, there must be a row for $A\cup\{e\}$. This includes chords.
Every matching extending $A$ either still has the listed witness or
contains one of those children. Indeed, if there is no such additional
edge, neither the number of marked cycle edges nor the absence of marked
chords can change. Induction on the number of uncovered vertices now
certifies all extensions, since each step covers two more vertices.
The argument includes every matching cut, where the parity constraint
makes the number of marked cycle edges even.

Run from this directory with Python 3.10 or newer, standard library only.

~~~sh
python3 verify.py
python3 generate.py
python3 verify.py
~~~

The first command checks the stored certificate. The [generator](generate.py)
uses [the explicit adjacency lists](g34.json), chooses witnesses with few
required children and deterministically regenerates 2,891 rows. It accepts
a cycle length cap in its `prove` function. Failure to find a witness
at a smaller cap only concerns cycles up to that cap. The checker uses
no generator imports and rejects unknown, duplicate or missing rows.
This computation is outside the Lean audit.

## A cubic family for every finite cutoff

Start with $K_{3,3}$, of girth four and with each edge on a four-cycle.
Repeat the following operation. On vertices $(v,s)$ where $s$ is a bit
vector indexed by base edges, lift a traversal of an edge by toggling just
its own bit. Take any connected component. This is the edge-bit construction
also used in the [earlier cover argument](../../boundary005/thirteen/README.md).

If the base has girth $g$ and each edge lies on a $g$-cycle, the next
graph has girth $2g$ and every edge lies on a $2g$-cycle. Indeed,
projection of a simple cycle is nonbacktracking and uses each traversed
base edge at least twice by bit parity. Its support contains a cycle,
hence at least $g$ edges. Conversely two turns of a base $g$-cycle lift to
a simple $2g$-cycle through any prescribed lift of one of its edges. The
two visits to each base vertex have opposite bits on all cycle edges.

After $r\ge1$ steps let $m=4\cdot2^r$ be the girth. Replace each vertex
by a triangle with one external edge at each corner, preserving the three
original incidences. In this simple cubic graph all edges outside triangles
are precisely the external ones. Every nontriangle simple cycle crosses
the cut of each visited triangle twice, as there are only three exits.
Consequently it traverses one path in each visited triangle, and projects
to a simple base cycle. Its length is at least $2m$ and this bound is
attained by direct one-edge connectors on a shortest base cycle.

Choose any nonempty subset $M$ of external edges. It is a matching.
A marked edge projects to an edge on some base $m$-cycle. This cycle
is chordless by shortestness. Suppose it uses $t$ marked edges.
At any $t$ of its $m$ triangles take the two-edge route instead of the
direct connector. The lifted cycle is simple of length $2m+t$, and no
marked chord can occur since one would project to a base chord. This
is a witness with $2^k=2m$. A nonempty matching cut is available, for
example the three exits of one triangle. Also, through any vertex one
can take the base cycle of its external edge, using two detours elsewhere.
This gives length $2m+2$ without visiting the vertex's third neighbor.

## A small variant on 30 vertices

Take the Petersen graph in the model of two-element subsets of a
five-element set, adjacent for disjointness. Replace each vertex by a
triangle as above. The base is cubic of girth five. Indeed three pairwise
disjoint pairs are impossible, two distinct pairs have at most one common
neighbor, and a pentagon exists. In fact each edge is on four pentagons.
For adjacent pairs $12,34$, the other neighbors of the first are $35,45$
and of the second $15,25$. Each of the four choices across these lists
shares the element 5, giving a unique common neighbor disjoint from their
union. Thus there are $15\cdot4/5=12$ pentagons. Every edge is also on
an eight-cycle, by permutation symmetry and the example
$12,34,15,23,14,25,13,45$.

The 30-vertex cubic graph avoids C4 and C8 by the projection argument
and has a C16 by using direct connectors on that eight-cycle. Mark any
nonempty subset $M$ of external edges. If some base pentagon uses
$t\ge2$ marked edges, use $t-2$ detours on it to get length $8+t$.
There are no marked chords since the pentagon is induced.
Otherwise counting pentagons gives $4|M|\le12$. Take a base eight-cycle
through a marked edge, with $1\le t\le3$ marked edges on the cycle.
At most $2(|M|-t)$ of its eight triangles are incident with an off-cycle
marked edge. Choose $t$ detours away from these triangles. The resulting
cycle has length $16+t$ and no marked chord, since off-cycle marked
incidences are omitted. This covers every admissible matching.
