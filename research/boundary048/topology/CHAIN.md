# Preserving contacts on a subdivided wall

This supplies the disjoint regions used in the [width proof](WALLS.md).
We give the contact argument explicitly. In a wall subdivided
arbitrarily, disjoint paths can hit the **same** subdivided edge.
Contracting that edge to a grid vertex need not preserve the
distinctness of their ends. We only contract for the disjoint
horizontal connections described below. The other ends are paired
in the original subcubic graph.

We use [Chuzhoy](https://arxiv.org/pdf/1410.0276), Sections 2.2,
4 and 5, with $T=\binom t2$. Take a chain of $N(N-2)$ basic
walls as in Theorem 4.1, with
$$
 z=20r+80+24t,\qquad N(N-2)-2\ge l+200T+100.
$$
Its union $W'$ is a subdivided wall of height $z$, consisting
of a row of disjoint basic walls joined along the rows. Ignore
the two end walls. In each other basic wall take a rectangular
subwall $B_i$ inset by $8t+12$ rows and columns on each side,
with perimeter $\Gamma_i$. These rectangles have both dimensions
at least $20r+40$. We also use the larger rectangle $L_i$ given
by the $2t$-core in Section 5, keeping the full width of that
basic wall.

For clarity the chain can be drawn directly starting with
a wall of size $N(z+1)$. Use $N$ horizontal strips of $z$
rows separated by one unused row. Reserve $z$ columns at each
end and use $(N-2)z$ consecutive columns in the middle.
Trim unused excess on the outside. Traverse alternate strips
in reverse, with the rows also reversed. At each turn join
row $i$ of the upper strip, numbered from the top, to row
$z+1-i$ of the lower one using the $(z+1-i)$th reserved
column counted outward. Extend horizontally to that column
at each end, stopping at first contact, then use it vertically.
The turns are nested and disjoint. A route spanning a larger
row interval uses a farther column, beyond both horizontal
segments of every nested route. This works also for the
zigzag columns, whose intersections with each row are disjoint
intervals ordered by column. On each strip take the subwall
between the bounding rows and columns, with the usual trimming
of degree-one ends. The unused row makes the starting row
parities alternate since $z$ is even. Rotation by a half-turn
of an even-height strip with an even number of elementary grid
columns switches the parity of the retained vertical links
(the upper row index of a link goes from $i$ to $z-i$ and
its grid column changes parity). Thus after turning alternate
strips the phases agree. Horizontal continuations between
strips replace the edges between successive column pairs by
disjoint paths. This gives the asserted chain as a subdivided
wall, without requiring the turns to be single columns of
the original wall.

## Disjoint crossings

We use Theorem 5.5 in the following form. We cannot have
$2T$ distinct $L_i$ each with two vertex-disjoint paths crossing
between its two pairs of opposite corners, using only that
rectangle and additional off-wall paths whose ends belong to
that rectangle, the additions disjoint between rectangles.
Indeed take only $W'$ and the additional paths. In this
subgraph each specified core is type 3 with the core side
taken to include the additional paths. There is no incident
bridge from its interior to the chain outside the rectangle.
Apply Theorem 5.5 to this connected subgraph with $W'$ itself
as the reference wall. We need only the existence of the
clique minor.

Here is also a direct check of this implication with the
row overlaps made explicit. Choose $T$ nonconsecutive indices.
Use the top and bottom $t$ rows as $2t$ tracks. In each gap,
including the two end gaps, reserve the columns immediately
next to the selected blocks for extensions. In an intervening
unused basic wall still at least $t$ other consecutive columns
remain. On these columns we have a $2t$ by $t$ grid minor,
using the full vertical paths across the omitted rows and
contracting row-column intersections. The four corners of
each selected core extend **horizontally outward** to the
reserved columns and then up or down to the two innermost
tracks. This executes a swap of those two tracks across the
block, using the crossing, while the other tracks continue
straight across. The extended paths stop at first contact
with a track. Extend their track ends back to the neighboring
gap grids horizontally. Contract the two path portions from
the left grid to the swap into their respective left ends.
The vertical edge between the innermost tracks at that grid
gives adjacency of the two paths entering the swap.

Route $t$ labels. Across the sequence of blocks sort them
from increasing to decreasing order by $T$ adjacent swaps,
so each pair is swapped once. To exchange positions $j,j+1$,
occupy consecutive tracks $t-j+1$ through $2t-j$ before that
block. Between blocks the gap grid shifts the occupied
interval to any required new height, preserving order.
Use one column per label for its vertical motion, moving
the bottommost first when descending and the topmost first
when ascending. Equivalently keep the first and last grid
columns for the interfaces and use $t$ intervening columns,
available by the size of $z$. The ordered routes continue
through all blocks, and the two incoming labels at each
swap are adjacent at the last grid column before it. This
gives $t$ connected disjoint branch sets with all pairwise
adjacencies. All grid contractions are inside the unused
gaps and lift by using their connected branch sets.

A crossing in $B_i$ using additional paths with both ends in
$B_i$ gives one in $L_i$. Use the left and right endpoints
of the top and bottom rows of $B_i$ as its four corner terminals.
Continue these rows outward from those endpoints until first
meeting the left and right extreme columns of $L_i$. Follow
those columns up and down, respectively from the top and bottom
extensions, to the prescribed corners of $L_i$. The extensions
are disjoint and use no further vertex of $B_i$. In particular
we do not follow a zigzag column back across a row overlap of
$B_i$.

## Testing all exits

Call an index bad if there is a path from a vertex
$x\in B_i-\Gamma_i$ to a vertex $y\in W'-B_i$ internally
disjoint from $W'$. A single edge is allowed. Suppose there
are at least $180T$ bad indices. For each choose such a path.
Group the choices by the component of $G-V(W')$ used, or by
the single edge when there is no interior.

We can retain at least $60T$ disjoint paths with different
starting indices, allowing re-pairing. For a component used
once, keep its path. For a component used $d\ge2$ times use
a tree in it with the $d$ edges to the chosen starts added.
The starts are leaves. Pair $2\lfloor d/2\rfloor$ of them
within this tree. To see this, take the edges separating an
odd number of the chosen even set of leaves from the rest.
The only odd-degree vertices are the chosen leaves, and the
degree bound three makes all other positive degrees two.
Thus these edges are disjoint paths pairing the leaves.
Orient each path arbitrarily. Its new end is in a different
rectangle, so still exterior. This gives at least $d/3$ paths.
A single edge chosen twice only needs to be kept once.
Different components or edges cannot share a wall endpoint,
since the wall has minimum degree two and $G$ has maximum
degree three.

Project the wall onto a grid with its actual rows and columns.
Each row-column intersection is a connected path, contracted
to one grid point, and subdivision vertices between consecutive
intersections can be contracted to either endpoint. This gives
disjoint connected grid branch sets covering the wall, with
representative edges between consecutive sets. The grid point
of $x$ is at least $8t+10$ positions from all four sides of
its basic block. The stated margins allow a position of
rounding. Give it a window of columns of radius $2t+2$.
Windows from different starts are disjoint.

## Nearby exits give crossings

First consider a path whose $y$ projects within its own window
and neither into the first nor the last $3t+3$ rows. Both ends
are strictly inside $L_i$. This path produces a crossing there.

Here are details taking account of row-column overlaps. If a
row or column of $L_i$ separates $x,y$ with neither end on
it, use [Theorem 2.9 of Chuzhoy](https://arxiv.org/pdf/1410.0276#page=10)
in $L_i$ with the path in place of the added edge. In particular
this works if $y$ lies strictly beyond any of the four bounding
rows or columns of $B_i$. The only outer points left are
possible unused portions of a row-column overlap at a corner.
Indeed in the usual brick drawing, between the bounding rows
and columns the entire strip of each intermediate row and
column is included. At a corner the bounding lines may share
a segment and both turn away at the same end, omitting the rest
of that overlap.

For instance at the upper left such a $y$ can be reached
from the upper left corner of $L_i$ along the top row and
the extension of the left column of $B_i$, stopping before
the turn. Take the path to $x$, then go to the lower right
corner of $L_i$ avoiding the top and left bounding lines of
$B_i$. This is possible from every strict interior point.
The intermediate rows and columns truncated strictly between
the bounding lines form a connected mesh, including partial
segments up to those lines, and one may exit down a middle
column to the bottom row of $L_i$. For the other path go
from the lower left corner of $L_i$ along its bottom row to
the extended left column of $B_i$, up that column to the
turn, then right along the top row of $B_i$ and up the right
side of $L_i$ to its upper right corner. These paths are
disjoint. The other corners use the reflected construction.
Consequently fewer than $2T$ paths are in this case by the
disjoint crossing bound.

## Pairing distant exits before any contraction

Of the remaining paths each either has $y$ outside its own
window in projection or has $y$ among the first or last
$3t+3$ rows. Keep at least half with $y$ projecting in
the bottom half, interchanging top and bottom if necessary.
A start whose end lies within its own window now has that
end in the bottom $3t+3$ rows.

Make a directed conflict from one path to another if the end
of the former projects into the window of the latter. Exclude
loops. The outdegree is at most one. Every induced subgraph
of the underlying graph has average degree at most two,
so deleting vertices of degree at most two and coloring in
reverse gives three colors. Keep a color class of at least
a third, then exactly $2T$ paths. Each end projects either
outside all retained windows or into the bottom $3t+3$ rows.

Use the following connected set of grid points. Take the
bottom $3t+3$ rows and the bottom half of every column outside
the retained windows. The corresponding branch sets and their
joining edges give a connected subgraph of the **wall**, with
all $2T$ ends $y$ in it. Use a spanning tree with a new leaf
at each such end. The degree is at most three, since the
edge of the discarded portion of the exit path at $y$ leaves
the wall. The parity argument above pairs the leaves by
vertex-disjoint paths. Remove the artificial edges, and extend
along the original exit paths. This gives $T$ disjoint paths
between the $2T$ starts, with interiors off all grid branch
sets outside the designated connected set. This operation
does not require different $y$ to project to distinct points.

Label these pairs bijectively by the unordered pairs from
$\{1,\ldots,t\}$, assigning the two labels to the starts.
In the rest of the grid run $t$ disjoint paths from left to
right on the top $t$ rows except inside the windows. In each
window make the path of the prescribed label go through the
projected start, keeping the paths in their order. Explicitly,
if that point has row $i$ and label $j$, shift the $t$ rows
down to start at $i-j+1$. Use distinct successive columns for
the vertical moves, moving the lowest path first, then the
next lowest and so on. Cross the center column at these new
heights, then undo the moves starting with the highest path.
All moves fit since $i$ is at least $8t+10$ positions from
the top and bottom. No path uses the bottom $3t+3$ rows.

Use the entire grid branch sets on each of these paths to
give $t$ disjoint connected sets in the original graph.
Each assigned start belongs to its intended set. The $T$
connecting paths have disjoint interiors outside the sets
and join all pairs. Contracting gives $K_t$, impossible.
Thus fewer than $180T$ indices are bad.

## The usable regions

For every other index, take $X_i$ consisting of the perimeter
$\Gamma_i$, the components of $G-\Gamma_i$ meeting
$B_i-\Gamma_i$, all edges incident to these components and
all edges of $B_i$. Each such component misses $W'-B_i$.
Otherwise the portion from the last visit to $B_i$ to the
next wall visit outside $B_i$ would witness badness. The
$X_i$ are disjoint by this same fact. They retain every edge
of $G$ incident to any of their vertices off the perimeter.
If at least $2T$ have a crossing between opposite corners,
these give the forbidden disjoint crossings of the $L_i$ by
the extension at the start of the proof. The remaining at
least $l$ choices have exactly the properties required.
