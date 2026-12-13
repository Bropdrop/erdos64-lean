# A single usable contact at balanced orders five to eight

Take a family of simple ten-cycles in a simple graph $G$. Call the
cycles faces and let $H$ be their simple intersection graph. Two
intersecting faces share exactly one edge and its endpoints, with
no edge shared by more than two faces. On each face mark five
alternating edges as slots. All shared edges are slots, but some
slots may be unshared. Use the [alternating-color labels](../../boundary026/README.md#a-signed-circuit-in-the-intersection-graph)
on $H$. A balanced cycle has even label sum.

**Theorem.** Suppose every face has at least **three** neighbors.
If a shortest balanced cycle of $H$ has length $5\le m\le8$,
then $G$ has a simple cycle of length a power of two at least four.
Triangles in $H$ are allowed. There is no girth condition on $G$.

The argument uses the [both-arcs lemma](../clusters/README.md)
on induced squares and the [finite check](check.py) below.
At orders seven and eight it needs no lower degree bound.

## Sign and incidence rules

Fix a shortest balanced cycle $C$ of length $m$. Flip the choice
of colors separately on its faces to make all labels on $C$
zero. This is possible by balance and preserves every cycle sum.
Use sign $+1$ for label zero and $-1$ for label one. Signs of
paths are multiplied along edges.

Every chord of $C$ has negative sign by minimality. Two chords
with nonalternating ends, allowing a single common end, give
a shorter balanced cycle by replacing their two disjoint arc
interiors. Each replaced arc has length at least two. With
alternating ends the cycles using both chords and either pair
of opposite gaps are balanced. Their lengths add to $m+4<2m$.
Thus there is at most one chord.

In fact we may exclude **all squares** in $H$. Each square
must be unbalanced by minimality of $m$. If induced, it gives
a simple 32-cycle by keeping both arcs in each of the four faces.
That proof uses only the two circuit slots on each face and their
alternating positions. If chorded, the square is the sum of
two triangles, each unbalanced by minimality. The square is
then balanced, impossible. In particular a pentagon with a chord
is excluded since it contains a square.

A two-edge path between different vertices of $C$ through an
outside vertex has negative sign. Closing with the shorter arc
gives a cycle of length at most $2+\lfloor m/2\rfloor<m$.
An outside vertex therefore cannot touch three vertices of $C$,
since three edge signs cannot be pairwise different. Two outside
vertices cannot both touch the same pair, or they would give a
balanced square. These rules do not require triangle exclusion.

## Lifts using exactly one of two contacts

Use the [simple lift](../../boundary026/README.md#a-simple-lift-with-length-divisible-by-eight).
On each face take one of the two paths between its incoming and
outgoing slots. Number faces $0,\ldots,m-1$ and write $d_i=1$ or
$3$ for the short length and $8-d_i$ for the long length. Bit
$x_i=1$ chooses the long path. Join successive paths along the
common edge when the contacts differ and at a single vertex when
they agree. Let $b_i$ be the join costs when all paths are short.
The length is
$$
 L(x)=\sum_i ((1-x_i)d_i+x_i(8-d_i))+
       \sum_i(b_i\mathbin{\rm xor}x_i\mathbin{\rm xor}x_{i+1}).
$$
It is always even by balance. At each face exactly three slots
are internal to the two paths together. A path of length $2t+1$
contains $t$ such slots and avoids the endpoints of all internal
slots of the other path.

In the chord case discard a switch tuple only if **both** ends
of the chord use their respective path containing the chord slot.
The protected end can change with the choice of switches.
The remaining tuples give simple cycles. Indeed the only potential
intersection between nonconsecutive faces comes from the chord.
A join between consecutive faces meets each path at its intended
endpoint only.

The checker first looks for any direct power of two. If none
occurs, it uses all allowed tuples giving length 24 as targets.

For each internal slot other than a chord slot let its signature
be the set of target tuples using it. A slot with a nonempty
signature that leads to an outside face $W$ immediately works
if $W$ meets no other vertex of $C$. If $W$ also meets another
face of $C$, the slot there must have **exactly the same**
signature to block this argument. Otherwise choose a tuple in
the symmetric difference. It traverses exactly one of the two
slots and avoids both endpoints of the other. Thus in either
successful case $W$ meets the lifted cycle precisely along one
edge, which can be replaced by its complementary nine-edge path,
giving a simple 32-cycle.
In particular the second contact of $W$ does not have to be
absent from the graph.

For each nonempty signature at face $i$, let $s$ count the
corresponding slots and let $h$ count the other faces of $C$
with at least one such slot. Count the available positions before
deciding which are unshared. At most $h$ slots at $i$ can be
blocked by the same signature elsewhere, since only one outside
face can link any given pair. Consequently
$$
                 M_i=\sum_{\text{nonempty signatures}}(s-h)_+
$$
is a lower bound on how many slots at $i$ must be **unshared**
if this argument gives no detour. Each origin has at most two
unshared slots, so any $M_i\ge3$ suffices.

## Coverage and reproduction

[check.py](check.py) iterates over every short length bit
and every join bit, keeping $m+\sum b_i$ even. These are
$2^{2m-1}$ input patterns. Only evenness is needed, so unused
patterns that no graph realizes cause no loss of coverage.
For a chord rotate and reverse to place its ends at $0,j$,
$2\le j\le\lfloor m/2\rfloor$. At either end choose a path
that contains the chord slot. The only possibilities are the
long path for short length one, and either path for short length
three. Thus for each nonzero gap there are $9\cdot2^{2m-3}$
patterns. The exact position within the chosen path only
subtracts one from the corresponding slot count.

For each input the code tests all switches. A direct witness
survives the chord unless its two endpoint choices simultaneously
select the paths containing the chord. If no direct witness survives,
discard also the target tuples using both chord slots. For the
remaining target tuples, the code lists for each slot the choices
traversing it. It groups equal lists at the same origin, counts
other origins with that list and computes the lower bound in
`margin`. Each arc choice need only be tested once at a given
face since all its internal slots have the same signature.

The table gives the numbers needing the detour argument, in
order of gap zero (no chord) and then gaps $2,3,\ldots$.

| Order | Residual counts | Patterns with $\max M_i=2$ |
| ---: | --- | ---: |
| 5 | 16, 98 | 14 |
| 6 | 1, 27, 21 | 0 |
| 7 | 0, 0, 0 | 0 |
| 8 | 0, 0, 0, 0 | 0 |

The checker requires $\max M_i\ge3$ in every residual case
except the chorded pentagon, where it requires at least two.
The fourteen exceptions of score two all contain a square in $H$
and were settled above. They are also covered independently by
the [separate pentagon check](../pair/README.md).

Run from the repository root with Python 3.10 or later

~~~sh
python3 research/boundary027/isolated/check.py
~~~
