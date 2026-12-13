# Changing the last link forces a dyadic cycle

**Theorem.** Let a finite nonempty family of vertex-disjoint hexagons
in a simple graph have at most one selected link between each pair.
A link is an edge joining two different members of the family.
Suppose every corner has a selected link, except on one designated
hexagon where a single link suffices. Then the original graph contains
a simple cycle of length $2^k$ for some $k\ge2$.

The graph can have either parity of cycles, unbounded degrees,
chords and vertices outside the family. In particular this proves the
dyadic conclusion for cubic graphs with an induced hexagon factor
and simple quotient. The [arbitrary-degree extension](HIGH.md) also
allows all parallel links compatible with girth six.
No order comparison, classification or solver is used.

The [two-return argument](../../boundary010/hexagon/TWO_RETURNS.md)
leaves a few short profiles. We use the other choice of departure
from the **preceding** block as well. The positions to which two
different endpoints return would need incompatible residues modulo
three.

## Arithmetic of the gap

Use the [hexagon weights](../../boundary010/hexagon/README.md).
Write $A,B,C$ for turn distances one, two and three between the
two contacts in a hexagon. Their possible contributions are
$\{2,6\},\{3,5\},\{4\}$ respectively. Coincident contacts contribute
one. All choices are independent on a ring of distinct hexagons.
Each traversal is a simple arc or a single corner. The disjoint
blocks and specified links give a simple cycle of the resulting
total length.

We will take paths alternating turns $B,A,B,A,\ldots$. A return
link at the end to an earlier block closes a ring. If at least two
turns in that ring are prescribed, the
[length calculation](../../boundary010/hexagon/README.md#the-length-calculation)
shows that an even lift yields a dyadic cycle. It uses only that the
lift itself is even. Throughout, suppose that no dyadic cycle exists.

Here is the calculation for combining returns. Two targets at indices
$i,j$ on a path have gap $g=|j-i|$. For $g>0$, consider a ring
containing the segment between them, with its $g-1$ interior turns
alternating, and any two endpoint turns. For $g=0$ there is just
one uncontrolled turn at the common target. If the other turns of
the ring are those in the first column and the ring lifts to even
length, only the following gaps can avoid a dyadic length.

| Other turns | Possible gaps |
|---|---|
| $B$ | $1,4,10$ |
| $B,A$ | $3$ |
| $B,B$ | $0,3,9$ |
| $B,A,A$ | $2$ |
| $B,B,B$ | $2,8$ |

For verification, let $L,U$ be the minimum and maximum totals.
The mandatory $B$ gives an increment of two, and all other increments
are zero, two or four, so all even lengths from $L$ through $U$ occur.
The contributions to $U-2L$ of $A,B,C$ and a coincident turn are
$2,-1,-4,-1$ respectively. For $g>40$ the alternating interior
contributes at least $19$ and the other turns cost at most $11$.
Thus $U\ge2L-2$ and the least power of two at least $L$ occurs.
For $0\le g\le40$ the [checker](check.py) tries both phases and
each possible uncontrolled distance independently, computing all
attainable sums. Run
~~~sh
python3 research/boundary011/reroute/check.py
~~~

## Returns to the path

Start a longest path of distinct blocks $v_0,\ldots,v_t$ at the
designated block, specifying the links. Require the turn at each
internal position $i$ to be $B$ for $i$ odd and $A$ for $i$ even.
At the endpoint two corners offer the prescribed turn. Their
distance from each other is always two. Pick a link at each. By
maximality both land on the path, and neither can go to the
predecessor since only one selected link joins a pair of blocks.
Thus $t\ge2$. Both returns have odd lifts.

Whenever we combine two odd returns below the new ring has even
lifts. Indeed a lifted length modulo two is the number of links
plus the sum of the alternating colors of all link contacts,
coloring each hexagon independently. This holds also at coincident
contacts. Adding two return lengths therefore cancels the common
links and retains exactly the links of their symmetric difference.

Write $S,U$ for the endpoint's target indices. The ring along
the segment between these targets and back through $v_t$ has the
single extra turn $B$. The targets are distinct since the two
links have different departure contacts and the quotient is simple.
By the table $|S-U|\in\{1,4,10\}$. In particular they have
different residues modulo three.

## The alternative departure

Put $p=t-1$ and let $D$ denote the turn prescribed at $t$.
At $v_p$ choose a link at the **other** corner offering the prescribed
turn from the incoming contact. Its target cannot be $v_{p-1}$ or
$v_t$ because those pairs of blocks already have selected links.

If it reaches an earlier $v_Q$, this return too must lift to odd
length. Combine it with each return from $v_t$. The resulting ring
goes through $v_p,v_t$ with turns $B,D$ respectively. When the
targets coincide this is a triangle of blocks, still a simple ring.
Thus both $|Q-S|$ and $|Q-U|$ are multiples of three by the table,
a contradiction.

Otherwise replace $v_t$ by the new target, obtaining another longest
path with unchanged prefix. It too gives two odd returns to indices
$S',U'$ of different residues. Combine **any** return from each
of the two possible endpoints. The ring between the targets now
goes through the two endpoints and $v_p$, with turns $D,B,D$.
By the table every cross gap is two or eight. Thus the two residues
of $S,U$ are disjoint from the two residues of $S',U'$ modulo three.
This is impossible, proving the theorem.
