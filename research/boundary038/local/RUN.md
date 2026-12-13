# Runs witnessed by vertices on the path and by exterior components

Let $P$ be a longest even cycle in a finite simple graph without
four- or eight-cycles. Open its order anywhere and work on a linear
interval of positions. The same conclusion holds for an unrestricted
longest cycle or a longest path between prescribed terminals. Choose
$h$ vertices **on** $P$ and $t$ components outside $P$, meaning
components of the graph with $V(P)$ deleted. On any subset of positions
assign one letter per position, with these requirements.

* H has an edge to a chosen vertex.
* Z has an edge into a chosen component.

Choose one witness for each letter, fixing both component and edge
for Z. The assignments can be arbitrary when there are multiple choices.
There is no requirement on edges from the $h$ vertices to the $t$
components. After marking at most

$$
             3h+\binom h2+2t(t-1)+18
$$

positions, every unmarked consecutive run of assigned positions has
at most **16 positions**. All intervals below are linear and closed.
At each marking step only intervals avoiding existing marks are
considered. A disjoint-family bound on intervals gives the same
bound for hitting marks by repeatedly taking the earliest right end.

## Initial marks

Mark the $h$ witnesses on $P$ where present. Two H letters two apart
cannot use the same witness, by a four-cycle. Otherwise the interval
extends to a four-edge path between two witnesses. Two disjoint such
intervals for the same unordered witness pair give an eight-cycle,
so $\binom h2$ more marks hit all these intervals.

A close interval has Z endpoints at distance one or two. Give each
chosen component a spanning tree with an extra leaf for every assigned
contact, connected by the chosen incident edge. Leaves represent
positions on $P$. For close intervals with two different components,
use at most $2t(t-1)$ more marks by the
[two-interval switch](../hubs/CLASSIFY.md#switching-two-intervals-of-different-colors).
Indeed two disjoint intervals $[i,j],[k,l]$, $j<k$, with the same ordered
components and the same parity of interval length plus both leaf depths,
admit disjoint tree paths $i$ to $k$ and $j$ to $l$. Replace the two
intervals by these paths and reverse the retained segment between $j$
and $k$. This preserves parity, adding at least four edges and removing
at most four. Equality gives an eight-cycle from the removed intervals
and added paths.

All remaining close intervals have a single component each. Its tree
path between the two leaves is strictly longer than the interval,
since equality requires length two and gives a four-cycle. This already
excludes all such intervals in the unrestricted cycle and terminal
path cases. In the longest even cycle case the path has opposite
parity to the interval. Any two disjoint close intervals have intersecting
tree paths, since otherwise both could be lengthened simultaneously.
Fix one close interval if any and mark all its positions, at cost at
most three. The remaining close intervals all use its component.
Three consecutive Z letters are impossible since the two consecutive
tree distances must be even and the outer distance odd.

If at most five close intervals can be packed disjointly, mark all
positions of a maximum packing at cost at most fifteen. There are now
no close intervals. Five assigned consecutive positions are impossible
as each consecutive triple must have a Z, no two Z are within distance
two, and H cannot occur two apart. This also deals with the cases
having no close interval from the start.

## One center for all close intervals

Otherwise fix six disjoint close intervals. Their tree paths have a
common vertex $v$ by the subtree Helly property. It lies outside $P$.
For any two disjoint close intervals whose paths go through $v$, their
starts belong to different branches of the tree at $v$, and likewise
their ends. Indeed if the starts were in one branch, neither end
could lie there. The paths connecting starts to starts and ends to
ends would be disjoint. The preceding switch applies again because
the two original tree paths each have opposite parity to their interval,
so the total added and removed lengths have the same parity. The same
proof works for ends in one branch.

Each branch therefore meets at most two of the six paths. Every close
interval meets at most three of the six intervals on $P$, so its tree
path meets at least three of the six paths. It must contain $v$.
The branch conclusion now holds for *all* disjoint close intervals.
Write $p(z)$ for the tree distance of any close endpoint $z$ to $v$.
We keep all letters unchanged, including Z when $p(z)=1$.

## Mixed paths of length four

Take a close endpoint $z$ and an H letter at distance $d=1$ or $2$
from it, with $p(z)+d=3$. Consider the hull of the close interval and
that H position, provided it avoids existing marks. From $v$ follow
the arm to $z$, then the segment on $P$ to H, then the edge to its
witness $w$. This is a four-edge path, as $w$ lies on $P$ outside the
hull. In a disjoint family of hulls with the same $w$ and the same
role of $z$ (start or end), the arms to $v$ belong to different
branches except at $v$. Two such paths give an eight-cycle. Thus $2h$
marks hit every such hull.

In a remaining run a close endpoint one step from H cannot have
$p=2$, and one two steps away cannot have $p=1$, whenever the close
interval witnessing that endpoint lies in the run.

## The remaining words

Within an adjacent ZZ pair both arms have the same parity since
the tree path through $v$ is even. For any two positions in the same
component, if the tree distance has the parity of their spacing,
it is at most that spacing, by maximality of the even cycle.

The word ZZHZZ is impossible. Number its positions from zero.
Positions 1 and 3 have odd tree distance by spacing two. Thus the
two ZZ pairs have opposite arm parities. Their two starts and their
two ends are in distinct branches respectively, so
$p(0)+p(3)$ and $p(1)+p(4)$ are odd and at most three.
Both sums must equal three. The H at 2 excludes $p(0)=p(4)=1$
in the sense that neither can be one. Hence $p(0)=p(4)=2$,
contrary to the opposite parities.

The word HZZHHZZHHZZ is also impossible. Number the first Z as
position zero, so the pair starts are $0,4,8$. In particular
$p(0),p(4),p(5),p(8)\ge3$ by the mixed path exclusions.
The first two pairs have opposite arm parities since otherwise
the tree distance $p(0)+p(4)$ is even and greater than four.
The same holds for the second and third pairs. Positions 5 and 8
must then be in the same branch at $v$, since otherwise their
distance is odd and greater than three. Since 0 and 8 are in
distinct branches, the tree distance between 0 and 5 is
$p(0)+p(5)$, odd and greater than five. This is impossible.

Every constant-letter run has length at most two. An internal
single Z would give HZH, excluded by the H spacing. An internal
single H with two Z on each side would give ZZHZZ. Thus on
dropping the first and last letters all internal constant-letter
runs have length two. The resulting word is a segment of the
periodic word HHZZ repeated. Any fourteen consecutive letters
there contain HZZHHZZHHZZ. This proves the claimed run bound
with room to spare.
