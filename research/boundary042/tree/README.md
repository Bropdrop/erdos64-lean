# Four, eight or sixteen at treewidth three

**Theorem.** Every finite nonempty simple graph of minimum
degree at least three and treewidth at most three has a
simple cycle of length **4, 8 or 16**.

**Extension.** Every finite nonempty simple graph of
treewidth at most three and total deficit at most two
has a simple cycle of length **4, 8, 16 or 32**.
Deficit at a vertex is $\max(0,3-\deg v)$.

This is a finite certificate proof for unbounded graph order.
The branching of the decomposition and the degrees are
unrestricted. The proof uses no connectivity or minimality
assumption. It is checked by a standalone program, outside Lean.

For the first theorem we show more. Let $G$ have at least
four vertices and a tree decomposition of width at most three.
If the total deficit is at most two and the vertices of positive deficit are
together in a bag, then the same conclusion holds. This
includes a single exceptional vertex of degree one or two.
The order is automatically at least four when total deficit
is at most two, by simplicity.

There is a local consequence independent of total deficit.
If in a graph of width at most three all vertices outside
three specified vertices in one bag have degree at least
three, avoiding lengths 4, 8 and 16 forces **order at most
18**. In particular a three-terminal region attached to an
arbitrary exterior has at most 15 interior vertices if it
has such a decomposition with its terminals together in a
bag and all its interior degrees at least three.

## The full construction universe

A tree decomposition is a tree of bags covering all vertices
with each edge covered by a bag and the bags containing each
fixed vertex forming a connected subtree. Width at most three
means each bag has at most four vertices. Make each bag a
clique temporarily, for the purpose of scheduling the vertices.

For the first theorem and its local version choose a bag
containing the at most three specified vertices as root,
using any bag if there are none. Repeatedly remove any
nonroot leaf bag contained in its neighbor. Otherwise choose
a vertex in a nonroot leaf absent from the neighboring bag.
It occurs only at that leaf and all its remaining neighbors
in the clique completion form a clique of order at most
three. Eliminate it and remove it from the bag. When only
the root remains, its remaining vertices can be eliminated
in any order. Leave the specified vertices to the end.
Deleting a contained bag loses no edges of the completion
on surviving vertices. This gives an order in which each
vertex has at most three later neighbors in the completion
and they form a clique.

In reverse order start from a triangle on the last three
vertices, the **root triangle**. Add each further vertex $w$
on a triangle $T$ of already added vertices by making it
adjacent to all three. This can always include all the required
later neighbors of $w$. They form a clique of size at most
three and every clique of size at most three in the graph
constructed so far extends to a triangle, inductively from
the starting triangle. The resulting graph contains $G$.
Retain only the original edges when testing paths and cycles.

Each insertion on $T$ creates precisely three new triangles,
each consisting of $w$ and two members of $T$. All insertions
are thus organized recursively. At each triangle there can be
any number of insertions directly on it, with further insertions
under their newly created triangles. An insertion and all its
descendants meet the rest only at its supporting triangle.
Indeed an existing vertex can acquire a new edge only from
an insertion on a triangle containing it, and every triangle
containing that vertex originates at its own insertion or
descends from there, except for vertices of the root triangle.
Equivalently, descendant boundaries use only the supporting
triangle and vertices already created in that branch.

A piece at a triangle consists of its three terminals and a
collection of these branches, omitting edges between its
terminals. A nonempty piece means there is at least one
interior vertex. Every interior vertex retains its entire
degree in $G$, since every actual edge is assigned to the
insertion of its later-created end or to the root triangle.
In the first theorem and its local version all interior
degrees are therefore at least three.

## A small inductive table

Assume the graph avoids all three lengths. We certify a
necessary condition on every nonempty piece. Label its
terminals $0,1,2$. A row has a triple $(d_i,P_i,Q_i)$ for
each terminal $i$.

* $d_i$ is an **upper** bound on its degree in the piece,
  capped at three. That is, $\min(3,\deg i)\le d_i$.
  This suffices in sums because applying the cap before
  addition preserves the final capped result.
* $P_i$ guarantees lengths of simple paths between the two
  terminals **other** than $i$, avoiding $i$.
* $Q_i$ guarantees lengths of simple paths between those
  same two terminals visiting $i$ internally.

The masks guarantee each listed choice individually. We
never require two paths from the same piece at once.
Only lengths below 16 are retained, with length $j$
represented by bit $2^j$. The certificate [states.txt](states.txt)
has 18 rows in decimal, each containing an upper bound on
the interior order followed by the three triples in order.
Taking all permutations gives 60 distinct states.
For an empty piece use just the all-zero state.

We prove by induction that every nonempty piece satisfies
one of the 60 rows. The checker can replace a derived row by
a table row with **larger or equal** degree bounds and
**subsets** of the guaranteed masks, coordinate by coordinate.
The table row must also allow an interior order at least
as large as the derived bound. This is the test `covered`.
The table need not describe every
path of a piece, and no witness is required for realizability
of a row by some piece.

## Joining branches on the same triangle

The operation `join` takes two nonempty pieces sharing only
their terminals. For any $i$, combine one guaranteed path
between the other two terminals in each piece, with at most
one visiting $i$. The paths meet only at their ends, so
their lengths add to a simple cycle length. If any sum is
forbidden the pair of rows is excluded.

Otherwise add the degree bounds and take both old masks of
each kind by union. Also add to $Q_i$ the sums of a length
in $P_j$ of the first piece and one in $P_k$ of the second,
in both orders of $j,k$ distinct from $i$. The paths meet
only at $i$ and concatenate to the required simple path.
The checker verifies coverage of every surviving row.
For the interior order bound sum the two child bounds.
Pairwise joins suffice for arbitrary branching.

## A single insertion with its descendants

The operation `Bag::verify` uses a bag on $0,1,2,3$, with
$3=w$ to become interior. For each $i=0,1,2$ take any table
row or the empty state for the child triangle obtained by
replacing $i$ by $3$. A child includes all insertions on
that triangle, combined by the previous operation. Try every
subset of the three edges from $3$ to the parent terminals.
Add degree bounds from incident children and actual new edges.
If the resulting bound at $3$ is below three, the insertion
is impossible. The interior order is at most one plus the
sum of the three child bounds.

The preliminary test `clash` compares two child pieces in
distinct slots $i,j$. They share exactly the two terminals
opposite $j$ in child $i$ and opposite $i$ in child $j$.
Any guaranteed paths between these terminals, one from each
child, meet only at their ends. A forbidden sum of lengths
excludes all eight edge subsets at once.

For every guaranteed path in a child, make an arc between
its two ends in both directions. Record the possible lengths,
the child as source and the mask of interior **bag** vertices,
either empty or the third child terminal. Each chosen new
edge is another source, with length one and empty interior.
The routine `extend` starts at each parent terminal and
concatenates these arcs, allowing a source only once. A
new interior mask must miss all used bag vertices, and
the new end must also be fresh except for final closure
at the start. The bag vertices used by one arc are distinct
by construction. All other vertices on that arc belong
exclusively to the corresponding child. Hence every sum
so obtained is attainable by an actual simple path, or by
a simple cycle on closure. A closed pair of distinct arcs
cannot be a doubled edge since only one actual edge can
have a given pair of ends. There is no demand for walks
using paths from one child twice.

At a parent terminal reached before closure, record the
sum in $P_i$ or $Q_i$ according as the remaining parent
terminal $i$ is unused or used. A forbidden sum on closure
excludes the transition. All other resulting rows must
pass `covered`. Truncating a partial sum of length at least
16 loses no needed path guarantee or later forbidden test,
since subsequent arcs have positive length. In `sums`, both
input masks have highest possible index 15, so their sum
indices fit in an unsigned 64-bit word. The checker tests
closure before truncation.

The insertion and join checks prove the table invariant
starting with three empty children. In particular the
invariant does not assume that a terminal receives any
edges from a branch. Positive lower bounds on degrees
of terminals are never tested. Every nonempty row bounds
the interior order by at most 15, proving the local assertion
upon adding the root triangle.

## Root

A graph of order at least four has a nonempty piece at
the root triangle. Add any subset of the three actual
root edges. For an edge opposite $i$, the lengths in
$P_i\cup Q_i$ plus one are simple cycle lengths. For both
edges incident to $i$, the lengths in $P_i$ plus two are
also simple cycle lengths. Eliminate a choice giving any
forbidden value. For each survivor sum the deficits at
the three terminals using their **upper** degree bounds
plus the actual root incidences. This is a lower bound
on the true total deficit. The smallest result is three,
a contradiction.

## Two arbitrarily placed units of deficit

We need only consider two distinct vertices of degree two
which need not occur together in a bag. Choose one to lie
in the root triangle by rooting the decomposition at any
bag containing it. If both are there, the ordinary proof
suffices. Otherwise call the other vertex $v$. Suppose
now that all four lengths 4, 8, 16, 32 are absent.

Every piece without $v$ in its interior still satisfies
the ordinary table. For a piece having $v$ in its interior
use [exceptional.txt](exceptional.txt), with 422 rows
giving 2,155 states under terminal permutations. Each row
consists of the three triples alone. There is no asserted
order bound for this table. In this phase the checker keeps
lengths strictly below 32 and tests closure also at 32.
Masks of ordinary children can be used unchanged, since they
still guarantee the recorded paths. Both input masks to
`sums` have indices at most 31, fitting the resulting sums
in the same 64-bit arithmetic.

There are exactly three ways to derive the needed inductive
condition for a piece with one interior exception.

1. Join two nonempty pieces on the same triangle, one with
   the exception and one ordinary. Test all such pairs in
   that order, since the operation is symmetric.
2. Insert $v$ itself. All children are ordinary, possibly
   empty. Use two as the required degree at the insertion.
3. Insert a different vertex. One child contains $v$ in
   its interior. Try all three slots for this child with
   the remaining slots ordinary or empty. Require degree
   at least three at the insertion.

These alternatives are exhaustive because every vertex
off the root triangle was inserted exactly once. At the
root repeat the closure tests with the exceptional table.
The minimum deficit on the three root vertices is at least
two, while $v$ contributes a further one, contradicting
the total deficit bound. The checker uses the 32 test only
in this second proof.

## Sharpness at the next width and at two units of deficit

[control.txt](control.txt) and [control.py](control.py)
give an independent check on the two length ranges.
Starting at the empty graph on $0,1,2$, each line
$v,a,b,c,m$ inserts $v$ on the triangle $a,b,c$ of the
temporary completion. Bits $0,1,2$ of $m$ specify which
edges from $v$ to $a,b,c$ are actually present. The checker
verifies that the three earlier vertices form such a triangle
and records every new triangle in the temporary completion.
This gives width at most three. Start with one bag on the
three initial vertices and attach each insertion bag to
any earlier bag containing its supporting triangle. Every
triangle is together in some bag by construction and the
connected-subtree condition is preserved.

The actual graph has 106 vertices, with degree two at 0 and
24 and degree three elsewhere. It contains a 32-cycle and
no cycle of length 4, 8 or 16. Thus the second theorem
cannot in general use the first length list. Adding the
single edge $0$–$24$ makes it a **3-connected cubic graph**
still avoiding 4, 8 and 16. This completion has treewidth
at most four by adjoining 0 to every bag, and at least
four by the first theorem. It retains the 32-cycle.
Neither graph contradicts Erdős 64.

For both short-cycle tests the checker starts at each
possible least vertex and extends by every larger unused
neighbor up to 16 vertices, checking for the closing edge
at each of the three relevant orders. This covers every
simple cycle in that range of orders. The longer witness
is checked for 32 distinct vertices and every edge including
the return. Connectivity in the completed graph is tested
after every deletion of zero, one or two vertices.

## Replay

From this directory run

```sh
g++ -std=c++20 -O2 -Wall -Wextra -pedantic check.cpp -o /tmp/treewidth3
cat states.txt exceptional.txt | /tmp/treewidth3
python3 control.py
```

Expected output from [check.cpp](check.cpp) is

```text
ordinary
states 60
joins 2/3600
forget 142/1815848
closures 63/480
minimum root deficit 3
one interior exception
states 2155
joins 92/129300
forget 11044/194265968
closures 2524/17240
minimum root deficit 2
```

The numerators count transitions passing the local degree
and cycle tests before any final deficit requirement.
Ordinary denominators are $60^2$, $8\cdot61^3$ and
$8\cdot60$. For one exception they are $2155\cdot60$,
$8(61^3+3\cdot2155\cdot61^2)$ and $8\cdot2155$.
The verification is an exhaustive check of this finite
inductive certificate. No search over graph orders or
external graph classifications is used.

Expected output from the independent control is

```text
degrees [(2, 2), (3, 104)]
no 4, 8 or 16
32-cycle 0 97 94 95 92 96 93 3 72 74 65 69 70 66 67 68 2 7 10 6 9 8 11 5 16 17 1 100 102 101 105 99
completion cubic, 3-connected, no 4, 8 or 16
```
