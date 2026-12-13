# Orders five through eight after merging short circuits

This argument uses the ten types in
[blocks.py](../merged/blocks.py). Assume the graph of blocks is
simple, intersections are exactly shared marks, each spare mark
leads to another block and the marks at each block have disjoint
ends. As in the [O/T argument](../lengths/README.md), the blocks
have ten-cycles through all their marks. The faces are all
ten-cycles of the original cubic graph of girth ten, grouped by
block. Assume there is no simple dyadic cycle.

Call U and Q flexible. The others, O, T, B, R, S, V, W and X,
are bipartite and use the signs from alternating colors. A circuit
is eligible if it contains a flexible block or has even sign sum.
Take a shortest eligible circuit $C$ in the graph of blocks.

**Theorem (finite checks).** If $C$ has order $m$ with $5\le m\le8$,
then all its blocks belong to O, T and B. This excludes every
placement involving a newly merged block and also every placement
involving U. The calculation permits any number of the new blocks.

## Reducing to lengths

Use the [signed meeting argument](../long/README.md#meeting-restrictions),
now with Q treated as U. In particular at most one chord is possible.
The same lifting rule applies. Take a simple path in each block
between its two scheduled marks, avoiding their unused endpoints.
The cost of a join is zero if the ends agree and one otherwise.
A chord is harmless if at one endpoint its mark is avoided.
All spare marks touched are traversed in full because their ends
have degree two in their block. With the chord protected the lift
is simple. A length at most ten is impossible since the paths
include edges exclusive to different blocks, whereas every
ten-cycle belongs to one block.

### No flexible block on the circuit

Suppose at least one position is R, S, V, W or X. Choose a fixed
position $p$ protecting the chord, leaving at least one such
position $v$ free. This is possible since either chord end works.
If there is no chord use any other position for $p$. Fix a path
of length at most 12 at $p$ avoiding the chord mark there, as
verified below. The length of the lift is always even by balance.
We leave all other paths free.

For order five only, permit the following additional option at
$v$. A path using at least five spare marks may be lengthened
by eight. Indeed each exterior neighbor of $v$ which also meets
another circuit position gives a two-step return of sign one.
Two such returns cannot end at the same other position, since
there would be a balanced square. So at most four marks lead
to nonfresh neighbors if there is no chord incident to $v$.
If a chord is incident to $v$, no two-step return can end at
the other chord endpoint. It would make a balanced triangle
with the chord, which also has sign one. Thus including the
chord mark at most four are still unavailable. Of the five
marks, at least one therefore leads to a block meeting the
circuit only there. Its ten-cycle replaces that mark by a
nine-edge path with fresh interior. No simultaneous replacements
are needed in this case.

### A flexible block on the circuit

Let $v$ be a flexible block. There is no chord, since at least
one shorter circuit through it would contain $v$. At the preceding
position $p$ fix a path of length at most 12. Now every exterior
neighbor of $v$ is fresh. Otherwise a return to another position
of $C$, closed along the shorter arc, would give a shorter
circuit containing $v$, since $2+\lfloor m/2\rfloor<m$. Also,
no two such neighbors are adjacent, by the same argument with
a triangle. Thus if the path through $v$ uses $r$ additional
marks we may add $8t$ for **any** $0\le t\le r$, by taking
disjoint ten-cycle detours on those marks. These remain simple
cycles. No parity restriction is imposed on the lifts in this
calculation.

## Finite verification

Run `python3 -B research/boundary030/medium/check.py` from the
repository root. The [program](check.py) performs the following
exhaustive calculations.

For each block and every ordered pair of different marks, follow
simple paths from either end of the first until they reach the
second, forbidding the other end of the first. Record the spare
marks encountered. Check the bound of 12 for the fixed position,
including avoidance of any specified spare mark for every signed
type. For free positions the possible triples $(x,y,w)$ specify
the two endpoint bits and path length, including the permitted
extra eights at the designated position only. Call this option
set $D$. The incoming and outgoing twists are arbitrary, allowing
all orientations of the mark identifications.

### Local pruning with both joins

For each option set use the four sets of costs
$$
 P_{ab}(D)=\{w+(x\mathbin{\rm xor}a)+(y\mathbin{\rm xor}b):
                            (x,y,w)\in D\},\qquad a,b\in\{0,1\}.
$$
These include both joins when the neighboring paths are fixed,
with twists absorbed into the labels $a,b$. If another option
set has a subset at all four entries, replace $D$ by it in the
search. The two indices may independently be flipped, because
the corresponding twists are arbitrary. The replacement preserves
every length needed in the following direction. Given a lift
for the reduced system, keep both neighboring paths and choose
an original path with the same combined cost. Undo substitutions
one position at a time. This works even for adjacent positions
because at each step **both** joins are included, whatever the
current neighbor endpoints are. The fixed path at $p$ is unchanged.
At $v$ the resulting cost may include an allowed detour, which
is available regardless of the other paths. All representatives
at $v$ come from the same distinguished family being tested.
Elsewhere they come from the permitted unrestricted family.
For signed types the parity for each choice of neighboring end
bits is unchanged, by nonempty inclusion and the alternating
colorings.

### Segment calculation

Start at $p$ and go round the other $m-1$ positions in order.
Two sets of lengths are indexed by the next incoming bit, with
the preceding join already charged. Initially these are
$\{0\},\{1\}$ in either order. For each option $(x,y,w)$
translate the $x$-set by $w$ and include it at outgoing bit $y$.
If this gives sets $A,B$, the next sets are
$$
                        A\cup(B+1),\qquad B\cup(A+1)
$$
in either order. These are the bit masks in `advance`. After
each position discard componentwise supersets, allowing bit
interchange since either orientation of the next join is tried.
Every further update preserves inclusion. Both final sets are
tested, so the join into $p$ is also arbitrary.

For signed circuits, reverse the traversal if necessary so that
$v$ is in the first half of the free string, including the middle
position. Try every such location. For flexible circuits the
first free position is $v$. Translate each final set by every
fixed length from one through twelve. In the signed case skip
odd totals since they cannot come from a balanced circuit. All
lengths in each final signed set have the same parity. The test
for flexible circuits never skips a set. In every required case
the set contains a direct hit, of length at most ten or one of
16, 32, 64, 128, 256.

| Order | Signed final state counts by location of $v$ | Flexible final states |
|---|---|---:|
| 5 | 48, 60 | 668 |
| 6 | 49, 47, 41 | 312 |
| 7 | 55, 53, 50 | 324 |
| 8 | 64, 61, 59, 59 | 378 |

This proves the theorem under the given block and intersection
hypotheses.
