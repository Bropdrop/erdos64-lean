# Triangle-free intersection graphs, balanced orders at least eight

We finish the [ten-cycle theorem](../README.md) with girth at
least **four** in the intersection graph $H$. Let $C$ be its
shortest balanced cycle, with $m\ge8$. Use the notation and
signed shortcut argument in that proof. The lift is simple
after protecting one end of the possible chord. Write $L$ for
its length and $T$ for its number of shared edges internal to
the chosen face paths, so $T\ge L/2-m$. Eligible detours and
their conflicts have the same meanings as there.

## Two-edge connectors

Call a two-edge connector local if its ends are two steps apart
on $C$. All others are shortcuts by triangle exclusion. For every
local connector the label sum differs from the sum on either
arc, since it closes a square with the two-step arc. A vertex
outside $C$ cannot have three neighbors there. Otherwise the
three gaps between them have length at least two each. Each
gap closed by its two attachments makes a cycle of length at
most $m-2$. They would all be unbalanced, but their sum modulo
two is $C$. Thus distinct two-edge connectors have disjoint
interiors.

Local connectors have edge-disjoint two-step arcs on $C$.
Otherwise two different squares sharing an edge give a theta
in at most seven edges and hence a shorter balanced cycle.
So at most $\lfloor m/2\rfloor$ of them occur.

Suppose also that a chord or a nonlocal two-edge connector is
present. A local connector must straddle one of its endpoints,
meaning the middle of the two-step arc is that endpoint.
Indeed if it does not, the local arc lies entirely on one
side of the shortcut. Replace this arc by its connector and
the *other* side by the shortcut. The losses in parity cancel
and the shortcut strictly decreases the length. The result is
simple, including when there is one common endpoint. Both
endpoints cannot coincide as pairs, since the shortcut is
either a nonlocal connector or a chord that would form a
triangle. This proves the straddling rule, allowing at most
two local connectors. With a chord even straddling fails.
The alternating-ends argument gives two balanced cycles of
total length $m+6<2m$. It only needs the parity changes,
which hold also for a local connector.

At $m\ge9$ there is at most one nonlocal two-edge connector by
the shortcut inequality. With a chord there is none, for all
$m\ge8$. Thus without a chord and for $m\ge9$ we lose at most
$2\lfloor m/2\rfloor$ from $T$ in obtaining eligible outside
faces. Indeed if there is a nonlocal connector we lose at most
six, two per connector. With a chord the only loss is at most
one for that chord itself.

## Eight through fifteen

Fix the protected position if there is a chord. Otherwise fix
any one position arbitrarily, except at order eight where we
keep both choices. The [finite check](check.py) shows the
following for **every** balanced pattern of short lengths
and junctions. Either a choice gives a dyadic cycle directly,
or we can achieve the indicated length.

| $m$ | Extra condition | Length | Eligible faces at least | Detours needed |
| ---: | --- | ---: | ---: | ---: |
| 8 | No chord | Direct | | |
| 8 | Chord | 40 | 11 | 3 |
| 9 | | 48 | 7 | 2 |
| 10 | | 48 | 4 | 2 |
| 11 | | 48 | 3 | 2 |
| 12 | | 56 | 4 | 1 |
| 13 | | 56 | 3 | 1 |
| 14, 15 | | Direct | | |

The third column implies the fourth by $T\ge L/2-m$ and the
loss bounds above. Any three eligible vertices include two
nonadjacent ones. Among six there are three pairwise
nonadjacent ones as in the main proof. Thus we can reach 64
in all the remaining rows.

Here is the coverage argument for the length calculation.
An arc choice has label zero for short, one for long, and
length $d$ or $8-d$, $d\in\{1,3\}$. Each join has length
$b\mathbin{\rm xor}x\mathbin{\rm xor}y$ for the neighboring
choices $x,y$ and the input bit $b$. For a given prefix of
face data, keep the two sets of possible lengths ending in
each choice. They are encoded as bitsets with bit $j$
representing $j$. Extend by adding the join and arc lengths
for both choices and both possible preceding choices. This
is `step`. The final join, `close`, uses the initial choice.

At order eight with no chord we enumerate all $2^{15}$ even
patterns, tracking both initial choices for the **same** data.
For a fixed initial position we may label its prescribed choice
zero, absorbing a flip into the two adjoining bits. The initial
length can be any of $1,3,5,7$. We enumerate all subsequent
short lengths and join bits by extending all states and discarding
duplicate pairs of sets. Equal pairs admit exactly the same sets
of lengths for each continuation. On closing with each final bit
we test every even state. Every closed set has uniform parity
since flipping one choice flips the costs of two joins and
changes the arc by an even number. The numbers of distinct
states for orders eight through fifteen are respectively
7,496, 9,748, 12,032, 14,352, 16,704, 19,272, 21,928 and 24,792.

## Orders at least sixteen

Use eight consecutive free choices avoiding the protected end.
Take long paths at the other unprotected faces. We can arrange
simultaneously
$$
                        8\mid L,\qquad T\ge 2m-6 .
$$
Indeed, the eight free faces have eight short lengths and
nine bordering and internal junction bits. For each of the
$2^{17}$ patterns, `supply` maximizes the number of internal
shared edges by the last choice and the length residue modulo
eight. At each face it adds the join cost and the chosen
length $d'$ to the residue and $(d'-1)/2$ to the count.
The two exterior choices are fixed and absorbed into the
boundary bits. Equal states with smaller counts can always
be discarded because any suffix has the same effect on both.
After adding the last join, all four residues of the required
parity are possible with at least twelve shared edges **each**.
Since the total lift is even one of those residues makes it
divisible by eight. The other $m-9$ or more long faces
contribute at least $2(m-9)$.

We claim that there are at least $T-m-2$ independent eligible
detours. First charge at most two losses for the chord, nonlocal
two-edge connectors and all conflicts giving three-edge shortcuts
together. In detail, a chord and a nonlocal two-edge connector
cannot coexist. Either of them excludes any three-edge shortcut
from a conflict of eligible faces by the shortcut inequality,
since the interiors are disjoint. If neither occurs, the
three-edge shortcuts have pairwise intersecting interiors by
that same inequality. Their outside edges are pairwise incident
and hence have a common end if any exist, by triangle exclusion.
Discard that one eligible face.

Each remaining conflict gives a three-edge connector with a
corresponding arc of length one, two or three on $C$. Its
endpoints are distinct since $H$ is triangle-free. Consider
these arcs together with the two-step arcs for local two-edge
connectors. They are all edge-disjoint. Otherwise two distinct
cycles of lengths at most six share an edge and supply a theta
on at most eleven edges. Each two-step arc pays for the two
possible lost attachments of its local connector. Each remaining
conflict costs only one face, paid for by its arc. This costs
at most $m$ more in total, proving the claim.

Let $P$ be the least power of two at least $L$. We need
$q=(P-L)/8$ detours. For $16\le m\le21$ there are at least
$m-8$ available. When $L\le128$ we need at most seven. Otherwise
$136\le L\le8m\le168$, so we need at most fifteen and have
at least $L/2-2m-2\ge24$. For $m\ge22$ use $P\le2L-8$
and $L\le2m+2T$. Then
$$
 q\le(m+T)/4-1\le T-m-2,
$$
where the last inequality is $3T\ge5m+4$ and follows from
$T\ge2m-6$. Replacing the indicated number of edges by their
nine-edge detours now gives a simple $P$-cycle.

Run `python3 research/boundary026/long/check.py` to reproduce
the two finite calculations.
