# Selection without alternating slots

Use all ten-cycles as faces in a nonempty finite simple cubic graph
of girth ten. Assume each edge is on one to three faces, at every
vertex some turn is unused by all faces, and no simple cycle has
power-of-two length. Use the [A/B reduction](../../boundary028/triple/README.md).
Each contact is an isolated double edge or a path used $2,3,2$
times. The latter has two wide faces using the whole path and
one narrow face using just the middle edge. In the graph $H$
join two faces if they are wide at the same contact. A face of
degree $i$ in $H$ has type $F_i$, with $5-i$ contacts, $i=0,1,2$.

**Selection theorem (computer-assisted).** Take any independent
set $S$ in $H$. In the graph $J$ on $S$ join all pairs of meeting
faces. If $J$ contains no balanced triangle then $J$ is
**2-degenerate**. In particular, on at least four selected faces,
$$
                  |E(J)|\le 2|S|-4 .
$$
There is no slot alternation condition on the meetings in $J$.
The [counting consequence](count.md) applies simultaneously to
selections throughout a component.

An independent family has at most two faces through each contact.
All meetings are precisely one edge and its endpoints. Different
shared edges have disjoint endpoints. Color each face alternately
with bits. The label on a meeting is the sum modulo two of the
colors at a common endpoint, independent of the endpoint.
A circuit is balanced when the sum of its labels is even. This
agrees with [incidence balance](../../boundary028/triple/README.md#linear-contacts-when-no-switch-remains)
after inserting contact vertices.

If the theorem fails, pass to an induced subgraph of minimum degree
at least three. It is still given by a selection as above. As usual
a longest path gives a theta, and two of the three routes have
equal signs. Choose a shortest balanced circuit $C$ **in this
selected graph**. Its order $m$ is at least five. A balanced square
would require wide-wide contacts by the [square classification](../../boundary029/small/README.md).
This also proves the asserted edge bound from 2-degeneracy. A
chorded square is impossible, since its two triangles must be
unbalanced, making their sum balanced. Thus four selected faces
have at most four edges. Delete vertices of degree at most two
until only four remain.

## The simple lift

Delete the incoming and outgoing shared edges at each position.
The two remaining paths have lengths $d_i,8-d_i$ with
$1\le d_i\le4$. Either path can be used. Join successive paths
by the common edge if their ends differ, otherwise just use
the common endpoint. These are the [unit-width choices](../../boundary029/lifts/README.md#scheduled-contacts)
with even total by balance. An additional shared edge between
nonconsecutive faces gives a chord. Such an edge lies entirely
inside one of the two options at each end. If either end avoids it,
the two paths cannot meet since they avoid all common vertices.
Thus avoiding all chords in this way gives a simple cycle.

Switch the colors so each label of $C$ is zero. Any path using
only edges outside $C$ with interior outside $C$ and distinct
ends on $C$ has sum one if its length plus the shorter arc is
less than $m$. This includes chords and paths of length two.
No outside vertex of $J$ has three neighbors on $C$, since three
bits cannot be pairwise different.

Call a chord or a two-edge path via an outside vertex a shortcut
if it is strictly shorter than both arcs between its ends.
There is at most one shortcut for $m\ge9$, and at most one chord
for $m\ge5$. Indeed distinct ones have disjoint interiors by the
three-neighbor restriction. If they have the same two ends their
union gives a shorter balanced circuit. For nonalternating ends,
including one shared end, replace the two disjoint arcs to get
a shorter balanced circuit. For alternating ends, using both
shortcuts with the two pairs of opposite gaps gives balanced
circuits of total length at most $m+8$ ($m+4$ for chords), less
than $2m$ in the respective ranges.

## Orders five through eight

The [finite test](check.cpp) excludes them all. Run

~~~sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary030/selection/check.cpp -o /tmp/selection30
/tmp/selection30
~~~

An optional argument from 5 through 8 checks just that range.

| Order | Words | Even patterns | Cores passing cycle test | Selected extensions possible separately | Wide partner test passes |
|---|---:|---:|---:|---:|---:|
| 5 | 136 | 2,176 | 923 | 8 | 0 |
| 6 | 430 | 13,760 | 8,505 | 704 | 0 |
| 7 | 1,300 | 83,200 | 0 | 0 | 0 |
| 8 | 4,435 | 567,680 | 0 | 0 | 0 |

This specializes the [earlier core construction](../../boundary029/lifts/README.md)
to unit joins, with **different extension tests** required because
minimality holds only in $J$. Here are the precise enumeration rules.

1. Keep the least word of shorter lengths under rotations and
   reflections. Independently try all bits $b_i$ giving the
   agreements of the two option orders across the outgoing
   edges of the faces. For choice bits $x$, the cost at join $i$
   is $b_i\mathbin{\rm xor}x_i\mathbin{\rm xor}x_{i+1}$.
   Test all patterns with the all-short total even.
2. A simple lift of length at most ten, 16, 32 or 64 is impossible.
   In particular a ten-cycle lift uses private edges of different
   faces, whereas a private edge has a unique owner. Each chosen
   arc passes through a private edge between the two contact runs.
   Keep the chordless case only when no such hit occurs. For a
   chord to block every hit, every hit must use the same options
   at both chord ends. Test all nonconsecutive ends and all
   placements in their prescribed options, unrestricted in the
   absence of hits.
3. The flags $A_i,B_i$ say that face $i$ is wide at the incoming
   or outgoing join. Never flag both sides of the same join.
   Removing the lateral edges leaves both options positive odd
   because gaps alternate private edges and odd runs. In the
   option from the incoming end, an extra run begins after
   $A_i+1+2t$ edges and ends strictly before the last $B_i$
   edges. Try these positions at both ends, with run lengths
   one or three, excluding two wide runs at the chord. Identify
   the middle edges. Their direction is fixed by requiring
   opposite colors, as the chord has sum one. In `trycase` the
   first outgoing endpoint colors change by $b_i+d_{i+1}$ from
   $i$ to $i+1$. A point after $X$ edges on option $a$ at $i$
   differs from the first outgoing endpoint color by
   $X+d_i+a$. This gives the orientation formula. Deduplicate
   identical ordered endpoint identifications for each pattern.
4. In this union of faces (the core) test all simple cycles up to
   length 32 by depth-first traversal from their least vertex,
   counting both directions. Reject lengths below ten, 16, 32
   and more than $m$ ten-cycles. In any union of faces an
   additional ten-cycle is impossible since every ten-cycle uses
   a private edge, the nonprivate components being paths.
5. At each position without a chord the minimum degree assumption
   requires a further selected neighbor. Its full intersection
   with the core consists of one or two one-edge sites by the
   three-neighbor restriction. Each site has degree-two ends
   in the core, since the neighboring face leaves at each end
   by another edge. At a single site try its complementary
   nine-edge path. At two sites try both pairings with positive
   lengths totaling eight. Test the requirements separately.
6. When $d_i$ is even, exactly one of $A_i,B_i$ is set. This
   wide run requires a second wide partner, which **cannot**
   be selected. It meets the core in a three-edge site here,
   plus any number of other sites. The first site belongs to
   $i$ and the adjacent position, with $i$ using the entire
   path. At each other contact its intersection with the core
   is one edge or three. Different sites are disjoint and have
   disjoint sets of core owners by linearity. Every common
   vertex is accounted for, since two meeting faces share a
   contact. Again all ends have degree two in the core.
   On a single-edge site the two sets of owners agree. On a
   three-edge site a core face uses the whole path, and each
   interior vertex belongs to the wide owner and possibly one
   narrow owner, with the same owners at both interior vertices.
   These necessary conditions justify `take`. The recursion
   `partner` starts with seven edges left, trying a final path
   or another site in either direction with a positive preceding
   gap leaving at least one edge to close. No bound from shortest
   balanced circuits is applied to this unselected partner.

For each trial the gaps outside the core have fresh disjoint
interiors. At insertion of a gap, every new cycle uses this gap
and an old path between its ends. Function `paths` tests these
simple paths up to total length 32 against the same exclusions.
Allow one new ten-cycle on the final gap and none earlier.
Indeed each gap contains a private edge of the new face, which
is therefore incomplete until the last gap is added. The
enumeration permits more placements than required and never
uses compatibility of two different requested neighbors.

## Orders at least nine

Choose a protected position $p$ at one end of the possible
shortcut, or arbitrarily in its absence. Protect against a
chord by taking the option avoiding its edge, of length at
most five since the discarded option needs at least three
edges. Otherwise choose the shorter option. Number positions
from $p=0$. There is at most one other shortcut endpoint.

At any unexceptional position $u\ne p$ there is an outside
neighbor in $J$. It can meet $C$ only at $u$, in which case
fix the option there traversing its edge, or it can meet one
more position $v$ at distance one or two. In the latter case
require the lift to traverse exactly one meeting edge. This
imposes one exclusive-or condition on the two option bits.
The outside face meets the lift in exactly one edge and its
ends. Replace that edge by the other nine edges to increase
the length by eight.

The [chain extension proof](../../boundary027/tail/README.md#extending-the-contact)
gives $D=\lceil m/2\rceil-2$ successive increases including
this one, for any such start. Its graph argument uses only
minimum degree three, shortest balance and the sign comparisons
above. The translation to simple detours uses only shared
edges with disjoint endpoints. There is no need for the
unrelated contacts to be in alternating slots. Each prefix
is simple because after the first face the next attaches only
to the previous one, on an edge of the new path with fresh
interior for the replacement.

Three consecutive positions avoiding $p$ and the other possible
exception supply either a single start or a two-position start
on neighbors. Take an outside neighbor of the middle position.
If it meets a second position at distance two, take an outside
neighbor at the intervening position. This second neighbor
cannot attach anywhere else on $C$. Such a return would give
another triangle or square sharing an edge with the first square.
Two distinct circuits sharing an edge contain a theta in their
union by taking an excursion off one and its two arcs. Here
there would be a balanced cycle on fewer than $m$ edges.
The needed triple exists by deleting at most two positions.

Now apply the [length calculation](../../boundary029/arithmetic/README.md)
with all widths one. For neighboring starts the exclusive-or
condition prescribes the join cost with both complementary choices
available. For single starts it is enough to fix the specified
arc, except at orders 15 and 16. At order 15 exclude both
neighbors of $p$ as well. At least eleven positions in at most
two runs remain, giving two disjoint triples. Unless a neighboring
start works, the two distinct single starts satisfy the stated
order-15 provision of the length calculation.

### A seventh replacement at order sixteen

Reverse the order if necessary so that positions 1 through 6
avoid both shortcut endpoints. Take an outside neighbor at
position 3. A single start works by the odd-distance provision
of the length calculation, and an adjacent two-position start
also works. Otherwise this neighbor, call it $z$, meets position
1 or 5 as well. Take an outside neighbor $y$ at position 4.
It differs from $z$, and all its meetings with $C$ are in
positions 2 through 6.

Impose both starts simultaneously. The condition for $z$ is one
exclusive-or equation. The condition for $y$ either fixes the
bit at 4 or relates that bit to another one. Since 4 is absent
from the first equation they are compatible. These starts leave
positions 7 through 15 free. By [the six-choice theorem](../../../Erdos64/OddJoins.lean)
six consecutive free positions realize every residue modulo eight
of the forced parity, absorbing fixed neighboring bits into the
outer twists. Choose the total divisible by eight, possible by
balance.

Extend the start at $y$ to six successive detours. The spare
face $z$ cannot occur on this chain since only its first face
meets $C$. Nor can it meet any chain face. Otherwise from $z$
there would be a path through the chain to position 4 of length
at most seven, as well as the two direct edges to its positions.
These three paths meet only at $z$, and any two close with an
arc on $C$ of at most four edges to a cycle shorter than 16.
Their three signs cannot be pairwise different. Thus the
replacement at $z$ remains available even after six detours.
This gives every increment $8j$ for $0\le j\le7$. The initial
length is at most $8\cdot16=128$ and divisible by eight.
The next power of two is at most seven such steps away.

In every case a simple dyadic cycle follows, proving the theorem.
