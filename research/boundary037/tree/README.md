# Independent shortenings through a single component

Let $P$ be a longest simple terminal path of its parity between
two fixed vertices, or a longest simple cycle of its parity, in
a finite simple graph. Let $D$ denote its length. All conclusions
apply in particular to a longest terminal path and to a longest
even cycle. For a cycle open the order at any one edge, which
will be retained throughout.

Use any $r$ distinct positions of $P$ with neighbors outside
$P$. At each used position select one such neighbor.
Use a spanning tree of each of the $c$ components containing
the selected neighbors in the graph outside $P$. Adjoin to
these trees a separate leaf copy of each position, adjacent
to its selected neighbor. This gives a forest $F$ disjoint
from $P$. More generally one can use any forest outside $P$
containing the selected neighbors, then adjoin those leaves.
Use $\Delta\ge2$ as an upper bound on degrees **including**
the leaves in $F$. There is no degree bound on $P$.

**Theorem.** There are $t$ independent positive even shortenings
of $P$ satisfying
$$
               r\le16t+4(16t+1)(c+16t(\Delta-1)).           \tag{1}
$$
In particular, for just one component with $r\ge5$ contacts
and $\Delta\le3$, there are $\Omega(\sqrt r)$ such shortenings.
This holds even when the component itself has cycles and no
two of its contacts are consecutive. For many components with
$\Delta\le3$ and $r\ge8c$, (1) gives
$\Omega(\min\{\sqrt r,r/c\})$.

There is a second bound, particularly useful in the dense case.
For $r\ge24$ set $L=\lceil24D/r\rceil$. We can take at least
$$
           \frac{r}{6L\Delta(\Delta-1)^{\lfloor L/2\rfloor-1}}     \tag{2}
$$
independent shortenings with the **same even saving** in
$[2,L]$, for a single component. With fixed positive contact
density and bounded $\Delta$ this gives linearly many equal
steps. The proof of (2) uses only contacts in a single tree.

Independence here means that for every subset $X$ there is a
simple path with the given terminals or a simple cycle, as
applicable, of length
$$
                             D-\sum_{i\in X} d_i
$$
where $d_i\ge2$ are the even savings. In the path case one
can also close each path by any fixed return meeting the used
graph only at the terminals. In particular this is available
inside the [return reduction](../../boundary034/rotations/BRIDGE.md).

## The elementary exchange

Give the positions indices along the path or opened cycle.
Root each tree of $F$ arbitrarily. Color each used position
by the parity of its index plus the depth of its leaf.
Two positions of the same color in one tree have forest
distance of the same parity as their spacing along $P$.
Replacing the intervening segment by their tree path preserves
parity. The result is simple because the interior is off $P$.
Consequently the tree distance cannot exceed that spacing.

For three positions $i<j<k$ of one color in one tree let
$Y$ be the minimal subtree joining their leaves. Its median
is the meeting point of the three arms, each of positive
length since the contacts are leaves. Let $b$ be the length
of the arm to the middle position $j$. Writing $d$ for
forest distance between leaves, we have
$$
 \begin{aligned}
 u&=j-i-d(i,j)\ge0,\qquad v=k-j-d(j,k)\ge0,\\
 k-i-d(i,k)&=u+v+2b\ge2 .
 \end{aligned}                                                  \tag{3}
$$
Thus within the support consisting of the closed interval
$[i,k]$ on $P$ and the subtree $Y$ we can save any of
$0,u,v,u+v+2b$. These numbers are even. Pairwise disjoint
supports allow all choices simultaneously. After identifying
each leaf with its own position, the replacements have
disjoint interiors, meet $P$ only at their own two ends and
occur in order, so they always produce the asserted simple
paths or cycles.

If the graph has girth $g$, the two shorter spacings in (3)
are each at least $\lceil g/2\rceil$. Indeed the forest path
and the corresponding segment make a simple cycle, and the
forest path is no longer than the segment. In particular,
in a single tree $r\le 2+2D/\lceil g/2\rceil$, by applying
this spacing argument separately to each color.

## Piercing an interval and a subtree

Here is a forest version of the
[two-interval estimate](../../boundary036/long/HAMILTON.md#an-interval-packing-estimate).
Take a finite family of pairs $(I,S)$, each consisting of a
nonempty interval on a linearly ordered path and a nonempty
subtree of a disjoint forest. If the largest number of
pairwise disjoint supports $I\cup S$ is $t$, there is a set
of at most $16t$ vertices meeting all supports.

Give supports $A$ nonnegative weights $x_A$ with sum at most
one through each vertex. Let $W$ be the maximum total weight.
An interval has a first point and a subtree has a unique vertex
nearest the root of its tree. If two subtrees meet, one such
nearest vertex is in both, since both nearest vertices lie
on the root path to any common point. The analogous assertion
holds for the first points of intersecting intervals. Charging
each intersecting pair to one of these two points on one of
the supports gives
$$
                \sum_{\{A,B\}:\,A\ne B,\ A\cap B\ne\varnothing}
                       x_Ax_B\le2W .
$$
Independently sample supports with probabilities $x_A/4$
at the optimum. The expected sample size less the number
of conflicts is at least $W/4-2W/16=W/8$. Removing at most
one support per conflict proves $W\le8t$.

By finite linear programming duality there are nonnegative
point weights of total $W$ giving weight at least one to
each support. On each side consider the intervals or subtrees
with weight at least $1/2$. These can all be hit using at
most twice the total weight on that side. Indeed, treating a
path as a rooted tree too, take a remaining subtree with
deepest nearest vertex, mark that vertex and remove everything
it hits. Every intersecting subtree is removed by the nearest
vertex property. The successive chosen subtrees are therefore
disjoint and each costs at least $1/2$. One side of each
support has weight at least $1/2$, proving the bound.

Apply this to **all** supports from (3). Remove at most $16t$
marks. There are at most $16t+1$ remaining path intervals and
at most $c+16t(\Delta-1)$ remaining forest components. At
most $16t$ contacts have lost their own position or leaf.
For the rest, each combination of a path interval and a
forest component contains at most two contacts of each color.
Otherwise a surviving triple would give an unhit support.
This proves (1). The corresponding packing gives the claimed
even savings by (3).

## Short spans and many equal steps

In a single tree take the larger color class. In order along
$P$ take successive disjoint triples from that class, discarding
a final remainder. This gives at least $r/6-1$ triples with
disjoint closed intervals. The sum of their spans is at most
$D$, so at least
$$
                        r/6-1-D/L\ \ge\ r/12
$$
have span at most $L$. Their subtrees have diameter at most
$L$ by (3) and its two shorter-distance bounds.

A vertex in such a subtree lies on the path between two of
its leaves, and so is within distance $\lfloor L/2\rfloor$
of one of the three leaves. All triples use disjoint leaf sets.
At an internal vertex of the full tree there are at most
$$
                      B=\Delta(\Delta-1)^{\lfloor L/2\rfloor-1}
$$
leaves within that distance. Indeed root there and bound the
branches by trees with at most $\Delta-1$ children per vertex.
A branch has at most $(\Delta-1)^{h-1}$ leaves within distance
$h\ge1$ by induction, including when it stops early. At a leaf
at most one triple occurs. Thus each vertex lies in at most
$B$ subtrees. Repeatedly choosing the deepest nearest vertex
as above packs at least $r/(12B)$ subtrees. Grouping their
positive outer savings in (3) by the at most $L/2$ possible
values gives (2).

Even without a density hypothesis the
[subset-sum argument](../../boundary036/long/HAMILTON.md#extracting-an-arithmetic-progression)
gives a progression with at least $t/\log_2(D+1)$ steps of
some even stride, since all savings together total at most
$D$. Neither the starting length nor the stride need make
a dyadic hit possible.

The [caterpillar example](EXAMPLE.md) has linear contact
density at any fixed girth of the form $4a+1$, even with all
off-cycle vertices cubic. It witnesses the need to use
additional structure on the cycle to improve the order of
the spacing bound.
