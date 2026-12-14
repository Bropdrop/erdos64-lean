# Four passage intervals on a cubic plane core

**Theorem.** Every nonempty finite simple planar subcubic graph of
total degree deficit at most one contains a simple cycle of length
**4, 8, 16, 32 or 64**. Here the deficit is the sum of $3-\deg(x)$
over all vertices. In particular this applies to every nonempty
finite simple cubic planar graph.

The [four-piece reduction](../../boundary045/branching/FOUR.md)
with $P=\{4,8,16,32,64\}$ reduces this to the following statement.
The new ingredient is a computer-assisted proof for arbitrary
placements of all four types, extending the
[two-type argument](../../boundary045/inflate/README.md).

**Core statement.** Let $Q\ne K_4$ be a finite simple 3-connected
cubic plane graph in which every three-edge cut isolates one vertex.
Delete any specified vertex $v$. Give each remaining vertex any
one of the following integer intervals, in order of type
$0,1,2,3$.
$$
        I_0=[1,1],\quad I_1=[2,3],\quad I_2=[4,7],\quad I_3=[6,15].
$$
Some simple cycle in $Q-v$ has interval sum meeting $P$.

These intervals count **vertices** on passages, including both
ends. They work for every pair of available incidences in pieces
of order $1,3,7,15$ respectively, by the reduction. Every integer
in a sum of integer intervals is attainable by independent choices,
since one can start at all minima and increase one term at a time.
The simple core cycle uses each visited piece once. Replace its
visits by the chosen simple passages, keeping one joining edge per
core edge. The pieces are disjoint, and at a singleton the two
joining edges simply meet at its vertex. The result is a simple
cycle whose edge length equals the sum of the passage counts.
Thus the core statement contradicts exactly the conclusion of
the reduction in any proposed counterexample.

## The two costs of a cut

Use the sphere dual triangulation $D$ of $Q$. As in the
[dual proof](../../boundary045/planar/README.md#the-dual-and-its-small-patches),
it is simple, has minimum degree four, every three-cycle is facial
and each vertex has a chordless cycle of neighbors. Label each
triangular face by the type of the corresponding vertex of $Q$,
assigning the face for $v$ type zero. Let $B$ be the three vertices
of this last face, and call all vertices outside $B$ interior.

For a dual vertex $x$ let $S(x)$ be the sum of its incident face
intervals. For a dual edge $e$ let $T(e)$ be the sum on its two
incident faces. Treat intervals as **pairs** and perform additions
and subtractions coordinate by coordinate. For a nonempty set $X$
of interior vertices put
$$
              J(X)=\sum_{x\in X} S(x)-\sum_{e\in E(D[X])} T(e).
$$
A face meeting $X$ in $j$ vertices contributes $j-\binom j2$
times its interval. This counts each face of the cut exactly once,
including when two of its three vertices lie in $X$.

Use only sets $X$ inducing a tree, or a center with a consecutive
run of neighbors up to and including its entire wheel. Both shores
are connected. Indeed the triangular faces on $X$ together with
its induced edges and vertices form a tree or a closed disk,
by the chordless neighbor cycle. A curve joining surviving vertices
in its complement can be taken to cross edges transversely, avoiding
intermediate vertices. Each crossed edge has a surviving end,
and the surviving vertices of any traversed triangular face are
mutually adjacent. This gives the required walk in the complement.

Consequently the crossed primal edges form one simple cycle avoiding
$v$. At every primal vertex the number of crossed edges is zero
or two. Each cycle formed this way separates the sphere and its
crossed dual edges disconnect $D$. Since both shores are connected,
the entire cut is inclusion-minimal and only one cycle occurs.
Its interval sum is $J(X)$.

Assume the core statement fails. Every cut just described must
then have $J(X)$ disjoint from $P$.

## Labels and charges

The label of an interior vertex is the four-tuple of counts of
its incident face types, with degree $d$ their sum. At degrees
four through thirteen keep precisely the labels passing the
singleton test $S(x)\cap P=\varnothing$. Number these from zero
in increasing degree and then lexicographic order. There are 290
labels, with the first 18 having degree at most six. Call vertices
with these first 18 labels **small**. Give every interior vertex
of degree at least fourteen and every boundary vertex the common
label 290, called the wildcard. We skip every cut test containing
a wildcard vertex in its chosen set.

Start each interior vertex with charge $d-6$. The
[certificate table](rules.h) uses units of $1/348107760$.
Interpret its signed amounts in these units throughout. At every
interior vertex with $7\le d\le13$, let $c_t$ be its counts and
$\sigma_t,\tau$ the four shifts and the extra entry for its
label, all zero for unlisted labels. At each incident triangular
face of type $u$, allocate
$$
            \frac{d-6}{d}+\sigma_u-
              \frac{\sum_t c_t\sigma_t}{d}+\tau(5e-3),             \tag{1}
$$
where $e=1$ when the other two vertices both have the label
$(4,1,0,0)$ and is zero otherwise. Split this allocation equally
among the small vertices of the face, leaving it unspent if
there are none. The installer checks nonnegativity and exact
divisibility for all these payments, and $\tau\ge0$.

The shifts cancel around the vertex. To bound the extra term,
**five consecutive neighbors of label $(4,1,0,0)$ are impossible**.
Such vertices have degree five, each incident to exactly one
type-1 face and four type-0 faces. Among three consecutive ones
a type-1 face must occur on one of their two path edges. Otherwise
their induced three-vertex path gives interval
$[3\cdot6-4,3\cdot7-4]=[14,17]$, containing 16. Consecutive
path edges cannot both have such a face, by uniqueness at the
middle vertex and nonadjacency of the two ends. Among four
consecutive ones, two such path edges would give
$[4\cdot 6-8,4\cdot 7-10]=[16,18]$, again forbidden.
Thus in four consecutive ones the middle edge is the unique
one with a type-1 face. Applying this to overlapping runs of
four rules out five. These are all legitimate interior path
tests even when other neighbors are on the boundary.

A run of $j\le4$ such neighbors contributes $j-1\le3(j+1)/5$
special angles. Count the first different neighbor after the
run with it. These groups are disjoint, so there are at most
$3d/5$ special angles. The extra terms in (1) sum to at most
zero and the budget $d-6$ suffices.

Each wildcard instead allocates $4/7$ per face with the same
division rule. This is within budget for interior degree at
least fourteen. At the boundary it is external supply. Since
the face on $B$ itself needs nothing, this supply is at most
$$
       \frac47\sum_{x\in B}(d_x-1)
          < \sum_{x\in B}(d_x-2)
          = \sum_{x\notin B}(6-d_x).
$$
The strict inequality uses $d_x\ge4$ and the equality is
Euler's formula for a sphere triangulation.

Finally apply transfers on edges between small vertices. At each
such edge encode a flank by four times the third vertex label on
that side plus the incident face type. Sort the two flank codes.
For endpoint labels $a<b$ and this pair of flanks, the entry
`gain` in the table is added to the charge of $a$ and subtracted
at $b$. No transfer occurs for equal labels or unlisted keys.
These signed transfers sum to zero.

The [checker](check.cpp) proves every small vertex has
nonnegative final charge. Every other interior vertex has
stayed within its budget. The strictly negative total including
boundary supply makes this impossible, proving the core statement.

## Why the finite calculation suffices

For each of the 18 center labels take $d$ rim slots numbered
cyclically. Rim edge $i$ joins positions $i,i+1$. The two
incident faces have types $U_i$ on the side toward the center
and $V_i$ on the opposite side. Try every sequence $U$ with
the center counts, retaining only its least base-four rotation.
Once fixed, no symmetry restrictions are put on the neighboring
labels. All tests and the charge are unchanged under simultaneous
rotation, so this represents every actual wheel.

* Each neighbor is assigned any of the 291 labels. Apart from
  wildcards its known incident faces must fit its counts. The
  four faces $U_{i-1},U_i,V_{i-1},V_i$ are distinct. In particular
  a single exterior triangle cannot use two consecutive rim
  edges because of chordlessness. The code checks the known
  subset as exterior types are assigned, trying all four choices
  at every exterior slot.
* For a spoke at position $i$, the edge contribution is
  $I_{U_{i-1}}+I_{U_i}$. For a rim edge it is
  $I_{U_i}+I_{V_i}$. The spoke pair test is applied in
  constructing the candidate lists. The test of an induced
  three-vertex path through the center is made at the second
  nonconsecutive end. The function `segment` tests the consecutive
  proper rim paths with and without their center, and the full
  wheel including its center. Nonwrapping runs are tested upon
  assigning their last vertex, wrapping runs after the final
  exterior type. A set containing a wildcard is never rejected
  by these cut tests.
* A prefix can be discarded when the center's charge is already
  guaranteed nonnegative. For a small neighbor with an unknown
  flank take the minimum of zero and all possible signed edge
  transfers for those two endpoint labels. For a donor with
  an unknown flank use no special bonus and only half the face
  amount, valid since both allocation and bonus are nonnegative.
  At each unassigned slot use the least such bound from the
  initial candidate list. The array `later` stores their suffix
  sums. Once all labels are assigned the charge calculation
  is exact. A legal completion with negative balance stops the
  program with an error.

The table was found by solving linear inequalities. Neither
their generation nor a numerical solver is part of the check.
The installer evaluates (1) multiplied by $d$ in the stated units
and requires exact divisibility by $2d$. All products and sums
in the payment calculation use signed 64-bit integers. For example
all table entries have absolute value less than $10^9$, the degree
in the formula is at most 14 and at most six neighbors contribute
to a tested balance. The interval arithmetic uses small integers,
with each incident face endpoint at most 15.

## Replay

Run from the repository root with a C++17 compiler.

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary046/wheel/check.cpp -o /tmp/wheel046
/tmp/wheel046
```

The output covers 51 face-type masks and 1,752,046 visited
prefixes. The 1,604,536 funded prefixes include partial
assignments settled by the lower bounds.

```text
0 masks 3 prefixes 21298 funded 19894
1 masks 1 prefixes 448809 funded 430111
2 masks 1 prefixes 1 funded 1
3 masks 1 prefixes 92 funded 81
4 masks 1 prefixes 1 funded 1
5 masks 1 prefixes 306 funded 266
6 masks 6 prefixes 4368 funded 4046
7 masks 4 prefixes 8328 funded 7583
8 masks 1 prefixes 202494 funded 183524
9 masks 1 prefixes 326793 funded 300484
10 masks 4 prefixes 4 funded 4
11 masks 10 prefixes 179 funded 172
12 masks 3 prefixes 3 funded 3
13 masks 3 prefixes 3 funded 3
14 masks 4 prefixes 3389 funded 2965
15 masks 5 prefixes 5 funded 5
16 masks 1 prefixes 1 funded 1
17 masks 1 prefixes 735972 funded 655392
```
