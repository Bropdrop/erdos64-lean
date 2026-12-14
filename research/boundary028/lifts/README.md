# Short balanced circuits with rail thetas

Use the [block graph](../rails/README.md) $H$ of ordinary faces
and rail thetas, with the same assumptions including the absence
of a dyadic simple cycle. We exclude shortest balanced circuits
of lengths five to eight. This completes the cases after the
[small circuits](../diamond/README.md) and the
[long induced chain](../rails/README.md#a-short-balanced-circuit-is-necessary).

## Accounting for extra meetings

Let $C$ be such a shortest balanced circuit of order $m$.
Switch colors on blocks so that its labels vanish. Any chord
has sum one. There is at most one chord by the
[two-chord argument](../rails/README.md#protecting-the-circuit-and-finding-a-starting-detour),
which only needs $m>4$. An outside block has at most two
neighbors on $C$. Indeed a length-two path through it joining
two circuit vertices has sum one, by closing along the shorter
arc of length at most $\lfloor m/2\rfloor$. Three incident
bits cannot differ pairwise. Also at most one outside block
can meet any given two circuit vertices, or we have a balanced
square. These observations allow triangles and unbalanced squares.

Each circuit block has two scheduled contacts. On a rail theta
choose a ten-cycle containing both. When both lie on one rail
we may also require the ten-cycle to contain the chord mark
if there is one, since that needs at most one further rail. Delete the two scheduled
edges on each ten-cycle and take one of its remaining arcs.
At each junction use the shared edge if the arc ends differ,
and just their common vertex otherwise. A chord between two
blocks is harmless if at least one arc avoids the extra mark
there, including its endpoints. This is the only possible
additional intersection. Every other mark encountered by a
chosen path is traversed in full, since its endpoints have
degree two inside the block. Unused marks are avoided entirely.
So all allowed lifts are simple. They are even by balance.

A lift of length at most ten is impossible. Girth gives at
least ten. Each path between scheduled marks uses an edge
exclusive to its block, since all marks are vertex-disjoint.
Every ten-cycle belongs to one block, so it cannot traverse
exclusive edges of different blocks.

## Basic options

Number the blocks from zero. At each block number the two
options 0 and 1, shorter first. The first length $d$ determines
the second $8-d$. Label the contact ends locally by the option
using them. At the join after position $i$ let $b_i$ be the
cost with both options 0. With choices $x$ the cost is
$b_i\mathbin{\rm xor} x_i\mathbin{\rm xor} x_{i+1}$.
The checker tests all join bits giving even total length.

Here are the numbers of additional marks on each arc before
allowing for a chord.

| Block and scheduled marks | $d$ | Option 0 | Option 1 |
|---|---|---|---|
| ordinary, nearby | 1 | 0 | 3 |
| ordinary, separated | 3 | 1 | 2 |
| same rail | 1 | 0 | 2 |
| different rails, nearer the same terminal | 2 | 0 | 2 |
| different rails, nearer different terminals | 4 | 1 | 1 |

For different rails, option 0 goes via the terminal nearer the
incoming mark. The distances from the two incoming ends to their
respective terminals are 1 and 3. On the outgoing side in this
terminal order they are 1 and 3 or 3 and 1. A distance of three
passes one extra mark. These facts give the table.

## An outside detour

For each additional mark other than the chord, take its
**signature**, the set of allowed lifts of length 24 using it.
If the outside neighbor there meets no other circuit block, a
nonempty signature gives a simple 32-cycle by replacing that
edge with the other nine edges of a face in the neighbor.
If it meets two blocks, their two signatures must agree.
Otherwise a lift in the symmetric difference again meets the
neighbor in exactly one edge, with the same result.

So for each nonempty signature present at $r$ different positions,
every one of those positions can have at most $r-1$ marks of
that signature. Indeed their outside neighbors must all be
different, and they must pair to distinct other positions by
the balanced-square exclusion. The function `forced` checks for
a violation.

When $d=1$ we count just two marks on option 1. If there are
three they have identical signatures. A chord on that arc
can be included among the two counted, still leaving at least
one. Thus this lower bound never hides a position supporting a
nonempty signature. The omitted rail of a theta contributes
nothing to the basic options.

## Exhaustion and extra paths

[check.py](check.py) generates every word in $1,2,3,4$. Adjacent rail
thetas are allowed. We keep the least
word under rotation and reversal. The direction may be chosen
before labeling options, since reversing preserves the table
and every possible join bit is tested. No identification of
join patterns is made.

A basic hit has length at most ten or a dyadic length at most
64. If there are hits, a chord must block all of them. Try each
nonconsecutive pair of positions as its ends. All hits must
induce the same pattern of arc choices at these positions.
Both arcs in that pattern must contain a mark. Remove one mark
at each end, discard all tuples making both these choices, and
test the signatures of the remaining basic lifts.

If there are no hits, test the extra paths below for no chord and
for every possible chord. In this case we allow the chord on any
mark, including one on a third rail absent from both basic arcs.
The sentinel triple of negative indices represents no chord and
uses zero masks. A negative pattern alone allows all marks at
the given two ends.

For cases still undecided, `extra` allows a third rail. At a
different-rail position choose independently which terminal
to use on the way in and out. When these differ, include the
whole third rail of length five, passing its two marks. The
new path is simple because the scheduled rails are distinct
and the added rail has fresh interior. Its two outer pieces
still have lengths one or three as in the table. Bits of value
1 and 2 record the other marks on the incoming and outgoing
rails. Bits 4 and 8 record the third rail marks. For odd $d$
keep the two basic options, using disjoint masks of the stated
sizes. Join costs now use the outgoing and next incoming bits.
For a forced
basic pattern try each actual chord mark on its specified arcs.
Reject a path tuple using both chord marks, test the others
directly and recompute the signatures. Every case gives a hit
or a forced detour.

| $m$ | Word and join patterns | Patterns requiring extra tests |
|---|---|---|
| 5 | 2,176 | 381 |
| 6 | 13,760 | 219 |
| 7 | 83,200 | 0 |
| 8 | 567,680 | 192 |

Run `python3 research/boundary028/lifts/check.py` to reproduce.
