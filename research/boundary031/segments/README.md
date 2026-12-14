# Arbitrarily large orders with several simultaneous detours

Use the [final simple graph](../README.md) and a shortest eligible
circuit $C$ of order $m\ge9$. The flexible types are U,Q,D,E.
All other types have alternating colorings. Assume no simple
dyadic cycle. We extend the [segment proof](../../boundary030/segments/README.md)
to the three-face path P and all 150 placements E from its
double links.

## Two kinds of replacement on the same lift

The [meeting argument and chain construction](../../boundary030/long/README.md#successive-detours)
use only simplicity, minimality, eligible signs and the local
exit tests below. At a position $u$ off the possible chord
there are at most two exterior neighbors meeting $C$ again.
Fix a path at $u$ using a mark leading to a fresh neighbor.
The construction gives an induced chain
$u,z_1,\ldots,z_{m-3}$, where $z_1$ meets $C$ only at $u$
and later blocks have no edge to $C$. Each step adds 8, 12
or 16 to the lifted length. At any step we can instead add
eight and stop. These choices include a sequence of increments
from zero to at least $8(m-3)$ with gaps at most eight, all
multiples of four.

In a circuit with D or E we will use **additional** replacements.
For any flexible position $v\ne u$ all its exterior neighbors
are fresh, by closing a two-step return with a shorter arc of
$C$. In fact exterior neighbors at any two such positions are
distinct and pairwise nonadjacent, since
$3+\lfloor m/2\rfloor<m$. Two exterior neighbors of the
same flexible position cannot meet either, by the triangle
through it.

At most **one** of these neighbors at each $v$ can meet the
chain. No such neighbor is on the chain. No such neighbor can
even meet $z_1$, by closing a path of length three from $v$
to $u$ through $z_1$. If two distinct neighbors of $v$ met
$z_i,z_j$ with $2\le i\le j\le m-3$, there would be an
eligible circuit through $v$ of length
$4+j-i\le m-1$, including the case $i=j$. Hence when a path
in a reserved position D or E uses $t$ spare marks, we may
add any of
$$
                8s,\qquad 0\le s\le\max(0,t-1).
$$
Take the other nine edges of a ten-cycle in each chosen
neighbor. These replacements are simple and simultaneous
across positions and compatible with **every** prefix of
the fixed chain. This assertion needs no hypothesis about
disjointness of arbitrary paths elsewhere in the graph.

## Replaying the segment bounds

Run `python3 -B research/boundary031/segments/check.py`. The
[driver](check.py) enumerates the paths in each block and
checks the [four local conditions](../../boundary030/segments/README.md#local-calculation).
Every entrance lies on a ten-cycle. Four other marks are
available individually on 10-, 14- or 18-cycles through it,
with either an 18-cycle or three exits on ten-cycles. This
justifies the chain argument also when the circuit itself
uses only older types. At every position three spare marks
are each reachable on paths of length at most 12, or 15 for
D and E. A signed position allows protection of any one
specified spare mark at cost at most 12. The parity and
greedy path inequalities are checked before adding any
extra detours.

If the circuit uses only O,T,B use the [original argument](../../boundary030/long/README.md#all-larger-orders).
Otherwise use the following three tests, in the first applicable
row. Choose the start of the reserved segment in the indicated
family. A flexible circuit has no chord, so fix just a neighbor
$u$ of the chosen position. In the last row fix one position
protecting against the possible chord and an adjacent $u$,
neither equal to the chosen position, as in the earlier proof.
Write $q$ for the number of fixed positions and $h$ for their
cost including any intervening join.

| Start | Further positions allowed | $q$ | Bound on $h$ | Segment size $k$ | Bound on $2A-B$ |
|---|---|---:|---:|---|---|
| D,E | All | 1 | 15 | 1 to 3 | $27+3(k-1)$ |
| U,Q | All except D,E | 1 | 12 | 2 to 4 | $33+3(k-2)$ |
| P,R,S,V,W,X | All signed | 2 | 25 | 2 to 4 | $23+3(k-2)$ |

Extend a failing segment one position at a time, always trying
all allowed types, ordered marks and incoming twists. There are
at least seven consecutive free positions, so one direction
always provides enough positions. The [checker](check.cpp)
uses the endpoint recurrence and tests from the prefix of
[the earlier checker](../../boundary030/segments/check.cpp).
A profile records the length and endpoint bits of each option,
incorporating the incoming twist. On D,E this includes the
additional replacements just proved. We may ignore any
individual option longer than 60, since the check only needs
positive witnesses.

The reduction `prune` forms the four cost sets at each position
for the possible outside endpoints, including both joins. A
profile can be discarded if another profile in its role has
subsets in all four entries. This reduction preserves every
segment length used in the proof. Indeed from a realization
using the smaller sets, replace one position at a time while
fixing the paths on the other positions. The two joins can
be repaid at the same total cost including the replacement
path. At the outgoing join any twist is absorbed by changing
the specified outside bit. The same operation works next
to a previously replaced position. Only costs transfer,
so when using additional detours choose the actual neighboring
blocks in the final realization. They are available by the
compatibility argument above. Keep the retained profile's
particular witnesses $a,b$ throughout this transfer. The actual
minimum might decrease, in which case recomputing it could
lose the stated bound on their difference. For signed segments
nonempty containment preserves the fixed parity for each
outside presentation.

For either boundary bit on each side the test requires pairs
$a,a+4$ of segment costs in every required residue modulo four.
For signed segments use both residues of the available parity,
otherwise all four. Take the least start $a$ in each test, at
most 40, and the greatest qualifying start $b\le a+52$.
Use the maximum $A$ of the minima and minimum $B$ of the
chosen upper starts. The finite tests verify the table.
The replay visits the following tuples after pruning and the
earlier stopping tests. These counts refer to the checker's
ordering of the retained profiles.

| Family | Singles tested | Pairs | Triples | Quadruples |
|---|---:|---:|---:|---:|
| Signed | — | 276208 | 374784 | 109312 |
| U,Q | — | 281184 | 278400 | 44544 |
| D,E | 16450 | 19161500 | 10649760 | — |

## Why the bounds suffice

Fill the remaining positions greedily from the fixed part,
charging each minimum cost $l$ including its entry join.
Choose the small segment start making the resulting length
$L$ divisible by four. With the same fixed part $L+4$ is
also available. Replace each greedy path in turn by an
alternative of length between $2l-3$ and $l+9$ excluding
its join, resetting the segment to the retained minimum of the
required residue. Finally take the larger start in that
residue, giving $L'$ and $L'+4$. We have
$$
  2L-L'\le h+3(m-q-k)+2A-B\le 3m+36\le 8m-9.
$$
Every total here is an actual simple cycle, and the chain
works throughout. Each increase is at most $10+2+40=52$
or, at the last step, at most 52. Rounding the last bound
on $2L-L'$ down to a multiple of four gives $8m-12$.

The chain extends each pair to every multiple of four from
its lower member through $8m-20\ge52$ above it. If $L$ is
not itself a power of two, let $P_0$ be the next power.
Then $2L\ge P_0+8$, so $L'\ge P_0-(8m-20)$.
The first crossing of this threshold permits reaching $P_0$
exactly. This contradicts the starting assumption.
