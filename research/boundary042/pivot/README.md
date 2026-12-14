# A matching on decagon blocks, with unrestricted triangles and squares

**Theorem.** Let a finite simple graph contain a nonempty
collection of pairwise vertex-disjoint ten-cycles called
blocks. Choose a matching of edges between distinct blocks,
called links. Suppose every vertex of every block is covered
by a link, with one exception allowed in the following sense.
On one designated starting block a single link suffices.
If two links join the same pair of blocks, require that the
shorter circular distances of their contacts on **both**
blocks belong to $\{3,5\}$. Then the original graph contains
a simple cycle of length $2^k$ for some $k\ge2$.

In particular a matching whose projection on blocks is
simple needs no cycle restrictions in the projection. This
applies to any cubic graph with a spanning ten-cycle factor
whose remaining edges join different blocks and project
simply. The theorem makes no inducedness or girth assumption.
It also works with chords, other vertices and higher degrees
whenever the required matching can be selected. We make no
claim that an arbitrary minimum-degree-three graph has such
blocks or such a matching.

The argument is computer-assisted. The key change from
[the single pivot](../factor/README.md) is to keep the
actual positions of returns and test simple cycles that can
use a block more than once. The calculation forces the turn
at the **penultimate** pivot. Taking a different turn there
then gives the [contradiction](FINISH.md).

## The last pivot

Suppose no simple dyadic cycle exists. Use the
[turn arithmetic and parity](../factor/README.md#arithmetic-and-parity).
For a turn of shorter distance $d$ the two weights including
a link are $1+d$ and $11-d$. All turns here are positive
by the matching. In a ring of distinct blocks each choice
of arcs lifts simply. The parity is the sum of link labels
around the ring, where a link has label one plus the two
endpoint colors in alternating binary colorings of the
blocks, modulo two.

Take **any** longest path of distinct blocks from the start
whose internal turns in forward order are
$$
                     T,1,T,1,\ldots,\qquad T=\{2,4\}.
$$
Its length in links is at least one. Use the last block
at odd forward index as pivot (the start has index zero).
Retain the prefix through this pivot and label the blocks
**backwards** from there by $0,1,\ldots$. Number pivot
corners so that the arrival from block 1 is at zero.

As in [the four departures](../factor/README.md#the-four-departures),
take the four links at pivot corners $z=2,4,6,8$. Their
destinations are distinct and avoid block 1 since their
distances to each other and the arrival are two or four.
A departure either returns directly to a prefix block of
index $x\ge2$, or reaches a child outside the prefix.
At a child take both exits at distance one from arrival.
Both lead back to prefix indices $x\ge1$ by longestness
and the parallel-link rule. These two siblings have
different targets, since their turns against each other
are two. The longest path extended beyond the pivot by
at most one link. If it did, its actual continuation is
one of these child departures, by the prescribed turn
and the matching.

Use $h=0$ for direct and $h=1$ for child returns. A return
together with the prefix from its target to the pivot
has $n=x+h$ alternating scheduled turns ending in $T$
if direct and one if via a child, and one target turn.
For two returns use the [comparison ring](../factor/README.md#comparing-two-returns)
on the links in exactly one of the returns' rings. For
gap $g>0$ there are $n=g-1$ intervening scheduled turns,
two endpoint turns and a pivot turn in $T$, plus one
turn of one per child. Siblings instead of the pivot
and child turns use just one turn of two at their shared
child. For gap zero use one turn between the contacts
instead of the intervening and endpoint turns. These
are simple rings of distinct blocks and the comparison
is even for returns of the same parity.

## A finite coordinate system

We use only the following two [long-range bounds](../factor/README.md#uniform-bounds-on-even-rings).

* Every even return has $x\le4$. Indeed when $n\ge4$
  the only surviving single profiles have $n=5$ with
  three turns of one among the scheduled turns, so end
  in one and use a child. For $n<4$ this bound is automatic.
* Any two returns of equal parity have gap at most six,
  since at larger gaps $n\ge6$ in the comparison.

For clarity, the parts of [the arithmetic verifier](../factor/check.py)
used are precisely the loops with $4\le n\le49$ for singles
and $6\le n\le49$ for comparisons. None of these rings is
a square, and all have minimum length at least ten by
positive turns. For $n\ge50$ the same interval proof applies
with at most five extra turns. We do **not** invoke the short
exclusions or the single-pivot conclusion of that theorem.

On each positive-index block orient its ten corners so
the contact towards the pivot is zero and the contact
away from the pivot, if present, is $p_x\in T$ for even
$x$ and $p_x=1$ for odd $x$. This is possible by the
schedule. Write $c$ for a return's contact at its target.

If odd returns exist and their smallest index exceeds
eight, translate **all odd targets only** by subtracting
the same multiple of four to put their minimum in
$[5,8]$. Otherwise leave all indices unchanged. Thus
every index in the new coordinates lies in $[1,14]$.
All even targets are still on the original prefix at
indices at most four. When translating, retain the
original $p_x$ for $x\le4$ and copy the turns at and
beyond the first odd target to their translated places.
Fill any gaps and unused positions arbitrarily following
the schedule. We need only $p_1,\ldots,p_{13}$.

The following checks are valid even after translation.

* The individual parity is preserved, since removing
  four consecutive scheduled positions removes two turns
  of each kind, with even total weight. All completions
  of the missing schedule have the same parities.
  Shortened odd rings are tested only for powers, so
  pass automatically. Even rings are unchanged.
* Every comparison within a parity class uses the original
  endpoint coordinates and intervening turns. Mixed pairs
  need no ring test. A contact $c$ cannot be zero, or equal
  $p_x$ if another target lies farther back. Two returns
  at the same target must use distinct contacts.
* In a concrete graph keep only prefix links from $x$ to
  $x+1$ before the last target for which **$x<4$ or $x$
  is at least the first odd index**. If there is no odd
  return keep the whole needed prefix, which ends by four.
  Thus no artificial edge across a shortened gap is used.
  Every retained link, return, child and whole decagon
  maps injectively to the real graph on these blocks.
  In particular a simple dyadic cycle here is genuine.

## The finite test and its output

[The C++17 checker](check.cpp) loops over all 64 words
of thirteen turns. For each departure it chooses either
a direct target or two sibling targets, keeping every
choice passing the preceding tests. The two children’s
exit corners on a single child can be interchanged by
reflection, so siblings are ordered by target with the
smaller at child corner 1 and the larger at 9, arrival
at zero. Distinct children are disjoint from one another
and from the prefix. The ring masks shift by every allowed
weight at each turn. At most 17 turns are tested at once,
so 200 bits suffice.

For each complete choice the checker builds the concrete
graph just described. It numbers a vertex by ten times
its block plus its corner, using blocks 15 through 18
for children. Each rim with at least two used contacts
is represented by the paths between consecutive contacts,
recording **actual lengths**, including two different arcs
when there are just two contacts. They have disjoint
interiors containing no used contact. Other rims may be
ignored. From a directed return edge the checker extends
a vertex-simple path until it closes at the start. It
rejects only for total length $4,8,16,32,64$. An immediate
reversal contributes just two and cannot be accepted.
A longer accepted closure expands to a simple cycle of
exactly that length. Exhaustion of all possible cycle
lengths in these concrete graphs is unnecessary.

Every surviving configuration has four direct returns
and $p_2=2$. Up to reflecting the pivot the following
is its table, with the assignments of 4 and 8 optionally
interchanged.

| Departure | Target | Contact | Parity |
|---|---:|---:|---|
| 2 | 3 | 5 | even |
| 4 | 7 | 6 | odd |
| 6 | 8 | 2 | odd |
| 8 | 9 | 5 | odd |

The checker also verifies $p_8=4$ in these coordinates.
Undoing translation puts the odd targets at $r,r+1,r+2$
for $r\ge7$. As there is no child, the pivot itself is
the endpoint. This holds for **every** longest path.
[The second pivot](FINISH.md) excludes this table and
proves the theorem.

## Replay

Run from the repository root.

```sh
python3 research/boundary042/factor/check.py
g++ -std=c++17 -O3 -Wall -Wextra research/boundary042/pivot/check.cpp -o /tmp/pivot042
/tmp/pivot042
python3 research/boundary042/pivot/finish.py
```
