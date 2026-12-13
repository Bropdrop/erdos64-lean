# One vertex of arbitrary degree on the pentagons

**Theorem.** Let $G$ be finite, simple, nonempty and triangle-free.
Suppose every vertex lies on a pentagon, and all vertices except
possibly one vertex $h$ are cubic. Then $G$ has a simple cycle of
length $2^k$ for some $k\ge2$. No upper bound is imposed on $d(h)$.

Assume there is no such cycle. We use the row numbers, paths and
arithmetic of [the mixed proof](MIXED.md). In particular weight is
the number of vertices used by a simple internal path. The new issue
is that two pentagons may meet at $h$ alone.

## Grouping all the pentagons around the exceptional vertex

Pentagons are induced and have unique shortest arcs, as in MIXED.
Two different ones meeting at a vertex other than $h$ share an edge
by cubicity there. Their intersection is connected and must be a
two-edge path by the same argument as before. The union is the
induced theta $T$ with paths $5,0,6$ and $5,1,2,6$ and $5,3,4,6$.
It is induced since its diameter is at most three and there are no
triangles or squares.

First take any such $T$ containing $h$ as a **contact**, that is,
a vertex of degree two within $T$. No further pentagon meets it
except possibly at $h$ alone. Indeed a single outside excursion
between distinct contacts can be closed to an eight-cycle as in
MIXED. Two excursions cost at least four edges and would have to
be consecutive at $h$, the only vertex allowing two outside edges.
Their other endpoints would be distinct contacts reached from $h$
by two-edge paths outside $T$. Each would need distance at least
three from $h$ inside $T$, by the absence of triangles and squares.
At most one contact has this property, by inspection of the three
theta paths. Three excursions cannot fit. This proves the claim.

Set these pieces aside. Every remaining pentagon through $h$ can be
written
$$
 h,x,a,b,y,h .
$$
Each used neighbor $x$ of $h$ has a unique associated vertex $a$.
Indeed two pentagons through $hx$ would have to share two edges.
If the second common edge were at $h$, the union would be a theta
with $h$ as a contact, already handled. Thus the second common
edge is $xa$. The vertices $a$ are not neighbors of $h$ and are
distinct for different $x$ by the absence of triangles and squares.

Form an auxiliary graph on these $a$ vertices by putting an edge
$ab$ for each displayed pentagon. Its maximum degree is two since
each $a$ has its neighbor $x$ as well. A simple path of four edges
would close via the two disjoint spokes to $h$ to give an eight-cycle.
There is no triangle or square, hence no cycle at all. Each component
is a path $a_0,\ldots,a_m$ with $1\le m\le3$. The corresponding
piece consists of that path and the spokes $h,x_i,a_i$.
There can be no extra internal edge. An edge between $x_i,x_j$
would make a triangle, an edge $x_i a_j$ for $i\ne j$ a square,
and any further edge between the $a_i$ would already be recorded.

If $m\ge2$, every constituent pentagon belongs to a theta formed
with the pentagon on a neighboring outer edge. A pentagon avoiding
$h$ cannot meet such a theta and leave it. Its excursions cannot
use $h$, so the usual contact argument of MIXED applies. No such
pentagon lies within the theta either. For $m=1$ a pentagon avoiding
$h$ and meeting this one would have made a theta with $h$ as a
contact, already handled. Thus $m=1$ gives a single $F$.

Call the pieces found so far the branches at $h$. They are disjoint
except at $h$ and include all pentagons meeting them away from $h$.
Their union will be the initial piece $H$. All remaining vertices
are partitioned into ordinary pieces $F,T$ by MIXED. A contact of
a branch, other than $h$, means a vertex of degree two within it.

There are **no links between branches away from $h$**. For each
contact the available weights to $h$ include one of
$$
 A=\{2,5\},\quad B=\{3,4\},\quad C=\{3,5,6\},\quad D=\{4,5,7\}.
$$
This follows from the rows at $F,T$. In a spoke piece, every contact
lies on a pentagon through $h$, giving $A$ or $B$. Use $A$ exactly
at neighbors of $h$. A link between different branches would close
with length equal to the sum of two weights minus one, since $h$
is counted twice. Two $A$ contacts give a triangle. Every other pair
allows length four, five or eight by substitution. A pentagon of this
kind would meet both branches away from $h$. Squares and
eight-cycles are forbidden. This proves the assertion. In particular each contact
other than $h$ has an external link out of $H$.

## Starting links and returns to the initial piece

Choose the first link out of $H$ from a contact $p$ among the
following candidates, all of which allow $B$ to $h$.

| Starting branch | Candidates |
|---|---|
| $F$ | Either nonneighbor of $h$ |
| $T$ with $h=0$ | Any of $1,2,3,4$ |
| $T$ with $h=1$ up to symmetry | $0$ |
| Spokes with $m=2,3$ | $a_0$ |

Use the usual path rules beginning at $v_1$ after $v_0=H$.
Consider a return to $H$ at length $t\ge2$ of the path of pieces.

Within the starting branch, including a return at $h$, the closing
weights include an ordinary row. For the spoke pieces the following
table gives the rows from $a_0$ to $x_0,\ldots,x_m,a_m$ in order.
For the return to $h$ they also give the weights $3,4,5$.
The [checker](hub.py) verifies the paths directly.

| $m$ | Rows |
|---|---|
| 2 | 3, 2, 5, 4 |
| 3 | 3, 2, 5, 5, 5 |

A closing row other than 0 always succeeds. In the MIXED exception
table a closing 4 requires three initial row 0 turns, impossible
since the run rule would mark the third. A closing 1 requires
either row 1 within the first two turns or two row 1 turns in the
first five, also impossible by the rule. Thus the only possible
ordinary exception is a closing row 0 in an initial $F$.

For a return in a **different** branch, use $B$ from $p$ to $h$ and
one of $A,B,C,D$ from $h$ to the other contact. The resulting
closing weights, subtracting one for the common vertex, contain
respectively row 5, the set $E=\{5,6,7\}$, the same set $E$, or
$J=\{6,7,8,9,10\}$. All these internal paths are simple.
For $2\le t\le13$ the [exact arithmetic check](hub.py) tests both
$E,J$ against all multisets satisfying the two count inequalities
in MIXED. Of 3,218 tests the only failures are $E$ with 00011 or
00113, each requiring two row 1 turns within the first five.
For $t\ge14$ the interval argument there works because the gaps
are at most three and the closing maximum minus twice the closing
minimum is at least $-3$. Explicitly its final difference is at
least $t-3b+d-3-2s$, with $b,d$ the counts of rows 1 and 3 and
$s=0,3,6$ the lower increment in that argument. For $s=0$ use
$t-3\lceil t/4\rceil\ge2$, for $s=3$ use $b\le1,d\ge1$ and for
$s=6$ use $b=0,d\ge2$. This gives at least $-1$ throughout.

Consequently if a longest permitted path starting with the chosen
link has $t\ge2$, the endpoint proof of MIXED applies. Any allowed
link to $H$ that could fail must actually return to the starting
$F$ in row 0, so it behaves just as a link to that ordinary $F$.
All other pieces are ordinary, and all parallel tests or shorter
rings in that proof use only those pieces and possibly this $F$.
Thus no such maximum is possible.

## Getting beyond the first step

It remains to guarantee some choice extending past $v_1$. At a
theta $v_1$ there is always a row 2 exit. This cannot lead to $H$
by the parallel test for ordinary rows or by $3+5=8$ for $E$ and
$6+10=16$ for $J$. At $F$ the two exits use row 0. Either one
returning to $H$ must use closing row 5 in the starting branch or
an $A$ contact in another branch. Indeed row 0 paired with any
other ordinary row allows four or eight, and both $E,J$ allow
$2+6=8$.

If there is a spoke piece with $m\ge2$, use its $a_0$. To $h$ it
also allows weight five, so a return via $A$ in another branch
allows $5+2-1=6$ as closing weight and is impossible. Within the
piece all listed contacts except possibly $x_2$ allow weight six
from $a_0$, as checked by the same path enumeration. Thus at most
one of the two exits can return to $H$.

Otherwise let $f$ count single $F$ branches, $u$ count thetas
with $h=0$ and $v$ count the remaining thetas. There are $2f+v$
contacts of type $A$. Suppose every candidate fails to extend.
Each of the $2f+v$ candidates from single pentagons and thetas with
$h\ne0$ then arrives at an ordinary $F$ whose two neighboring
contacts both link to $A$ contacts. There is no row 5 return in
its own branch by the choice of candidate. Each of the $4u$ other
candidates requires at least one such neighbor, since there is
at most one row 5 contact in its own branch.

Each $A$ contact has just one external link. If it goes to an
ordinary $F$, its endpoint has only two neighbors on that pentagon,
so it can account for at most two candidate incidences. Thus
$$
 2(2f+v)+4u\le2(2f+v).
$$
This forces $u=0$ and equality. Now on every ordinary pentagon
receiving a candidate, the two neighbors of each candidate endpoint
are $A$ endpoints, and the two neighbors of each $A$ endpoint are
candidate endpoints. The two types are disjoint. This would alternate
two types around an odd cycle. The contradiction supplies the
required extension and proves the theorem.

Run the checks from MIXED and additionally
~~~sh
python3 research/boundary010/shell/hub.py
~~~

This written result permits one exceptional degree. It does not
establish the assertion for several vertices of unbounded degree
with overlapping pentagons.
