# An exact test for one replacement against every exterior path

Fix $P$ as in the [seven-region reduction](README.md).
Suppose a nonempty graph of deficit at most two avoiding $P$
exists. Minimize order over **all** such finite simple graphs,
then minimize edge count, then maximize the number of triangles.
Call this minimum $H$. This is stronger minimality than choosing
a subgraph of a given example. The previous proof gives terminals
$x,y$, the 3-connected completion $J=H+xy$ and the lower bound
of three on every nonempty proper induced deficit in $H$.

## When a smaller substitute works

Consider any nontrivial three-edge cut of $J$ and take the shore
$U$ away from $x$. The edges have distinct ends on both shores.
Since the only possible missing edge $xy$ on this side is itself
a cut edge, $D(H[U])=3$. The three inside ends are its three
degree-two ports, every other vertex has degree at least three.
Index the edges by $1,2,3$ with exterior ends $b_i$. Call an
index active if its edge belongs to $H$. At least two are active.

For each pair of distinct active indices define
$$
 M_{ij}=\{d\in[1,15]\cap\mathbb Z :
     \text{some simple }b_i\text{–}b_j\text{ path in }H-U
      \text{ has }p-d\text{ vertices for some }p\in P\}.
$$
For an inactive pair use the empty set. Let $M$ be their
union and $q(I)$ the number of pairs meeting a set $I$, meaning
$M_{ij}\cap I\ne\varnothing$.

Replace the entire shore by a listed region of smaller order,
assign its incidences by any bijection and keep only the active
linking edges. This preserves simplicity even for the singleton
because the exterior ends are distinct. Exterior degrees are
unchanged and the replacement contributes exactly one unit
of deficit per inactive incidence, just as the old shore did.
There is no internal cycle in $P$. For the original pieces this
follows recursively from the joins $111,133,177$ with their
actual turns, and for the other three see [the check](regions.txt).
A simple cycle meeting both shores must cross exactly twice.
It consists of one simple path on each side and the two links.
Its edge length is the sum of the two **vertex counts**.
Thus a replacement avoids $P$ exactly when its passage set
at each active pair avoids $M_{ij}$. In particular any such
smaller replacement would contradict minimality.

Here is the entire test. A row says exactly when **every**
incidence assignment for that region is blocked. Each listed
condition is necessary in the minimum whenever the region
is strictly smaller than $U$. Ranges are inclusive.

| Replacement | All assignments blocked exactly when |
|---|---|
| 1 | $1\in M$ |
| 3 | $M$ meets $[2,3]$ |
| 7 | $M$ meets $[4,7]$ or $q(\{3\})\ge2$ |
| 15 | $M$ meets $[6,15]$ or $q([4,5])\ge2$ |
| $K$ | $M$ meets $[3,7]$ |
| $A$ | $M$ meets $[3,8]$ |
| $B$ | $M$ meets $[4,8]$ or $q(\{3\})=3$ |

Indeed all pairs have the common interval. When it is clear,
a 7 or 15 can put the one pair without the extra counts
wherever desired, so at most one pair may forbid an extra count.
For $B$ only one pair gets the extra count 3 and it can be
any pair. This checks a single assignment against **all**
exterior witnesses, including paths through a third exterior
end. It makes no independence assumption about different
exterior paths.

For example, if $|U|>15$ and $xy$ crosses this cut, there
is one active pair. Its exterior must simultaneously supply
a vertex count of the form $p-d$ for $d=1$, for some
$d\in[2,3]$, for some $d\in[4,7]$ and for some $d\in[6,15]$.
The powers may differ. A path in $U$ of the complementary
vertex count for even one of the four witnesses is fatal.

## What can survive as a whole shore

**Neither $K$ nor $A$ can be such a shore.** The original 7
has all pair spectra contained in those of $K$ and of $A$.
For $A$ this strictly decreases order. For $K$ the replacement
keeps the order and edge count but increases the triangle
count from one internal triangle to two. Neither old nor new
graph has any triangle crossing the cut, whose edges form
a matching. This contradicts the tie break.

**If $B$ is such a shore, all three links are active.**
In the numbering of its [table](README.md#seven-exact-regions)
the exterior must satisfy
$$
                 3\in M_{12}\cap M_{13},\qquad 3\notin M_{23}.
$$
Indeed the current region forbids every member of $[4,8]$
in $M$ and forbids 3 on pair $2,3$. The smaller 7 now
requires both other pairs to forbid 3. In particular each
has a simple exterior path on $p-3$ vertices for some
$p\in P$ with $p\ge8$. **No path on the same pair can be
shorter by one through five vertices**, since that would
allow the old region to use a count from 4 through 8 at
the same power.

This also fixes the route through every other disjoint
three-edge shore of listed type traversed by one of these
witness paths, provided that shore avoids both path ends
and the two linking edges used to enter it avoid $U$.
The path crosses it exactly twice by parity. If its internal
passage were above the minimum of the exact interval,
decreasing by one would contradict the preceding exclusion.

## A choice with genuine cuts at every substituted site

There is a version of the [seven-region theorem](README.md)
for this global minimum in which the only nonsingleton sites
are **3, 7, 15 and $B$**, and every $B$ requires both paths
just proved. Here we retain the large-core conclusions and
the lift tests. We do not require the extra statement about
all proper induced subsets of $F$ in item 3 of that theorem.

Start with $J$ rooted at $x$. Among all shores away from $x$
of cuts of size three whose induced graph is outside the list,
take one of least order. Include the trivial candidate $H-x$,
which is outside the list by the closing argument. Complete
the chosen shore by contracting its opposite side to $v$,
or just use $x$ for the trivial candidate. For a nontrivial
cut both shores are connected, the cut is a matching, and
contraction preserves 3-connectivity as in the
[completion proof](../irregular/README.md#completion-and-contraction).
All three root neighbors are cubic by the deficit equality.
Now contract nontrivial three-edge cuts away from $v$ to
reach a primitive graph. Every contracted site lifts to
a strictly smaller shore in $J$ away from $x$, still with
exactly three outgoing edges. Therefore it is on the list,
and the preceding tests apply to it. The proofs excluding
small cores and cubic planar cores carry over verbatim with
their respective sets of powers.

This version controls individual replacements in the actual
ambient graph $H$. A primitive $J$ may have no nontrivial
three-edge cut at all. In that case these exterior tests alone
give no contradiction. They also do not show that local
witnesses from different cuts are globally incompatible.
