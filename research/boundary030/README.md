# A power-of-two cycle when the wide intersections form a matching

**Theorem (written proof with finite checks).** Let $G$ be a
nonempty finite simple cubic graph of girth ten. Count all
ten-cycles as faces, without distinguishing starting point or
direction. Suppose

1. every edge belongs to at least one and at most three faces,
2. at each vertex there are two incident edges that no face
   uses consecutively, and
3. each face has at most one other face with which its entire
   intersection is a path of three edges.

Then $G$ contains a simple cycle of length $2^k$ for some $k\ge2$.
There is no bound on the order of $G$, or girth assumption on
any graph of contacts.

Let $H$ join the faces meeting as in condition 3. Under just 1
and 2, in the absence of a dyadic cycle, **each component** of
$G$ must contain both an isolated edge of $H$ and a face of degree
two in $H$. The isolated edge is from [packet 029](../boundary029/README.md).
The degree-two face follows by applying this theorem in each
component and the degree bound below. These two structures could
occur in different parts of the component. The proof does not
exclude their coexistence.

## Proof

Suppose there is no simple dyadic cycle. Use the
[contact theorem](../boundary028/triple/README.md). The edges
used by more than one face form disjoint contacts covering the
vertices. Each is an isolated double edge or a three-edge path
with multiplicities $2,3,2$. In the latter, two faces use the
whole path (wide) and the third uses the middle edge (narrow).
Two faces meet in at most one contact. A face has $i=0,1,2$
wide runs and $5-2i$ singletons alternating with private edges,
so it has degree $i$ in $H$. Condition 3 rules out $i=2$.

Group the faces as [ordinary decagons O and pairs T](../boundary029/pieces/README.md).
A T consists of three paths of lengths 3,7,7 between two ends.
A **mark** is an edge at which a piece can meet another piece.
There are five marks on O and seven on T. Their endpoints are
disjoint within each piece and have degree two there. The only
meetings of different pieces are paired marks with their
endpoints. Every mark has exactly one partner. This is where
full coverage, the missing turns and cubic degree enter the
argument. A **link** identifies two partner marks.

At each subsequent grouping retain every edge of the original
pieces but remove internally paired marks from the mark lists.
Specify all links internal to each group. Once this is done, the
description of meetings by paired marks remains exact. An
original face belongs to just one block. The graph whose vertices
are blocks and whose edges are links is an auxiliary graph only.

### Obtaining a simple graph with no eligible triangle or square

For a bipartite block choose an alternating binary coloring. The
sign of a link between colored blocks is the difference modulo
two of the colors at either common endpoint. A circuit is
**eligible** if the sum of its signs is even or if it visits a
block we designate flexible. The following steps are applied
to the whole graph.

1. A [multiple link](../boundary029/pieces/README.md#classification)
   is a double between two T pieces, in one of two forms. The
   [double-link lemma](doubles/README.md) shows that these doubles
   form a matching. Group each such pair as B or U, with U
   flexible. The resulting graph is simple. Its eligible
   triangles and squares avoid B and U by the
   [short circuit test](doubles/README.md#triangles-and-squares).
2. The [O and T classification](short/README.md) proves that
   all remaining eligible triangles and squares are pairwise
   vertex-disjoint. They consist of three T pieces, or three O
   and one T with exactly one chord. Group **all** of them, with
   the chord included. The triangle types are R,S,V,W,X and the
   square type Q is flexible. The [second link test](merged/README.md)
   now permits only doubles between a triangle group and O.
   They again form a matching. The [doubled-side test](regroup/)
   excludes a triangle with just one doubled side. Two doubled
   sides would violate the matching.
3. Group each remaining double as D, also flexible. Two groups
   D cannot meet twice even by crossed links, by the
   [last test on the doubles](merged/README.md#simplicity-after-merging-each-remaining-double).
   The final graph $J$ is simple. The [40-cycle argument](higher/README.md)
   reduces the list of D blocks to thirty. It uses the previous
   graph, before the D grouping. The [triangle and square test](regroup/)
   rules out every eligible triangle or square involving a new
   group, including D. A circuit using only unmerged O,T,B,U
   would already have been excluded or grouped in steps 1 and 2.

### Finding the contradiction at every larger order

Degrees in $J$ are 5, 7, 10, 15, 12 or 16, given by the numbers
of free marks. In each component assign arbitrary signs at
flexible blocks. An endpoint of a longest path has at least
three neighbors on that path. They give three internally
disjoint paths between the endpoint and the middle neighbor.
Two have equal sign sum and give an eligible circuit. Choose a
shortest eligible circuit $C$, of order $m\ge5$.

If $C$ uses a flexible block, it has no chord. Otherwise switch
colors to give its edges sign zero. The
[meeting restrictions](long/README.md#meeting-restrictions)
give at most one chord. For each position take a simple path
between the scheduled marks avoiding their unused ends. At
a join add one edge if the endpoints disagree, zero if they
agree. Require avoidance of the possible chord mark at one
of its ends. These paths give a **simple cycle in $G$**.
We know all meetings of the blocks, so there can be no other
vertex repetition. An additional mark met inside one path is
traversed in full. Replacing it by the rest of a cycle through
it in a fresh neighbor preserves simplicity.

The following checks cover all possibilities for $C$.

| Order | Types on the circuit | Argument |
|---|---|---|
| 5 to 8 | At least one D | [Paths and simultaneous detours at D](ultimate/README.md) |
| 5 to 8 | No D, some U,Q,R,S,V,W,X | [Short segments with fixed endpoints](medium/README.md) |
| 5 to 8 | Only O,T,B with at least one B | [Free B calculation](long/README.md#orders-five-through-eight) |
| 5 to 8 | Only O,T | [Signatures of visits and simultaneous replacements](lengths/README.md) |
| At least 9 | All types | [Long segments and successive detours](segments/README.md) |

The calculations on a smaller list of circuit types continue
to apply with other types in the exterior. Their meeting
arguments use only simplicity and the minimality of $m$, treating
each flexible block like U. Their exterior length requirements
are a ten-cycle through the incoming mark, four exits on cycles
of length 10, 14 or 18, and either an 18-cycle or three exits
on ten-cycles. [The local calculation](segments/README.md#local-calculation)
checks all three properties on **every** final type. For large
$m$ a chain of fresh blocks extends two lengths four apart to
an interval in steps of four. Changing paths while retaining
this pair allows the interval to reach the next power of two.

Every order has led to a contradiction. This proves the theorem.

## Further results without condition 3

* The [selection theorem](selection/README.md) gives
  2-degeneracy for any family independent in $H$ without a
  balanced meeting triangle. The [global count](selection/count.md)
  gives $n+70\le24(U(S)+E(S))$ after the grouping theorem for **every** selection in a
  component on $n$ vertices, assuming no dyadic cycle.
  Here $U$ counts uncovered edges and $E$ sums multiplicity
  above two. Even optimizing the selection cannot finish the
  argument directly. [High-girth examples](selection/control.md)
  defeat every attempt to obtain minimum degree three on an
  independent family. The examples have dyadic cycles.
* The [chain argument](chains/README.md) restricts paths and
  rings in $H$ and gives intervals of simple cycle lengths for
  balanced incidence circuits with no extra meetings. In
  particular rings have length at least seven and never eight.
  Thus $7q\le F_2$ in the global count, where $q$ counts odd
  rings and $F_2$ the degree-two faces. Keeping this stronger
  estimate in that calculation gives
  $n+40+100F_2/7\le24(U(S)+E(S))$ even after dropping all
  other nonnegative terms.

## Separate formal result

[JoinResidues.lean](../../Erdos64/JoinResidues.lean) proves
`Erdos64.odd_joins_residues`. At $m$ positions choose one of two
arc lengths of matching parity at each position. Add the odd
width of each join precisely when the adjacent bits differ
after an arbitrary twist, with fixed boundary bits zero on
the left and arbitrary on the right. For $n>0$, if at least
$n-1$ nonconsecutive internal joins have widths coprime to
$n$, every residue modulo $2n$ of the forced parity occurs.
Indeed, simultaneous failure of the reachable sets to grow
would make a set invariant under twice a coprime width, hence
contain the full parity class. For $n$ a power of two,
$2n-2$ free positions suffice. For $n\ge2$ this is sharp in
general. With $2n-3$ positions, zero boundary bits, twists and
arc lengths, and unit widths, the only lengths are
$0,2,\ldots,2n-4$. The Lean result concerns the lengths.
It does not formalize the graph theorem.

## Replay

Run `python3 evidence/replay_boundary030.py` at the repository
root with Python 3 and a C++17 compiler supporting 128-bit
unsigned integers. Each linked proof describes the search
universe, reductions and witness tests. The replay runs the
separate checks in temporary build directories, records outputs
and exit codes, and compares input hashes before and after.
Use [packet 028](../../evidence/replay_boundary028.py) and
[packet 029](../../evidence/replay_boundary029.py) for the earlier
contact results. See [the verification record](../../verification/research030/README.md)
for the formal and computational checks. The general
minimum-degree-three problem remains open.
