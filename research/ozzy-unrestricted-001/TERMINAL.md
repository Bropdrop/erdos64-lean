# A long shifted cycle through a prescribed terminal

**Conditional lemma.** Let $b\in\{1,2\}$. Among nonempty finite simple
graphs with no simple cycle of length $2^k$ for $k\ge2$ and with
$D(H)=\sum_v(3-d_H(v))_+\le b$, take $H$ of least order, then least
size. Let $x$ be **any** degree-two vertex of $H$, with neighbors $u,v$.

* If $uv$ is absent, $H-x$ has a simple $u,v$ path of length $P=2^k$
  for some $k\ge3$. Equivalently $x$ lies on a simple cycle of length
  $P+2\ge10$.
* If $uv$ is present, $x$ lies on a simple cycle of length $P+4\ge12$
  for some such power. It also lies on a cycle of length $Q+2\ge10$
  for a possibly different power if the two attachments of the triangle
  have no common neighbor outside it.

Degrees have no upper bound. Triangles away from $x$ are allowed.

For $b=2$ this strengthens the singleton conclusion of
[packet 048](../boundary048/shift/README.md) at terminals outside
triangles. For $b=1$ with a terminal this treats the irregular case R
of the [exact reduction](../../docs/TERMINAL_SELECTION.md).
[Packet 008](../boundary008/routes/README.md) already forces a power
longer than the girth in R, which can still be four when a triangle
is present. The open target in R is a path of length $P-2$.
The lemma does not give it. The order minimum here allows comparisons
with rewired graphs of deficit at most $b$. The ordinary minimum in
[Minimality.lean](../../Minimality.lean) alone would not justify them.

As a corollary, in the $b=2$ case if joining the two terminals gives a
dyadic-free completion $J$, the conclusion holds for **every prescribed
turn** of $J$. Indeed $J-e$ ties the minimum for every edge $e$, since
it is dyadic-free and has deficit at most two. Each such minimum has
two terminals by the degree argument below. They can only be the ends
of $e$, forcing $J$ cubic. Delete the third edge at the
center of the prescribed turn and apply the lemma. This argument needs
the extra hypothesis on the completion.

## Setup and the adjacent case

Call a power-of-two cycle of length at least four dyadic. All paths
and cycles are simple. A terminal has degree two, a cubic vertex degree
three and a high vertex degree at least four. No vertex has degree below
two, by peeling a leaf (an isolate already costs three). For $b=2$
at least one terminal exists, since otherwise deleting any edge would
preserve eligibility. In the presence of $x$, $D=b$ since deleting
$x$ increases $D$ by at most one. Two
terminals cannot be adjacent since deleting both then costs at most
the two units saved. Terminal neighbors are cubic since otherwise
deleting the terminal leaves $D\le b$. High vertices are independent by
the edge tie. These observations also follow from the reductions for
[one](../../docs/TERMINAL_SELECTION.md) and
[two](../boundary007/rooted/README.md) deficits.

Suppose first that $uv$ is present. Write $p,q$ for the third neighbors
of $u,v$ respectively. They are distinct and nonadjacent by square
exclusion. Delete $x,u,v$ to get $F$. The two contacts $p,q$ were cubic
in $H$. A high one would leave $D(F)\le b$, and a terminal one would
now be a leaf whose removal would leave deficit at most $b$ with at
least the other contact remaining. Thus $D(F)=b+1$ and both contacts
have degree two. Identify them, simplifying duplicate edges. At most
one neighbor is common by square exclusion, so the merged degree is at
least three and the deficit at most $b$. A forced dyadic cycle must
switch between the preimages at the identification. Otherwise it was
already in $F$. This remains true for any choice of representatives
for a duplicate edge. It opens to a $p,q$ path in $F$ of length $P$.
Closing through $p,u,x,v,q$ gives $P+4$, so $P=4$ is impossible.
If there is no common neighbor, instead add one new vertex adjacent to
$p,q$ in $F$. The smaller graph has deficit $b$. A forced cycle uses
that vertex, leaving a path of length $Q-2$ which cannot have length
two. Closing as before gives $Q+2$.

## Forcing two different extensions

Assume now $uv$ is absent and suppose for contradiction that **no**
power-length $u,v$ path in $H-x$ has length at least eight. Label
$u,x,v$ by $2,1,0$. Delete 1 and identify 2 and 0 as $w$. Their two
remaining neighbor sets are disjoint by square exclusion, so $w$ has
degree four and the deficit is $b-1$. Even after deleting edges costing
at most one more unit a dyadic cycle is forced by the order minimum.
It must switch at $w$, as above. Therefore every such test leaves a
**four-edge** path from 2 to 0 avoiding 1 in the original graph with
the corresponding edges deleted. Call such a path a complement.

In particular we can delete any one edge at $w$, leaving its degree
three and costing at most one at the other endpoint. In the two-by-two
table indexed by first and last steps of complements, every row and
column is occupied. Hence two complements differ at both ends. They
must meet internally or they form an eight-cycle, also the length-six
case of [shifted_conflict](../../Erdos64/ShiftedCycles.lean) with
common prefix $0,1,2$. The [triangle-pair lemma](TRIANGLES.md) locates
a triangle at one end. We need the following more detailed local check.

Use the hexagon $0,1,2,3,4,5,0$ and a second complement $2,a,m,c,0$.
For the three distinct interior positions choose from $\{3,4,5\}$
or a fresh vertex labeled respectively $6,7,8$, with $a\ne3,c\ne5$.
Of 22 possibilities eight avoid both four and eight. Relabeling the
union fixing 1 and allowing interchange of 0 and 2 gives these cases.

| Shape | Representative $(a,m,c)$ | Other surviving triples in this class | Possible extra pairs |
|---|---|---|---|
| A | (6,3,4) | (4,5,8) | none |
| B | (4,3,8) | (6,5,4) | (3,8), (4,5) |
| C | (6,3,8) | (4,7,8), (6,7,4), (6,5,8) | (3,8), (6,5) |

Here every shape is induced. Any missing edge away from 1 already has
a path of length three or seven between its ends. The only complements
inside each shape are the two displayed. Since 2 and 0 are saturated,
an extra complement has a fresh middle vertex. Its adjacent pair of
sites must have no path of length two or six within the shape, giving
the last column. In C both extras cannot occur together. Distinct new
middles give an eight-cycle from the two extras, and a common middle
would make a square with 0,5,8. These finite tests are reproduced by
`check_shapes` in [verify_terminal.py](verify_terminal.py).

## Two contacts

For a replacement keep all exterior edges unchanged. The smaller graph
will always be nonempty with deficit at most $b$. Its forced dyadic cycle
cannot stay in the old exterior or in a dyadic-free replacement. With
just two contacts it uses a single local path and a nonempty exterior
path, since a simple cycle changes sides at distinct contacts and an
even number of times. A local path of the same length between the same
contacts in the old graph would give a dyadic cycle there. Thus only a
length missing from the old graph can occur.

In A and B both displayed complements use edge 34. Suppose first 3 and 4
are cubic. Only $L=5$ and $T=6$ in A or $T=8$ in B can have exterior
edges. Their internal degrees are two. The internal $L,T$ path lengths
are $[3,6]$ in A and $[2,6]$ in B, including all integers. In A length
four is realized through 1 by $5,0,1,2,6$.

* If a contact is high, keep the two contacts and replace the other
  five vertices by two fresh vertices forming a triangle with the
  other contact. Join one fresh vertex to the high contact. That
  contact loses one degree for free, and the new degree-two vertex
  replaces 1. The new lengths are two and three. Only length two in A
  can escape. If the forced power were four, the exterior length two
  and old length six would give an eight-cycle. Using the old length
  four through 1 therefore gives $P+2$ with $P\ge8$.
* Otherwise both contacts are cubic. If one were a terminal, a
  nonempty exterior would have at most one crossing edge, so deleting
  the shape would leave deficit at most $b$. With empty exterior both
  contacts would be terminals in addition to 1. The exterior neighbors
  $p,q$ are distinct since a common neighbor closes the old length six
  to eight. Delete all seven vertices and take a fresh copy of A.
  Identify its vertex 5 with $p$ and join its vertex 6 to $q$ by an
  edge. This adds six vertices, restores at least the exterior degrees
  and introduces one terminal. Between $p,q$ the new lengths are
  $[4,7]$, compared to $[5,8]$ in A or $[4,8]$ in B including both old
  links. Only length four in A escapes. The exterior has positive length,
  so $P\ge8$, and the two old links plus the length four through 1
  give $P+2$.

If one of 3,4 is high, by symmetry take it to be 3. In A the symmetry
swaps 0 with 2, 3 with 4 and 5 with 6. In B it swaps 3 with 4 and 5
with 8. Vertex 4 is cubic. Delete 34 after identifying at $w$, at cost
one. A has no surviving complement. In B the only option is an extra
$2,3,9,8,0$ since 4 is saturated. In fact $d_H(3)=4$, since otherwise
deleting both $w3$ and 34 costs just one and kills every complement.
Call this enlarged B with edges 39 and 98 **B+**. It too is induced by
the missing-edge check. Vertices 4,8,9 are cubic as neighbors of high
3. Only 5 and 9 can have exterior edges. Their internal path lengths
are $[3,7]$. Replace the eight vertices by A with 5 and 6 identified
respectively with the retained contacts 5 and 9, leaving contact degrees
unchanged and replacing 1 by a terminal. All new lengths $[3,6]$
transfer unchanged, a contradiction.

## Four contacts

In C, vertex 3 is high, so 4,6,8 are cubic. If $d_H(3)=4$, the
contacts are 4,5,6,8, of which only 5 can have more than one exterior
edge. Use replacement R below.

If $d_H(3)\ge5$, delete $w3$ and 36 after identification at $w$,
at total cost one. This forces the extra $2,6,9,5,0$. Call the
resulting induced shape **C+**. Vertex 5 is now cubic. Indeed if high,
deleting $w5$ and 38 would cost only one and force the incompatible
extra with pair $(3,8)$. Vertex 9 is cubic too. If high, delete
$\{1,2,6\}$ in the original graph. Vertex 3 absorbs two losses, 9
absorbs one, and only 0 costs one, paid for by 1. If 9 were a terminal
delete it too, leaving losses at 0 and 5 paid for by 1 and 9. Both
deletions contradict minimality. Thus the contacts are 3,4,8,9 with
only 3 possibly incident to several exterior edges. Use replacement S.

Remove the local edges and noncontacts. Add the indicated edges, where
labels above 9 are fresh. Keep the exterior unchanged, including all
edges from the contacts to outside vertices.

| Old | New | Edge list | Order change |
|---|---|---|---|
| C | R | (4,5) (4,12) (5,11) (6,10) (6,12) (8,11) (10,11) (10,12) | 8 to 7 |
| C+ | S | (3,4) (3,12) (3,13) (4,11) (8,10) (8,13) (9,11) (9,12) (10,11) (12,13) | 9 to 8 |

In R, 8 loses one degree paid for by removing 1, and the fresh vertices
are cubic. In S, 3 loses one degree for free, 10 replaces 1 as a
terminal and the other fresh vertices are cubic. Other contact degrees
are unchanged. Neither replacement has an internal dyadic cycle.

A forced dyadic cycle cuts out one or two nonempty local paths. With
one, if the exterior passes internally through the contact that can
have several exterior edges, forbid that contact on the local path.
No other contact can occur internally on the exterior. With two paths
all four contacts are endpoints. Require vertex-disjoint local paths
joining the **same pairs**, so substitution preserves a single simple
cycle with the same exterior. For each replacement there are six pairs,
three further pairs with an avoidance requirement, and three pairings.

Write $n$ for the total local length. The table lists all cases in
which a new $n$ is absent in the old shape under the same requirements.
In every listed case there is an old system of length $n+2$ through 1.
All other new lengths transfer unchanged, which is impossible.

| New | Local pair or pairing | Forbidden contact | Exceptional $n$ |
|---|---|---|---|
| R | (4,6) | none | 4 |
| R | (4,8) | none or 5 | 4 |
| S | (3,8) | none | 2, 3 |
| S | (4,8) | none | 4 |
| S | (4,8) | 3 | 5 |
| S | (3,8) and (4,9) | none | 4, 5 |

For reproducibility, compute each pair's list starting with the first
endpoint, appending any adjacent unused and allowed vertex, stopping
on arrival. For pairings take the Cartesian product and discard pairs
of intersecting paths. Record total edge count and whether 1 occurs.
The lists on the new side have 31 and 50 systems in total for R and S.
Compare to old lists by the two tests above. This same enumeration
gives the two-contact intervals and checks internal cycles by closing
paths with an edge.

The exterior length is positive, so $P=4$ would require the pair
$(3,8)$ in S. For $n=2$ the exterior length two closes an old length
six path to an eight-cycle. For $n=3$ the exterior cannot have length
one since 38 was an internal edge. Therefore $P\ge8$. Substitution now
gives the forbidden-by-assumption cycle of length $P+2$ through 1.
This completes the written proof.

## Reproduction and limits

Run from the repository root after the [base setup](README.md)
with the pinned toolchain on PATH.

    python3 scripts/verify_lean.py --fetch-cache
    lake env lean research/ozzy-unrestricted-001/TerminalTransfer.lean
    python3 research/ozzy-unrestricted-001/verify_terminal.py

[TerminalTransfer.lean](TerminalTransfer.lean) checks the two-contact
lengths, internal cycle tests for A,R,S and the two four-contact
transfer conditions by kernel reduction. Its DFS bound of eight edges
suffices on at most nine vertices. Given an injective embedding of the
old patch preserving its edges, `realizes_one` and `realizes_two` close
the recorded local paths with arbitrary simple exterior paths under
the stated disjointness and contact conditions. The latter allows both
orientations and uses the private `close_intervals` helper at this base.
Given a covered new record and those realizations in a dyadic-free
graph, `shifted_cycle` proves the existence of a Mathlib simple cycle
of length $2^k+2$ through the terminal with $k\ge3$. Axiom inspection
of these three theorems reports only members of the repository's
allowed set. The written proof supplies completeness of the enumeration,
the shape classification, minimality, degree counts and extraction of
the exterior from a forced cycle. The repository build and axiom audit
do not include this separate file.

[verify_terminal.py](verify_terminal.py) independently enumerates paths
without a depth bound, checks inducedness, spectra, contact counts,
transfers and the 22 shapes. As a further falsification test it constructs
exterior paths between contacts and enumerates cycles that use them.
For the two-contact replacements it tests both orientations with
exterior lengths 1–32. All 12 forced transfers in 320 trials satisfy
the conclusion. For R and S it tries a single path of length 1–32
or two paths of lengths 1–16 each
with disjoint ends or just the possible high contact in common. It skips
duplicate edges. Of 1,679 R and 1,631 S trials, 28 and 68 respectively
give a dyadic cycle only after replacement. Each such power is at least
eight and gives a cycle longer by two through 1 in the old graph.
These stress tests have finite bounds. The transfer argument has no
bound on exterior length. The result remains conditional on the stated
minimum and awaits independent review.
