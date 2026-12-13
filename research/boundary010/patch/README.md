# Pentagons with overlaps in a cubic minimum

The [periodic proof with resets](../shell/MIXED.md) now rules out
this whole configuration, even allowing one degree-two vertex. It
uses the local analysis below through the parallel-link test. The
rest of this note preserves an independent approach via coordinated
choices on a graph of constraints. Its numerical conclusions are
intermediate necessary conditions, superseded by the periodic proof.

Use case C of the [one-exception minimum](../../../docs/TERMINAL_SELECTION.md).
Let $B$ be finite, nonempty, cubic, triangle-free and without a simple
cycle of length $2^k$, $k\ge2$. Assume every smaller nonempty simple
graph of total degree deficit at most one contains such a cycle.
Here the deficit is $\sum_v\max(0,3-\deg v)$.

**Theorem.** Suppose every vertex of $B$ belongs to a pentagon. In
the union of all pentagons there must be at least eleven components
consisting of two pentagons sharing a two-edge path, and at least fourteen
components consisting of a single pentagon. In particular $|B|\ge148$.
There is a stronger local inequality below. The proof is a written
minimality argument with a small finite arithmetic check. No
bipartiteness of the exterior is assumed.

## The two pieces

If two distinct pentagons meet, the intersection contains an edge by
cubicity. It is connected. Indeed any two common vertices are joined
on each pentagon by a path of length at most two, unique in $B$ by
the absence of triangles and squares. Thus the intersection is a path
of length at most two, since a shared three-edge path leaves two
competing two-edge paths. Sharing just one edge would give an 8-cycle.
So the union of two intersecting pentagons is a theta $T$ with poles
$5,6$ and paths
$$
 5,0,6\qquad 5,1,2,6\qquad 5,3,4,6 .
$$
It is induced since its diameter is at most three. It has five
available contacts $0,1,2,3,4$, each with one edge out, as does a
single isolated pentagon $F$. Call $\{1,2\}$ and $\{3,4\}$ the two
rails of $T$.

Here are the possible numbers of **vertices** used by simple paths
inside a piece between distinct contacts. These are found by tracing
the paths in the displayed theta or around the pentagon.

| Row | Piece and contacts | Numbers of vertices |
|---:|---|---|
| 0 | $F$, adjacent | 2, 5 |
| 1 | $F$, nonadjacent | 3, 4 |
| 2 | $T$, one is 0 | 3, 4, 6, 7 |
| 3 | $T$, same rail | 2, 5, 6 |
| 4 | $T$, $13$ or $24$ | 3, 5, 6 |
| 5 | $T$, $14$ or $23$ | 4, 5, 7 |

A third pentagon meeting $T$ must exit it, since the only cycles
inside have lengths 5, 5 and 6. At least one internal edge is used
at each return because a contact has only one edge out. Two exterior
excursions would already cost at least six edges altogether, as each
excursion takes at least two edges. With one excursion, if the
internal path has $h$ vertices then $h\le4$ and the excursion has
$6-h$ edges. In every applicable theta row, $h+3$ is also available
when $h\le4$, giving a simple 8-cycle by the same excursion.
Thus the pieces $F,T$ partition $B$ under the covering hypothesis.

## The quotient and its exceptional cycles

Join pieces according to their external links. There are no loops
because both types are induced. Any two parallel links, together
with one path in each piece, give a cycle whose length is the sum
of the two vertex counts. Checking the table, the only combinations
avoiding both 4 and 8 are rows $0,5$ and $3,5$ in either order.
There cannot be three parallel links. For an $F$ this would require
three pairwise adjacent vertices. For a $T$ the allowed pairs
$12,34,14,23$ form a square, again containing no triple.

Consider any simple quotient cycle of dyadic length $n\ge4$ using
specified links, with no repeated piece. Its lift can have any
length in the sum of its rows, one choice per piece. These are
genuine simple cycles because the pieces are disjoint, the local
paths are simple and the specified links join their endpoints
in cyclic order.

**Arithmetic test.** Unless exactly one turn is of row 4 or 5 and
every other turn is of row 0, the sum contains $2n$ or $4n$.
In particular the only possible obstruction uses **just one**
theta and crosses between its rails.

Here is the reduction to the finite check. Subtract four from each
entry of each row. Three copies of any one row now admit total zero.
For each multiplicity at least six, repeatedly subtract three until
it lies in $\{3,4,5\}$. All smaller multiplicities stay unchanged.
This preserves the set of present rows and the residue of $n$
modulo three. The remaining size $m$ is at least four, since a
reduction leaves at least three terms and $3\nmid n$.

The [checker](check.py) tests all $0\ldots5$ multiplicities of the
six rows with $m\ge4$ and $3\nmid m$, using successive exact set
sums. Among 31,077 vectors only
$(3,0,0,0,1,0)$ and $(4,0,0,0,0,1)$ admit neither zero nor $-2m$.
Neither exceptional vector can come from extra copies of its single
theta row because a reduced multiplicity of one was already one.
If zero occurs, restore removed triples at zero to obtain $4n$.
If $-2m$ occurs then all rows used have an entry $-2$ since no
smaller entry exists. All removed terms can take $-2$ as well,
giving $2n$. This proves the test for unbounded $n$.

## Breaking every exceptional cycle simultaneously

The following operation constructs a smaller **simple** graph on
the pieces. Initially replace each parallel pair by a single edge.
The choice of which link represents it can be deferred until lifting
a cycle. At a theta with exactly one parallel pair whose two contacts
lie on the same rail, select the other rail. At every other theta
select one rail. We will correlate these choices below. Keep all the edges
between two $F$ pieces, between two
$T$ pieces, and all edges arising from parallel pairs.

For a **single** link from $F$ to $T$, call it exposed if its
contact on $F$ is adjacent on that pentagon to a contact leading
to another $F$ at which this incoming link is itself adjacent to a
link to a further $F$. Delete this link precisely when it is exposed and
its contact on $T$ belongs to the unselected rail. A contact at
0 always stays. There are no other deletions.

Any dyadic cycle of this smaller graph would lift. Indeed a cycle
with more than one theta or none passes the arithmetic test for
arbitrary representatives. In a cycle with exactly one theta,
choose the representative of each parallel pair there on the
selected rail. This is possible because the theta end of every
parallel $F,T$ pair has row 5. If any pentagon turn is nonadjacent
we are done. Otherwise both pentagons next to the sole theta turn
from its link to an $F,F$ link followed by another $F,F$ link,
since $n\ge4$. Hence each single
theta link used is exposed and goes to 0 or the selected rail.
The exceptional turn at the theta is impossible. The selection
therefore rules out **all** dyadic cycles in this smaller graph.

## Paying for the deletions

Each piece starts with five links counted with multiplicity.
A theta loses at most two degrees in simplification and deletion
combined. With no parallel pair this follows from the two contacts
on the unselected rail. With one parallel pair, its contacts are
either on opposite rails, leaving at most one further loss, or on
one rail. In the latter case the pair is between two thetas.
The deterministic rule then retains all single links. With two
parallel pairs all four nonzero contacts are used up.

At $F$ let $d$ count links to other pentagons. There is at most
one deficit unit and it can occur only in the following two cases.

* **A.** $d=1$, with a parallel pair occupying the middle two of
  the four consecutive contacts to thetas. Only the two ends of
  this run can be exposed. With no parallel pair the loss is at most
  two. With a pair touching an end, each such pair costs one
  degree but takes up at least one exposed position. Thus only
  the middle pair allows three losses. This requires both exposed
  single links to be deleted.
* **B.** $d=2$, with the two links to pentagons at nonadjacent
  positions, and three single links to thetas. All three singles
  must be deleted. If any of the three positions instead belongs
  to a parallel pair, their total cost is at most two. If the two
  pentagon links are adjacent then only the ends of the remaining
  run of three can be exposed, and any parallel pair there uses
  at least one end.

For $d=0$ there are no exposed contacts, so the loss is at most
two from simplification. For $d\ge3$ there are at most two theta
contacts in total. Call a pentagon **active** if it could have a
deficit for some choice of rails. Let $A,B_0$ count active pentagons
of the two displayed types. Each has a unique forbidden pattern on
two or three distinct free theta choices. Indeed each deleted link
is single, goes to a nonzero theta contact and specifies the rail
to be selected. The deterministic rule never deletes a single link.

## Correlating the choices

No two pentagons share two theta neighbors. Otherwise their quotient
square lifts, since it has two theta turns. Build a graph $L$ on
the free thetas, with one edge per active A joining the two thetas
in its forbidden pattern. This graph is simple by the square test
and has maximum degree at most four by counting nonzero contacts.
It is also square-free. A square of $L$ would expand to a quotient
8-cycle with four distinct thetas and four distinct pentagons,
and hence lift.

Choose a maximum matching of $L$, of size $m$. For each matched
edge toss one fair coin to select the rail of its first endpoint.
Set the second endpoint so that **exactly one** endpoint agrees
with the forbidden pattern. This makes both marginal distributions
uniform and eliminates this deficit. Toss independent coins for
distinct matching edges and for each unmatched free theta.
Every other active pentagon has its pattern on distinct independent
coins, by the same quotient square test. Its probability of deficit
is exactly $1/4$ for A and $1/8$ for B. Since the resulting graph
is nonempty, strictly smaller and dyadic-free for every selection,
minimality forces deficit at least two each time. Taking expectations
gives
$$
 2(A-m)+B_0\ge16 .
$$

We need only tiny matching bounds. All edges outside the matching
touch a matched endpoint. Each matched pair sends at most three
edges to unmatched vertices. Indeed, if both ends have unmatched
neighbors these must be one and the same vertex, to avoid an
augmenting path. If only one end has such neighbors its degree
bound gives at most three. Thus $m=1$ implies $A\le4$. For $m=2$,
if both pairs send at most two edges each to unmatched vertices
then $A\le8$, since their four matched vertices span at most four
edges by square-freeness. A pair sending three uses up the full
degree of one endpoint. Thus if one pair sends three and the other
at most two, there are at most two edges between the pairs, and
$A\le2+3+2+2=9$. If both send three then at most one edge joins
them, still giving $A\le9$.

It follows that $A+B_0\ge11$ and $4A+3B_0\ge44$. Indeed for
$m\ge3$ we have $2A+B_0\ge22$. For $m=2$ we have $2A+B_0\ge20$
and $A\le9$, and for $m=1$ we have $2A+B_0\ge18$ and $A\le4$.
For $m=0$ we have $A=0$ and $B_0\ge16$.

Each counted type A has a link to an
$F$ with two adjacent $F,F$ links, by exposure. Each counted type B
has two such links, since each of its $F,F$ links has a neighboring
single theta link that is adjacent to no other $F,F$ link. These
neighbors are outside both types, and each receives at most five
links. So there are at least $A+B_0+\lceil(A+2B_0)/5\rceil\ge14$
pieces of type $F$.
Each counted type A requires four nonzero theta contacts, two
from its parallel pair and two for the possible deletions. Each
counted type B requires three. These contacts cannot be shared
between pentagons. Writing $t$ for the number of theta pieces,
$4t\ge4A+3B_0\ge44$, so $t\ge11$. This proves the claimed lower
bound $5\cdot14+7\cdot11=147$ before rounding. Cubicity makes the order even, hence
at least 148.

Run `python3 research/boundary010/patch/check.py` from the
repository root to verify the contact table, parallel-link test
and bounded arithmetic. The probabilistic averaging and graph
reduction are written arguments. This does not exclude all patterns
of overlapping pentagons, or address arbitrary uncovered vertices.
