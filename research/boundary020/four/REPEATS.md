# A local test allowing repeated pentagon visits

Use the four occupied positions, two-edge links and prescribed
pairing $12,34$ of the [switching theorem](README.md). Drop both
restrictions on the resulting circuits. A circuit may visit both
pairs at a pentagon, and two circuits may meet many times.

**Theorem.** Take one circuit of length $s$ in links and five
distinct other circuits, each meeting it. Suppose there is an
integer $M\ge1$ such that

* the five other lengths are in $[35M,s]$,
* among these six circuits each visits both pairs of at most
  $M$ pentagons,
* any two of the six share at most $M$ pentagons.

Then the host has a simple dyadic cycle. No restrictions on the
other circuits are needed. For example, this applies if **every**
circuit has length at least $35M$ and the two multiplicity bounds
hold globally. A longest circuit then has at least $33M$ visits
shared with others and thus meets at least 33 other circuits.

## Counting internal pentagons

Form the intersection multigraph $K$, putting an edge per pentagon
between the circuits that use its two pairs, with a loop for a
repeated visit by one circuit. A loop counts twice towards degree.
For any connected set of $r$ circuits let $N$ sum their lengths and
let $e$ count the pentagons used twice by the set, including loops.
The [switching formula](README.md#joining-circuits) still gives
every length
$$
                    3N+r-1+3k,\qquad 0\le k\le N-2e.          \tag{1}
$$
Indeed each circuit is initially realized in the host using the two
disjoint short edges at any pentagon it visits twice. Its links
are distinct and have disjoint interiors, so this is a simple
cycle. Switch at the distinct pentagons of a spanning tree, which
uses no loops and at most one of any parallel edges. Leave both
short edges at all other doubly visited pentagons. There are
$N-2e$ singly visited pentagons available for independent changes
of length three. In a subset of the six, $e\le(r+\binom r2)M$.

## Four sizes of connected sets

Assume a failure. Use the center and subsets of its five chosen
neighbors, of lengths denoted by $u,v,\ldots$. For a pair
$t=s+u$ we have $e\le3M$. Let $4^a$ be the largest power of
four below $3t+1$, and set $L=(4^a-1)/3$. The upper endpoint
$6(t-e)+1$ of (1) must be below $4^{a+1}=12L+4$ since this
power has the correct residue. Hence
$$
                        L+1\le t\le2L+3M.                    \tag{2}
$$
Use the $L$ from the smallest pair sum. Then $s+35M\le2L+3M$,
so every pair sum is at most $2s\le4L-64M$. The next possible
range starts at $4L+2$. Thus (2) uses the same $L$ throughout.
Also $2L\ge67M$.

For any three circuits including the center, $e\le6M$ and
$N\ge L+1+35M\ge L+e$. If $N\le2L$ then (1) attains
$2\cdot4^a=6L+2$. Thus
$$
                           s+u+v\ge2L+1.                     \tag{3}
$$

For any five circuits including the center, $e\le15M$ and
(3) gives $N\ge2L+1+70M\ge2L+e$. If $N\le4L$ then (1)
attains $4^{a+1}=12L+4$. Thus $N\ge4L+1$ in every such
choice. The upper bound $u\le2L+3M-s$ from (2) yields
$$
                   4L+1\le s+4(2L+3M-s),\qquad
                   s\le(4L+12M-1)/3.
$$

Finally take all six. Summing the five preceding lower bounds
for sets of five gives $4N+s\ge5(4L+1)$. Since $e\le21M$
and $2L\ge67M$,
$$
           N\ge14L/3+4/3-M\ge4L+1+21M\ge4L+1+e.
$$
On the other hand (2) and $3s\ge2L+1$ from (3) give
$$
          N\le10L+15M-4s\le22L/3+15M-4/3\le8L+1.
$$
These inequalities put $2\cdot4^{a+1}=24L+8$ in (1), a
contradiction.

The same proof only needs the smallest of the five neighbor
lengths to be at least $8M$ if its sum with $s$ is at least
$69M$. Indeed this still gives $2L\ge66M$ and a common $L$
by (2), and $8M,16M$ suffice for the increments in the
three- and five-circuit arguments respectively.

## Parity when two simple circuits meet repeatedly

In a failure, if two circuits $C,D$ each visit distinct pentagons
but have $q\ge2$ pentagons in common, then **all three numbers**
$q,|C|,|D|$ are even. In particular the
[switching theorem](README.md) needs no separate intersection
hypothesis when the circuits are simple and all but at most one
have odd length.

At a common pentagon, the two circuits use pairs $12,34$ in some
order. On each circuit call the incidence at 2 or 3 preferred.
For each arc of $C$ between consecutive common pentagons, either
both ends use the preferred incidence or neither does. If just
one end does, choose the arc of $D$ using its preferred incidence
at that same end. The arcs together form a simple ring of blocks,
since the interior of the chosen $C$ arc misses $D$. Exactly
one end turns far, impossible. Thus the preferred and nonpreferred
arcs alternate on $C$, giving even $q$.

Now a nonpreferred $C$ arc of length $l$ closes with either $D$
arc to give exactly two far turns. If those two arc lengths are
$j$ and $|D|-j$, both $l+j$ and $l+|D|-j$ must be of the form
$(4^a-1)/3$ with $a\ge2$. Both are 5 modulo 16, so in fact
$2l+|D|\equiv10\pmod{16}$. In particular $|D|$ is even.
Interchanging the circuits proves that $|C|$ is even too.
