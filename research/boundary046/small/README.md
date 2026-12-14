# Small rooted cubic cores

**Theorem.** Let $Q$ be any finite connected simple triangle-free
cubic graph with $8\le |V(Q)|\le18$. Choose any root $v$.
Assign each vertex of $Q-v$ one of the four integer intervals
$$
            [1,1],\qquad[2,3],\qquad[4,7],\qquad[6,15].
$$
There is a simple cycle of $Q-v$ whose interval sum meets
$P=\{4,8,16,32,64\}$. Neither planarity nor any condition
on cuts is needed.

**Stronger conclusion for actual pieces.** In the
[four-piece construction](../../boundary045/branching/FOUR.md),
any placement and incidence choices on these rooted cores give
a simple cycle of length **4, 8, 16 or 32**. The only improvement
on the displayed intervals we use is that a 15 offers $[4,15]$
when the turn includes its distinguished singleton incidence.
In particular the incidence choices at all 7s are immaterial.

Each turn has available at least the stated common interval in
**vertices**, regardless of its incident pair. Every integer
between the sums of the two endpoints is attainable by increasing
one choice at a time. A simple core cycle visits disjoint pieces
once each, so concatenating their simple passages along the linking
edges gives a simple cycle whose edge length is exactly that sum.

A primitive cubic core other than $K_4$ is triangle-free, since a
triangle would have a three-edge boundary separating two shores
of order greater than one. The core order bound concerns $Q$
including $v$. The expanded graph can be much larger.

## The last obstruction is a count on induced six-cycles

Write $P_0=\{4,8,16,32\}$. The finite check gives the following
alternative whenever all common interval sums on cycles avoid
$P_0$ in the stated range of orders. Consider the family $\mathcal H$
of induced six-cycles in $Q-v$ using either six 15s or five 15s and
one 7. For each site $i$ of type 15 and each incident edge $e$ in
$Q$, let $h(i,e)$ count members of $\mathcal H$ using that edge.
This includes the possible edge towards $v$, with count zero.
Let $b$ be the number of members with six 15s. Then
$$
                     \sum_i\min_{e\ni i} h(i,e)> b .
$$
In particular the family is nonempty, and both possible common
intervals $[36,90]$ and $[34,82]$ contain 64.

For each actual placement let $e_i$ be the edge assigned to the
distinguished incidence of site $i$. A six-cycle with six 15s
can reach 32 if it uses at least two of these incidences, since
each lowers the minimum by two. One with five 15s and a 7 can
reach 32 with even one such incidence at a 15. If neither happens
then $\sum_i h(i,e_i)\le b$, contradicting the strict inequality.
This proves both conclusions for the remaining assignments.

### Simultaneous choices on any family of these six-cycles

Here is an order-independent way to see what would have to
happen for all members of $\mathcal H$ to miss 32 simultaneously.
The argument also works on any subfamily of the indicated
six-cycles in a cubic core, even without the induced condition.
Call a cycle with one 7 mixed, and call a visit to a 15 selected
when the cycle uses its distinguished incidence.

**Criterion.** One assignment of distinguished incidences makes
every attainable interval in this family miss 32 if and only if
its components under vertex intersection
are isolated cycles and pairs of all-15 cycles whose intersection
is a single path of positive length. In particular every mixed
cycle must be isolated.

Indeed an all-15 cycle can have at most one selected visit and a
mixed cycle none. These bounds are also sufficient, since at a
7 the minimum can drop by only one, leaving a mixed cycle with
no selected visit at minimum at least 33.

In a cubic graph two distinct intersecting simple cycles meet
in disjoint paths of positive length. At a common vertex the
two turns share at least one edge, and a common cycle component
would imply equality. At each endpoint of an intersection path
the turns differ, so if the site is a 15 at least one of the
two visits is selected. Two mixed cycles can share at most one
7 and thus would have a selected visit at some endpoint. A mixed
and an all-15 cycle together would need at least two selected
visits. Hence neither intersection is possible.

Two intersecting all-15 cycles $A,B$ must therefore meet in
one path. Its endpoints $a,b$ are their respective unique
selected vertices. If a third cycle $C$ meets $A$, it must
contain $a$ and thus meet $B$ too. Its own selected vertex $c$
is distinct from both $a,b$ and belongs to both cycles, hence
is internal on the common path. But $A\cap C$ is an
$a$–$c$ path containing $b$, so it includes the complementary
$a$–$b$ arc of $A$ and the $b$–$c$ segment of the common path.
Similarly $B\cap C$ includes the complementary arc of $B$
and the $a$–$c$ segment of the common path. Thus $C$ would
contain the whole union of $A,B$, impossible.

Conversely, at one endpoint of each paired path distinguish
the edge exclusive to the first cycle, and at the other endpoint
distinguish the edge exclusive to the second cycle. At all
remaining 15s used by this family there is just one turn in use.
Distinguish its omitted edge. All other incidences can be assigned
freely. This handles the family simultaneously, without imposing
any conclusion on other cycles of the graph.

## Why the lower bound matters

The only connected simple triangle-free cubic graph of order six
is $K_{3,3}$. The three neighbors of any root are independent
and each must use both of the two remaining vertices. The
[obstruction](../obstruction/README.md) survives at this order.

For clarity, $Q-v$ then has two degree-three sites $x,y$ and
three degree-two sites. Each cycle uses $x,y$ and any two of
the other sites. In terms of piece orders the only four-term
multisets missing $P$ are $1113$ and $1337$. This follows by
summing the four lower and upper endpoints over the 35
nonnegative count vectors summing to four. For fixed orders
at $x,y$ the permitted pairs from the other three sites use
only the following possibilities, listing unordered pairs.

| $x,y$ | Permitted pairs |
| --- | --- |
| $1,1$ | $1,3$ |
| $1,3$ | $1,1$ or $3,7$ |
| $1,7$ | $3,3$ |
| $3,3$ | $1,7$ |
| $3,7$ | $1,3$ |

All omitted rows have no possibilities. To satisfy all three
pairs one must use $1,3$ at $x,y$ and three ones elsewhere,
or $1,7$ there and three threes elsewhere. In the latter case
all three turns are used across the cycles at the 7. A turn
using its distinguished singleton incidence allows three
vertices in that piece, so the total $1+3+2+2=8$ is attainable.
The former case survives even with the exact turns.

## Exhaustive certificate

The computation uses [check.cpp](check.cpp) and
[counts.txt](counts.txt). The checker regenerates the whole
finite domain. It takes no graph catalog or solver result as
input. From the repository root run

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary046/small/check.cpp -o /tmp/small046
/tmp/small046 > /tmp/small046.txt
diff -u research/boundary046/small/counts.txt /tmp/small046.txt
```

The flag `--through-16` omits the last order for a quick check.
It does not verify the order-18 statement.

### Rooted generation and duplicates

The order $n$ is even by cubicity. Give the root number zero.
Process vertices in increasing order. At each step number all
as yet undiscovered neighbors consecutively in any order.
Connectivity ensures this reaches every vertex. Call the
result a discovery numbering.

In `generate`, vertices below $v$ have their final adjacency
lists. The discovered vertices are $0,\ldots,k-1$. For the
remaining neighbors of $v$ choose increasing labels $j>v$,
either already discovered or equal to $k$, advancing $k$ for
a discovery. This lists every possible completion in discovery
order. A full neighbor is unavailable. A common neighbor
would produce a triangle. These tests reject no valid numberings.
If the discovered list ends before all vertices have been
processed, the proposed graph would be disconnected. Reaching
$v=n$ produces a connected simple triangle-free cubic graph.

Compare numberings by the lexicographic order of their lists
of adjacency bit masks, comparing masks as unsigned integers.
Use the minimum list over all discovery numberings fixing the
root. It determines exactly one numbered graph per rooted
isomorphism class. Every transport fixing the root preserves
the set of discovery numberings, and every assignment can be
transported with that isomorphism.

The routine `smaller` tests for an earlier list. Its array
`order` gives the original label at each alternative position,
starting with the root. When processing an alternative row,
already discovered neighbors have known positions. The fresh
neighbors fill the next consecutive positions, so their order
does not affect the current mask. On equality try every
permutation of those new neighbors before the next comparison.
At a first difference only a smaller alternative rejects the
current graph. All rows are known at the final test.

There are two earlier tests, after original rows 3 and 7.
Stop a comparison inconclusively if either required row is
unfinished. A smaller result already witnessed on completed
rows persists in every connected completion, because none of
these rows can acquire a new edge. The tested alternative
prefix extends by arbitrary discovery choices. Thus these
early tests never discard a minimal numbering.

### Cycles and interval assignments

For each retained numbered graph, `walk` starts at every
nonroot vertex $s$ and extends simple paths that never use a
smaller vertex. A path on at least three vertices ending at
a neighbor of $s$ closes to a simple cycle. Continue extending
even at a possible closure. Every simple cycle avoiding the
root occurs, starting at its minimum vertex. Store only the
set of vertices, since the four common intervals do not
depend on which turn was taken. The per-graph stamp eliminates
repeats of exactly this set.

The array `site` is a permutation of the nonroot vertices
represented by single bits. Its greedy ordering only changes
the cost of the check. The list `last[k]` contains precisely
the cycles for which position $k$ is the last vertex to be
assigned. The table `choices` records all permitted labels
for the last vertex, given the counts of earlier labels on
that cycle. It adds the endpoints and tests the four powers in $P_0$
directly. The recursion `assign` intersects these masks over
all cycles finishing at this position and tries every remaining
bit. Every assignment avoiding $P_0$ under the common intervals
therefore reaches the completed-assignment test in orders 8–18.

The routine `tooManyTurns` verifies the strict inequality.
It keeps only the indicated six-vertex sets with induced degree
two everywhere. Each was already the vertex set of a simple
cycle, so the induced edges are exactly its six edges. The two
entries incremented at each visited 15 record its two incidences
on this member of $\mathcal H$. The minimum is taken over all
three neighbors in the original graph. If an assignment passes
the first test and fails the strict inequality, the search on
that graph stops. For $n\ge8$ this throws an error.

Masks have at most 18 vertex bits, with bit 18 also used as
a bound or score. There are fewer than $2^{18}$ stored cycle
sets, so every ordering score is below $2^{36}$. Counters
and scores use unsigned 64-bit integers. The six-cycle incidence
totals are bounded by $6\cdot2^{18}$ and fit in signed 32-bit
integers. The column
`generated` counts completions after the two early comparisons
and before the full one. The column `canonical` counts rooted
isomorphism classes. The `assignments` column counts recursive
calls including partial assignments. The `six-rejections` column
counts complete assignments ruled out by the strict inequality.
The last column counts
graphs with at least one surviving assignment. It is one at
order six and zero at every subsequent order through eighteen.
