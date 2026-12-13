# Two separated links on a wide chain

Use the [contact assumptions and interval notation](../../boundary031/chains/README.md).
In particular the graph is finite simple cubic of girth ten with
no simple dyadic cycle. All ten-cycles are faces, each edge occurs
in one to three faces and each vertex has a missing turn. Take
an interval of degree-two faces of the wide-contact graph $H$,
omitting at least two faces on a ring. Include the outermost wide
contacts on both ends of the interval.

**Theorem (with finite checks).** Suppose the interval has exactly
two internal links, with disjoint face hulls of sizes $m,n$.
Let $h$ count the intervening faces, and put $N=m+n$.
Then
$$
                 h\ge5,\qquad N<4h+20 .
$$
More generally every even length in
$$
               [2N+8+4h,\ 5N-10+4h]
$$
is realized by a simple cycle, so this interval must miss all
powers of two. We do not claim the remaining cases are realizable.

For one clean link of hull size five or six we also prove that
**each exterior face meets the hull in at most one contact**.
A size-six link must be mixed, joining a singleton on one end
face to the center of the outer wide run of the other. A
size-five link must join two singletons by the earlier
[five-face test](../../boundary031/chains/README.md#reproduction-and-coverage).

Run `python3 -B research/boundary032/returns/check.py` from the
repository root. The proof and coverage of this independent
integer calculation follow.

## Opening an unbalanced circuit

The [earlier chain lemma](../../boundary030/chains/README.md)
shows each hull has at least five faces and closes an unbalanced
circuit. Indeed all meetings other than prescribed consecutive
wide runs and the closing link are absent. Such a circuit has
one join of width one and all others of width three. Using
one arc on each face, adding the common joining path precisely
when the selected ends differ, gives a simple odd cycle. Each
interior face offers arcs of lengths 1 and 3. At an end face
they are 1 and 5 when the scheduled edge is its singleton,
or 2 and 4 when it is the center of its other wide run.

Start on the side facing the other hull. Write $abcd$ for the
outer wide path there. We construct simple paths from $a$ to
$d$ inside the hull.

* When the scheduled closing edge on this face is its singleton,
  use the length-five arc. This contains $abcd$. Delete the
  three edges of $abcd$ and its internal vertices from the odd
  cycle. The remaining path has even length and avoids $b,c$.
* When the closing edge is $bc$, take the length-two arc.
  Say it uses $ab$, exchanging the labeling of $abcd$ if needed.
  Delete $ab$, toggle use of $bc$, and add $cd$. In fact the
  path from the rest of the circuit arrives at $b$ or at $c$.
  In the first case continue through $bc,cd$ and in the second
  use $cd$ alone. The opposite terminal $d$ was unused by the
  length-two arc, and the rest of the circuit can meet this
  outer contact only on $bc$. This gives a simple path of even
  length since toggling the join reverses parity.

Thus the first face always contributes two, excluding joins.
At the end we choose the unique closing twist making the result
even. This choice is determined by the actual parity above,
not a free selection in the graph.

Use one such path at each hull. When $h>0$, use both gaps of
each intervening face, omitting its wide runs. Each pair of gaps
connects the two terminals at one end to the two at the other by
a bijection. They form two disjoint strands of total length $4h$.
Together with the two terminal paths they give one simple cycle.
All vertex meetings are on the specified contacts. When $h=0$
the two end paths share a wide contact, but at most one path
can be of the second kind, since the contact has just one
narrow face. At least one path therefore avoids both internal
vertices of the contact. Again the union is a simple cycle.

## Lengths for arbitrary hull sizes

A hull on $m\ge6$ faces gives every even path length in
$[2m+4,5m-4]$. For five faces the lengths 14,16,18,22,26
are always available, by the exact test below.

To verify the interval use bit sets with bit $d$ representing
length $d$. Proceed along the chain, numbering the choices so
equal consecutive bits mean no join edge. This gives the initial
pair of sets $(\{2\},\varnothing)$, then $m-2$ steps with
$(d,e)=(1,3)$ in either order. A step sends $(x,y)$ to
$$
      ((x\cup(y+3))+d,\quad(y\cup(x+3))+e).
$$
Addition shifts a set of lengths. Finish with either $(1,5)$
or $(2,4)$ in either order, then take whichever of
$x\cup(y+1)$ or $y\cup(x+1)$ has even parity. Each nonempty
coordinate after an interior step has a single parity and the
two parities are opposite. The final choice thus agrees with the
actual closure. Componentwise supersets may be discarded by
`prune`, also up to interchanging coordinates. Both gap orders
are tried and every operation preserves inclusion. In particular
the choice at closure is fixed by the retained parity.

The checker tests $6\le m\le13$ directly. For the infinite
tail the following induction certifies the same interval.

### Finite induction on two further faces

Write $m=s+2k$ with $s=14,15$, and set $p=2s+18$. A stored
coordinate $X$ of constant parity represents the following
subset of actual lengths.

1. For $t\in X$ below $p$, use $t+4k$.
2. For $t\in X$ at least $p$, use $t+10k$.
3. Fill $[p+4k,p+10k)$ in the same parity.

The program requires that each $X$ contains its whole parity
in $[p-10,p+10]$. Thus its represented set contains that
parity throughout $[p-10+4k,p+10+10k]$.

For $k=0$ take the ordinary rows for $s$ faces before the
final face. Keep only bits from $2s-2$ to $5s-6$. From any
family of such rows advance by two interior steps. For every
output coordinate $Z$, form a new normalized coordinate
by taking $Z-4$ below $p$ and $Z-10$ at or above $p$, again
keeping only bits from $2s-2$ to $5s-6$. Here each subtraction
precedes the indicated cutoff. Apply the same pruning as before.

To justify this rule, a fixed two-step choice translates an
input by $j$ between 2 and 12. A low retained term $t$
comes from $t+4-j<p+2$ in that input. It can be shifted by
$4k$ even if just above the cutoff, by the dense interval.
A high term comes from $t+10-j\ge p-2$ and similarly permits
the $10k$ shift. Adding $j$ now gives precisely the required
terms for $k+1$. The translated dense interval also covers
$[p+4(k+1),p+10(k+1))$ in its parity for any such $j$.
This argument applies before discarding supersets, and the
normalized subsets transfer by inclusion. For the finish the
translation including closure is between 1 and 9. The same
dense interval allows the low and high shifts with $k$
unchanged, filling the middle as well. Hence covering the
target at $s$ in the stored masks gives the target at
$s+2k$ in actual lengths.

Function `induction` checks the dense interval and target at
every visited family and stops only upon exact repetition of
a family of rows. The transition is deterministic. There are
five distinct families for 14 and six for 15. This proves the
unbounded assertion.

## Small hulls and extra contacts

The explicit graph test `small` uses a line of $m+1$ wide
runs numbered from zero, each a path on four vertices. For
each face, connect one pair of terminals on its two runs by
one edge and the other pair by three edges. Orient the first
run to start its short connection at vertex zero, and each
next run to end the preceding short connection at its vertex
zero. Try both choices of the short connection thereafter.
Identify the final singleton edge with the first singleton or
the central edge of the first wide run in either orientation.
In the mixed case reverse the order of faces first if needed.
The five-face mixed case is already excluded. There are 32
placements at size five and 128 at size six.

Traverse all simple cycles in this graph from their least
vertex in both directions. Reject lengths below ten, 16, 32,
and more than $m$ ten-cycles. Any ten-cycle inside the union
must be a constituent face since the nonprivate edges form
disjoint paths, so a ten-cycle has a private edge of a selected
face. Five placements pass at size five, and 22 singleton pairs
and 26 mixed links pass at size six.

### No further face meets this hull twice

Record every possible site of intersection of an exterior face
with this exact union, using its visible path and old owners.

* An interior wide run permits its central edge, with both
  old owners. Every unused singleton gives one edge.
* A free outer run permits its whole path for a wide partner,
  or its central edge for a narrow one. At the mixed closing
  contact only the whole path remains available, with both
  old owners.

These exhaust all vertex intersections by the contact theorem.
Distinct sites on the new face have disjoint owner sets by
linearity. Fix the first site and its direction and try every
ordered selection of other sites in both directions. The gaps
between them have fresh interiors. Allow every positive gap
length compatible with a total of ten. For consecutive sites,
an old path of length $u$ between the prescribed ends rules
out a gap of length $d$ if $u+d\le10$ or $u+d=16,32$.
Such a union is a simple cycle. Equality to ten is impossible
because the new gap is outside the old union and the old path
between different contacts uses an old private edge. The
routine `paths` visits all simple old paths to depth 31.
No list with at least two sites survives, in any of these
53 placements.

In particular the mandatory wide partner at the first outer
run in a six-face singleton-pair placement meets the core
only there. The program finds a simple old path of length 25
between the two terminals in all 22 cases. The partner supplies
a fresh path of length seven, giving 32. This excludes this
form completely.

For every surviving hull and both choices of the side toward
the other hull, enumerate all simple paths between the two
terminals, forbidding the internal vertices of that run
unless the closing link already uses its central edge. Keep
only even lengths.

## Combining the paths

The two intervals for sizes at least six add to include all
even values in $[2N+8,5N-10]$. With one size five, the five
guaranteed lengths have gaps at most four, so translating the
other interval by them also covers the required range. For
two fives the same conclusion follows directly by adding the
five lengths to themselves. The intervening faces add $4h$.
Write $L=2N+8+4h$ and $U=5N-10+4h$. If $N\ge4h+20$ then
$U\ge2L-6$. For $L$ divisible by four the next power of two
at or above $L$ is at most $2L-8$. Otherwise $N$ is odd,
so $U\ge2L-5$. One hull has even size and contributes an
even upper endpoint $5m-4$, while the odd one contributes
at least $5n-5$, interchanging the labels if needed. Thus
the even-length coverage reaches $U+1\ge2L-4$, enough for
the power at or above $L$. This proves $N<4h+20$.

For $h\le4$ it suffices to check $10\le N\le35$.
For each pair of sizes use the exact masks at five and six,
and the arc recurrence for each larger size. Check all sums
of two masks translated by $4h$ against 16, 32, 64, 128, 256.
Only $(N,h)=(11,2),(23,4)$ miss. In the former case the
hull sizes are five and six. In all missed placements we
can attain 56, and therefore seek a single additional eight.

### The two-face bridge

Place the two remaining faces between the hulls. Orient the
middle wide run to put the first short connection at its
first vertex. Try either terminal on the left hull, either
terminal on the middle run for the next short connection and
either terminal on the right hull. This gives sixteen tests
including all the failed hull pairs with their orders fixed
by putting the shorter hull first.

Every length-56 lift above uses the singleton edge of the first
intervening face, since both strands are used. Any exterior
face meeting this edge must meet the full interval just there.
Indeed if it had another contact, follow the new face away
from that singleton at the endpoint nearer the left hull.
The gap to the next contact has length one through seven, fresh
interior, and must end at a different vertex of degree two in
the interval. At a degree-three vertex both incident edges of
the new face are already present, so it could not be the end
of this gap. Each gap also contains a private edge of the new
face, since distinct contacts are separated by a private edge.
The same single-gap test as above excludes every such path at
all sixteen placements. For equality to ten the old path again
connects distinct contacts. Therefore replacing the singleton
edge by the other nine edges of an exterior face gives a simple
64-cycle. This completes the exclusion for $h\le3$.

### The four-face bridge

It remains to rule out $h=4,N=23$. Whenever a pair misses, the
checker verifies $6\le m,n\le17$ and that each side of size
$r$ supplies every even return in
$$
                      [2r+2,5r-2].
$$
Indeed the retained pair has these lengths and its supersets
do as well. These lengths allow a sum of 104, hence a 120-cycle
including the sixteen edges on the bridge. In addition, a hull
of size $r$ supplies terminal paths of lengths $4j+3$ for
$0\le j<r$. Take both gaps on the first $j$ faces, returning
on the next wide run. No closing link is traversed between
its two owners, since the last face is omitted. For $j=0$
use the initial wide run itself.

Take the singleton of the second bridge face. We again show
that an exterior face there can have no fresh gap of length
1 through 7 from the endpoint farther from the left hull to
any other site. Replace the singleton by nine edges to reach
128. Here are details of the path test in `four`.

* The graph `middle` includes all bridge vertices except the
  internal vertices of the two outer wide runs, which are
  included with the respective hulls. Each bridge face has one
  short gap and one long gap. Orient the next wide run to receive
  the short gap at its first terminal, and try both choices of
  its departure on each face. The singleton endpoint is vertex
  23. Under reversal it becomes vertex 24 in the reversed
  construction.
* For a gap ending at a degree-two vertex inside this middle
  graph, traverse all simple paths from 23 to it. Allow each
  pair of outer terminals to be connected by an edge of any
  of the lengths just guaranteed in the corresponding hull.
  This stands for a simple path with no further intersection
  with the middle graph. Paths in different hulls are disjoint.
  Every gap gives a forbidden sum at most ten or equal to
  16, 32, 64 or 128.
* For a gap ending in the left hull, traverse paths from 23
  or 24 to either terminal of that hull, using the right hull
  as before. The two terminals are leaves of this path network,
  so no path visits the other terminal internally. Reversal
  accounts for gaps ending on the right. For each gap length and
  each terminal record the lengths from 0 to 22 which, appended
  to some such path, make a forbidden sum with the gap. Include
  both assignments of terminal labels. Keep componentwise
  minimal pairs of sets up to interchange, testing both orders
  at the next step. This suffices because a hit persists when
  either set grows.
* Restore every candidate left hull. The function
  `exceptional_words` tries both orders of every internal arc
  pair and all final arc lengths 1, 2, 4, 5. The first arc
  chosen for opening is labeled zero. The actual initial arc
  pair is $(5,1)$ or $(2,4)$, disallowing two wide owners on
  the closing link. The first chosen contribution after opening
  is two in either case. Discard a word only when the resulting
  even path lengths combined with the opposite guaranteed
  even interval include 48 or 112, giving 64 or 128 after the
  bridge. Function `restore` joins corresponding ends across all
  interior wide runs. The closing twist is the unique one making
  the lap along the first arcs odd. For the initial long arc
  the terminals are its first and last internal vertices.
  For an initial mixed contact they are one edge from the
  closing join on its two incident arcs.
* For each size 6 through 17 this gives respectively 10, 3,
  20, 10, 34, 8, 70, 24, 104, 20, 212 and 56 words. From
  each terminal traverse simple paths within the hull to
  depth 22. At every degree-two vertex, for each pair of sets
  above, at least one terminal gives a hit. The two path parts
  meet only at that terminal, and the fresh gap closes a simple
  cycle. Thus no gap to a hull is possible either.

This proves $h\ge5$ without assuming any limit on the size
of the ambient graph.
