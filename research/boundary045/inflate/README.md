# Arbitrary triangle expansions, avoiding a specified vertex

**Theorem.** Let $Q\ne K_4$ be a finite simple 3-connected cubic
plane graph in which every three-edge cut isolates a vertex.
Replace any subset of the vertices by disjoint triangles, attaching
the three old edges at three distinct vertices of each new triangle.
Choose any vertex $v$ of $Q$. The expanded graph has a simple cycle
of length **4, 8, 16 or 32** avoiding the entire replacement of $v$,
including when $v$ is left unchanged.

This permits deleting a specified vertex of the expanded graph,
by avoiding its whole part. The requirement on cuts is imposed on
the core $Q$ only. We do not assume the chosen triangles are far
apart, or require at least one expansion. The $K_4$ exclusion matters
even with no expansions. The proof is computer-assisted, with an
integer certificate independent of the optimization used to find it.

## Counting the marked faces of a cut

Use the [dual argument](../planar/README.md#the-dual-and-its-small-patches)
for $Q$. Its dual $D$ is a simple triangulation of the sphere,
of minimum degree at least four. Every three-cycle is facial.
The neighbors of any vertex induce a cycle in their circular order.
Mark each triangular face of $D$ corresponding to an expanded
vertex of $Q$. Let $B$ be the three vertices of the face for $v$.
All vertices outside $B$ are called interior.

Take a nonempty interior set $X$ inducing a tree, a fan with a
consecutive proper run of neighbors, or a whole wheel on a center
and all its neighbors. In the latter two cases the induced patch
with all its triangles filled is a closed disk, by the chordless
neighbor cycle. For a single neighbor use the tree case. As in
the dual argument, the other shore is connected. A curve in the
complement of the tree or disk crosses only edges with at least
one surviving end and visits only faces with a surviving vertex.
The face triangles give a walk on surviving vertices. The cut thus
gives one simple cycle of $Q-v$.

Write $d_x$ for degree, $m_x$ for the number of marked faces at $x$,
and $s_e$ for the number at edge $e$. Set
$$
      q=\sum_{x\in X} d_x-2|E(D[X])|,\qquad
      M=\sum_{x\in X} m_x-\sum_{e\in E(D[X])} s_e .
$$
Each marked face with one or two vertices in $X$ contributes one
to $M$. All others contribute zero. Thus $q$ is the cycle length
before expansion and $M$ counts its expanded vertices.
At each choose the one-edge or two-edge passage through the
replacement triangle between the two incident ports. The core
cycle visits each vertex once, so the chosen passages have
disjoint vertex sets and concatenate with the old edges to
one simple cycle. All integer lengths
$$
                          [q+M,q+2M]                              \tag{1}
$$
occur. Assume henceforth that none of the four target lengths occurs.

## Allocating the charge

Call an interior vertex small if its degree is at most six.
By (1) for a singleton, its label $(d_x,m_x)$ is one of
$$
    (4,1),\quad(5,0),(5,1),(5,4),(5,5),\quad
    (6,0),(6,3),(6,4).
$$
Label all other interior vertices of degrees up to thirteen by
the same convention. Use the common label $H$ for interior degrees
at least fourteen and all boundary vertices in $B$.

Every interior vertex starts with $d_x-6$ units. A nonsmall
vertex of degree $d$ with $m$ marked faces, other than type $H$,
allocates at each incident triangular face the amount
$$
    \frac{d-6}{d}+\sigma\left(u-\frac md\right)+\tau(5e-3).
                                                                  \tag{2}
$$
Here $u$ is the mark bit of the face and $e=1$ if both other
vertices of this face have label $(5,1)$, zero otherwise.
The constants $\sigma,\tau$ are the `shift,extra` entries of
[the table](rules.h) divided by 720720, zero for unlisted labels.
The installer checks nonnegativity of all amounts and $\tau\ge0$.
Divide each amount equally among the small vertices of that
face, or leave it unspent if there are none.

The $\sigma$ terms sum to zero. To bound the $\tau$ terms
notice that **five consecutive neighbors of type $(5,1)$ are
impossible**. In three consecutive such neighbors, a marked
face must be shared across at least one of their two path
edges. Otherwise their induced path has $q=11,M=3$, giving
16. Two consecutive edges cannot both share marks, since
the unique marked face at the middle vertex cannot contain
the two nonadjacent ends. In four consecutive such neighbors,
two shared marks would instead give $q=14,M=2$, again giving
16. Thus the only possible shared edge in the four is the
middle one, by applying the triple test at both ends. Applying
this to two overlapping runs of four in a run of five gives
a contradiction. All these path tests are on interior vertices,
even if other neighbors belong to $B$.

Every cyclic run of these labels therefore has length $j\le4$.
It accounts for $j-1\le3(j+1)/5$ special angles, counting
a following different neighbor with each run. Hence at most
$3d/5$ angles have $e=1$. The $\tau$ terms have nonpositive sum.
Consequently (2) never overspends the initial $d-6$.

Every vertex of type $H$ allocates $4/7$ per face by the same
division rule. At an interior vertex $d\ge14$ this costs at most
$d-6$. At a boundary vertex this is an external supply. The
face on $B$ itself has no small vertex. Thus boundary supply
is at most
$$
        \frac47\sum_{x\in B}(d_x-1)
          < \sum_{x\in B}(d_x-2)
          = \sum_{x\notin B}(6-d_x) .
$$
The strict inequality uses $d_x\ge4$ on $B$ and the equality
is Euler's formula. The total charge is still negative.

Finally the two ends of each small-small edge transfer a signed
amount according to the `rules` table. Its entry depends only on
the two labels and the unordered pair of flanks. A flank is the
third vertex label on one side together with that face's mark bit.
For the smaller endpoint label in lexicographic order, add
`gain` divided by 720720 and subtract the same at the other end.
Equal labels and unlisted cases give zero. These transfers sum
to zero. The check below proves that every small vertex now
has nonnegative charge, contradicting the negative total.

## Exhaustion and replay

Run from the repository root with a C++17 compiler.

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary045/inflate/check.cpp -o /tmp/inflate045
/tmp/inflate045
```

The [checker](check.cpp) uses only integer arithmetic. A label
is encoded by $100d+m$, with 1400 for $H$. A flank is encoded
by ten times its label code plus its mark bit. All payments
are in units of $1/720720$. The installer verifies that every
angle gives an even integral number in these units, so splitting
between two small vertices is exact. All products in the installer
are below $10^8$ in absolute value by the fixed table and $d\le14$.
Balances use signed 64-bit integers.

For each small center of degree $d$ the cyclic neighbors have
indices $0,\ldots,d-1$. Rim edge $i$ joins $i$ to $i+1$ modulo $d$.
Its two incident face bits are $U_i$ towards the center and $V_i$
on the other side. Try all $U$ with the required number of marks
up to cyclic rotation, retaining the least bit mask. No rotation
is used to identify neighbors once this mask is fixed. Each
neighbor receives any of the 52 labels allowed by the singleton
test, including $H$. Try both bits of every exterior face.
At a nonwildcard neighbor $i$, the four distinct faces
$U_{i-1},U_i,V_{i-1},V_i$ must permit the prescribed mark count.
Any already known subset of these bits must also permit that
count. This is the check in `possible` and the initial two-bit
check in `choices`.

Forbid (1) hitting any target for a spoke pair, for the center
and two nonconsecutive neighbors, for each nonempty proper rim
path with and without the center, and for the full wheel.
Every test involving a wildcard in the chosen set is skipped.
On a spoke $s_e=U_{i-1}+U_i$, and on a rim edge
$s_e=U_i+V_i$. Thus `segment` implements the displayed cut
formulas. Newly completed nonwrapping runs end at the newest
index. Wrapping runs and the full wheel are completed after
the last exterior bit. No information about unvisited parts
of the graph is required.

The recursion stops early when the center is already certain
to have nonnegative balance. For a known small neighbor with
an unknown flank, use the minimum of zero and all its possible
edge transfers. For a known large neighbor next to an unknown
one, omit any special bonus and allow only half the face amount,
both valid lower bounds. For an unassigned slot use the minimum
of zero and these bounds over its initial candidate list.
The suffix sums of these bounds are stored in `future`.
With all slots assigned, the balance is exact. Reaching a
negative legal completion is an error, regardless of the counts
printed for reproducibility.

```text
401 masks 1 prefixes 20983 funded 18806
500 masks 1 prefixes 46922 funded 41194
501 masks 1 prefixes 24401 funded 20647
504 masks 1 prefixes 140 funded 100
505 masks 1 prefixes 135 funded 92
600 masks 1 prefixes 186573 funded 161787
603 masks 4 prefixes 1325 funded 1074
604 masks 3 prefixes 3 funded 3
```

The rules were found by exploring linear inequalities. Replay
needs neither that search nor a solver. The enumeration proves
a finite local charge inequality. The preceding arguments justify
its application and the simple-cycle lift. The result concerns
one layer of disjoint triangle expansions. General substitutions
at the vertices are still outside this proof.
