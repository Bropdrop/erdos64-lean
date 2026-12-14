# Two bounded treewidth theorems at every order

Let $G$ be a finite nonempty simple graph with minimum degree at least
three. There is **no maximum degree or connectivity condition**.

* If $G$ has treewidth at most four, it has a simple cycle of length
  **4, 8, 16 or 32**.
* If $G$ has treewidth at most five and is triangle-free, it has a
  simple cycle of length **4, 8 or 16**.

The [106-vertex cubic graph](../../boundary042/tree/README.md#sharpness-at-the-next-width-and-at-two-units-of-deficit)
of treewidth four avoids 4, 8 and 16. Thus the first conclusion
really requires the larger cutoff. The earlier proof for treewidth
three also deals with two exceptional vertices in different bags.
We make no such claim at width four.

## Local version

A tree decomposition of width $w$ has bags of size at most $w+1$
covering the vertices and edges. The bags containing any one
vertex form a connected subtree. Take $w=4$ or $5$ respectively.
Suppose the listed cycles are absent, including triangles in
the second case. Take a nonempty connected set $U$ of vertices
all of degree at least three in $G$. Suppose that all its
external neighbors $T$ are together in a bag and $|T|\le w$.
We prove
$$
\begin{array}{c|ccc}
 &|T|\le 2&|T|=3&|T|=4\\ \hline
 w=4&\text{impossible}&|U|\le15&|U|\le30\\
 w=5\ \text{without triangles}&\text{impossible}&|U|\le1&|U|\le2
\end{array}
$$
and $|U|\le9$ for five contacts at width five without triangles.
Degrees outside $U$ can be arbitrary. Taking $U$ to be an entire
component proves the main theorems. They still work with at most
two exceptional vertices of any degrees together in one bag, if
there is at least one other vertex. Take a component after deleting
the exceptions.

## Why the transition covers every graph

Work with the edges in and from $U$, ignoring edges within $T$.
Root the decomposition at a bag containing $T$. The bags meeting
$U$ form a connected subtree since $U$ is connected and every edge
is covered. Its highest bag $B$ contains $T$, since a bag covering
a contact edge and the root both contain the relevant contact.
Choose any $v\in B\cap U$.

Each component $C$ of $U-v$ touches $v$, and all its outside
neighbors belong to $T\cup\{v\}\subseteq B$. Rooting at $B$ and
applying the same highest-bag observation to $C$ shows that its
neighbors outside $C$ fit in a bag **with a vertex of $C$**. Thus
there are at most $w$ such neighbors. Take the union of these child
pieces and a subset of the possible direct edges from $v$ to $T$.
This reconstructs every edge in and from $U$ once, with disjoint
child interiors. In particular no multiplicity bound on the number
of children is needed. We forget $v$ once all its edges are included.

We use $w$ slots padded with unused positions for $T$, plus a last
slot for $v$. Padding has no incident edges. Children also use at
most $w$ positions, including the last slot of the parent.

## A one-sided inductive certificate

The standalone [checker](check.cpp) builds a table of rows up to
permutation. A row represents a piece by the following guarantees.

1. It has the **exact support** of the degrees at the slots, and
   upper bounds on their values truncated to three. Its order
   field bounds the number of interior vertices from above.
2. A form is a nonempty matching of slot pairs and a set of other
   slots marked internal. A length bit $j$ promises a collection
   of vertex-disjoint simple paths pairing precisely those ends,
   with total edge count $j$. Their union uses all the marked
   slots internally and no further slots. Bits are guarantees
   separately for each form and length. They need not describe
   every possible collection.
3. Only lengths from 1 to 31 are kept. The sets of persistent forms
   have sizes 27 and 110. With the temporary slot they have sizes
   110 and 435. To count, on $k$ slots choose $2i$ endpoints,
   pair them in $(2i-1)!!$ ways and choose any subset of the
   $k-2i$ others, summing over $1\le i\le k/2$.

A row covers another under a relabeling when supports agree,
its degree and order bounds are at least as large, and its
path bits are subsets. Thus it can replace that row for every
piece represented, even when the row itself is unrealizable.

**Joining pieces.** Degree bounds add with truncation and order
bounds add. Keep the path choices from either piece alone. For
one form on each side, skip if an internal slot of either is
used by the other. Otherwise the two matchings make a multigraph
of maximum degree two, allowing a doubled edge. The exclusive
endpoints have degree one. A connected component with none is a
cycle. If there is exactly one component and it is a cycle,
any two realizations yield a single simple cycle. Indeed there
are no common interior vertices outside the slots, no slot can
be used twice on traversing this component, and the underlying
edges from the two pieces are disjoint. The doubled pair means
two different internally disjoint paths with common endpoints.
For a forbidden total length reject the join. If all components
are paths, concatenate each component, marking the shared ends
internal. Store all resulting total lengths through 31. Other
products can be ignored. The 64-bit sum calculation sees all sums
through 62 **before** truncation.

A direct edge contributes one path of length one and no interior.
When forgetting $v$ we require its degree bound to be three,
which holds for every actual piece under consideration. Discard
forms ending at $v$, erase its internal mark on all others and
increase the order bound by one. These rules preserve all the
promises, since every counted path is still simple.

## Exhaustion, including unrestricted branching

The iteration starts with an empty table. For an input row add
one empty slot and take every placement on $w+1$ slots in which
$v$ has positive degree. For each orbit under permutations fixing
$v$, store all distinct placements together. Enumerate multisets
of child placements, including the empty multiset. For nonempty
ones select the highest numbered orbit used and fix the first
child to its first placement. This is possible by simultaneously
renaming all remaining slots, which also permutes the available
direct edges. Allow every placement in that orbit and lower
orbits for subsequent children, in nonincreasing index order
**with repetition**. Try every subset of direct edges at each
prefix, including the empty prefix.

The only early rejections are proved cycles. The bit index uses
a single path with no other slots in the prefix and a path with
the same ends in a proposed child. Their other slots cannot
intersect, so complementary lengths suffice. The full join
also tests the other forms. A prefix rejected by either test
cannot be part of a cycle-free piece. Reaching depth 16 on an
unrejected prefix aborts verification. The largest surviving
numbers of children are only four and three respectively.
No infinite tail is omitted because every longer multiset has
a prefix of the next length in this traversal.

After each step canonicalize and discard covered outputs. Only the
last step is needed for the proof. The checker requires exact
stabilization, then checks **every** distinct output again against
the final input table. It also checks support at least three in
every row and bounds the interior size. By induction on $|U|$,
every piece in the local version has a representing row. Children
are smaller and have valid placements by exact support. If the
original piece avoids the listed cycles no selected prefix can
be rejected, so its output is covered. This includes the base
case of no children. The order bounds follow from the final rows
grouped by support in [counts.txt](counts.txt).

## Reproduction

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic check.cpp -o /tmp/width047
/tmp/width047 | diff -u counts.txt -
~~~

The final checks have 1,642 input rows and 1,938 distinct outputs
at width four, and 27 input rows and 27 outputs at width five.
This is a finite induction certificate checked outside Lean.
The [application to primitive graphs](../primitive/PATCHES.md)
uses its local conclusions on pieces of unrestricted graphs.
