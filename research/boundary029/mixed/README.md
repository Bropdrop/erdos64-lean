# Triple edges have components of length at most three

Let $G$ be finite, nonempty, simple and cubic of girth ten,
with no simple cycle of length 16 or 32. Count **all** simple
ten-cycles as faces. Assume every edge has multiplicity at least
one and at most three in this count. Call the three unordered
pairs of incident edges at a vertex its turns. Their counts,
sorted, have pair sums equal to the three edge multiplicities,
so the possibilities are

| Type | Turn counts | Edge counts |
|---|---|---|
| A | 0,1,1 | 1,1,2 |
| B | 0,1,2 | 1,2,3 |
| C | 1,1,1 | 2,2,2 |
| D | 1,1,2 | 2,3,3 |

**Theorem (computer-assisted).** Every component containing an
edge in the graph of triple edges is one of the paths
$$B-B,\qquad B-D-B,\qquad B-D-D-B.$$
Every double edge at D ends at B. In particular D vertices
inject into B vertices along double edges. These statements
allow all four types simultaneously. They strengthen the
[earlier path and cycle description](../../boundary028/triple/README.md)
when all faces are counted.

## Four faces through a D vertex

Two different meeting faces share an edge by cubicity. They
intersect in a single path by the
[girth argument](../../boundary027/rim/README.md). Its length
is at most five by girth, and length two would give a 16-cycle
on the complementary arcs. No turn occurs three times by
the table.

At D, let $A,B$ be the two faces using both triple edges.
Write their shared path as $0,1,\ldots,k$ and call it the
stem, with $k=3,4,5$. Their complementary paths $P,Q$ from
0 to $k$ have length $10-k$. The D vertex is internal on
the stem. Write $X,Y$ for the other two faces through this
vertex. They use its double edge together with the preceding
and following stem edges respectively. Their intersection
begins here and has length $r$. It cannot have length five.
Indeed then $X,Y$ belong to a theta of three five-edge rails,
with this vertex a terminal. By the
[rail lemma](../../boundary028/theta/README.md#the-multiplicity-three-case)
every exterior face meets the theta in only one edge, which
cannot be incident to a terminal. Thus both $A,B$ would
have to be the same third constituent face, impossible. Thus $r=1,3,4$.

There are two positions up to reversal.

* **Middle.** For $k=4,5$ consider position 2. In both
  directions $X,Y$ must leave immediately after the stem
  edge they use. Continuing would use a turn already covered
  twice. Their intersections with both $A,B$ are thus single
  edges. Write $t=0$ for this case.
* **Side.** At position 1, $Y$ leaves immediately at 2 as
  above. The face $X$ continues at 0, say on $P$. Write $t$
  for its overlap length with $A$, including the first stem
  edge. Its overlap with $B$ consists of that edge alone.
  Neither $k$ nor $t$ can be five by the rail lemma, since
  in that case the other overlap with $A$ would have to be
  a single edge or five. If both were five then all three
  faces would be in the same rail theta, contradicting the
  single-edge meeting of $B,X$. Hence $k,t\in\{3,4\}$.

All pairwise intersections have now been specified. In
particular $X,Y$ meet outside the stem along their shared
path starting at the D vertex and nowhere else. These facts
fix the union of the four faces up to isomorphism.

When $k=t=4$, take the remaining six edges of $X$ together
with edge $10$, all of $Q$ and the last three edges of $P$.
This is a simple 16-cycle. When $t=r=3$, the remaining
portion of $A$ outside the four-edge segment on $X,Y$
has length six. Join it to the four remaining edges of $X$
and six of $Y$, omitting their common path. The result is
again a simple 16-cycle. In both constructions simplicity
follows from the exact intersections.

## The finite exclusions

[check.cpp](check.cpp) rules out the following seven rows.
The numbers after the bar count recursive calls from zero
requests through the last request. These count labeled
construction histories, with no isomorphism claim.

~~~
k t r
4 3 1 | 1 4 14 10 9 9 3 0
4 3 4 | 1 4 13 6 3 3 2 1 1 0
3 3 1 | 1 3 8 10 4 3 0
3 3 4 | 1 3 5 2 5 2 1 1 1 1 1 1 1 1 1 0
3 4 1 | 1 6 17 10 8 8 8 0
4 0 1 | 1 6 7 0
5 0 1 | 1 3 5 0
~~~

Start with the stem numbered from zero. Assign consecutive
fresh numbers to the interiors of $P$, then $Q$. Give the
next number to the end of the shared $r$-edge path from D.
Append the interior of this path, then the interior of the
path of length $9-r$ from its end back to the next stem
vertex along $Y$. Finally append the interior of the rest
of $X$. In a middle case this has length $9-r$ and ends
at 1. In a side case it has length $10-t-r$ and ends at
position $t-1$ on $P$ from 0, vertex number $k+t-1$.

The request lists in `main` use only vertices of this initial
graph. Each request requires a third edge on a face. If its
vertex already has degree three the search continues. Otherwise
start a ten-cycle from this vertex along either known edge,
reserving the new third edge for closure. Before closure the
next vertex may be an unvisited neighbor, another unvisited
existing vertex joined by a new edge, or a fresh vertex.
Number fresh vertices by first appearance. The final step
adds the desired third edge returning to the root. Every path
is simple before closure. At most eight fresh vertices per
request suffice. Each new edge made in a completed step lies
on the constructed face, so skipping a degree-three request
is valid.

Before adding an edge enumerate simple paths of length at most
31 between its ends. The new cycles of interest are exactly
these paths with the new edge. Reject lengths below ten, 16
and 32. Record each new ten-cycle on all ten of its edges and
reject multiplicity above three. These counts include faces
not deliberately constructed. They are restored on backtracking.
A requested face cannot follow an already saturated edge,
since the required closing edge is absent so this face has
not yet been counted. A degree-two vertex whose incident
edge is already saturated cannot be completed. All three
faces use both edges there, leaving no way to cover the third.

Thus every genuine realization would retain at least one
branch through all requests. The checker throws if such a
branch survives the stated tests. Replay from the root with

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary029/mixed/check.cpp -o /tmp/mixed29
/tmp/mixed29
~~~

## Reading off the components

Every surviving row has $r=3$ or $4$. The neighbor along the
double edge at D therefore has a repeated turn using that
edge. Only B has this property.

No side position on a four-edge stem survives. For a middle
position on that stem, both neighboring vertices on the
stem have repeated turns and cannot be D, hence both are B.
On a five-edge stem, positions 1 and 4 are B for the same
reason. Only positions 2 and 3 can be D.

On a three-edge stem the only surviving side cases have
$t=4$ and $r=3,4$. The adjacent terminal 0 lies at the
first internal position of the four-edge overlap of $A,X$.
It therefore has type B. Reversing gives the same conclusion
at the other end if its adjacent internal vertex is also D.

Only B and D are incident to triple edges, with respective
degrees one and two in that subgraph. The preceding list
shows that each D has a B neighbor there. Hence no cycle
component or path with three consecutive D vertices is
possible. This proves the theorem. The argument does not
exclude the surviving rows, eliminate type C, or force
a dyadic cycle in every graph with multiplicities at most
three.
