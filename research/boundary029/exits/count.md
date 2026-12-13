# An isolated double edge without a multiplicity cap

**Theorem.** Suppose a nonempty finite simple cubic graph of girth
ten has no simple dyadic cycle. Count all ten-cycles as faces.
Assume that they cover every edge and that each vertex has a
missing turn. In **each component** there is an edge in precisely
two faces such that all four other edges incident to its ends
are private. No upper bound on multiplicities is imposed.

Use the [center decomposition](higher.md). A contact is one of
its trees. A face through a vertex of the tree contains its center.
Thus two faces using a contact cannot meet again at a different
one, as their intersection is connected and an edge joining
different trees is private. On a face each contact appears only
once. Indeed every vertex in a contact forces the face to
follow the unique tree path to its center.

## The four faces cannot leave by another wide run

A group of four uses a common path of length three. At each
end, two edges lead to two terminals there. Label the terminals
$a_0,a_1$ on one side and $b_0,b_1$ on the other. The rest of the
four faces consists of paths $P_{ij}$ of length five from $a_i$
to $b_j$, with disjoint interiors off the tree. This follows
from the exact intersections, since each pair shares the center.
Opposite members meet in three edges, and members with a common
terminal meet in four.

Suppose $P_{00}$ carries a three-edge run. Since the edges next
to $a_0,b_0$ are private, the run is exactly the middle three
edges, with ends $x,y$ in that order. By the decomposition this
run has a second face $M$ using it and meeting the original face
only there. In particular $M$ misses the original contact tree,
since meeting it would force the center.

The face on $P_{00}$ makes a 12-cycle with the one on $P_{01}$
by deleting their four common edges. Replacing the three-edge
run on this 12-cycle by the other seven edges of $M$ would give
a simple 16-cycle unless the new path also meets the interior of
$P_{01}$. The same holds for $P_{10}$. Each of these meetings
contains an edge by cubicity. Their two sets of vertices are
disjoint.

Follow the seven-edge path from $x$ until it first meets any of
the three other paths $P_{ij}$. Its first meeting vertex can
also be reached from $x$ by going to $a_0$, taking at most two
edges in the tree to $a_i$, then at most four along $P_{ij}$.
This route has length at most seven and is internally disjoint
from the first segment by its definition. The first edges are
distinct because $M$ does not return to $a_0$. Girth forces at
least three steps before the meeting. The same argument at $y$
gives at least three steps after the last meeting. That leaves
at most one edge between the first and last meetings, too little
for four distinct vertices. Thus **every member of a group of
four has two further one-edge runs**. In the three-edge
intersection graph these four faces form two isolated pairs.

## Counting

Work componentwise. Count the centers by their two group sizes.

| Group sizes | 1,1 | 1,2 | 2,2 | 1,4 | 2,4 | 4,4 |
|---|---:|---:|---:|---:|---:|---:|
| Count | $a$ | $b$ | $t$ | $u$ | $v$ | $w$ |

Let $X_i$ count faces outside groups of four with $i$ runs in
groups of two. The number of other faces is $4(u+v+2w)$, each
counted once since a five-edge run uses six units including the
next private edge. Counting memberships in groups of one and
groups of two respectively gives
$$
\begin{aligned}
2a+b+u &= 5X_0+3X_1+X_2+8(u+v+2w),\\
2b+4t+2v &= X_1+2X_2 .
\end{aligned}
$$
Twice the first equality minus the second gives the identity
$$
            4(a-t)=10X_0+5X_1+14u+18v+32w .
$$
If any of $t,u,v,w$ is positive, then $a\ge1$. Otherwise all
multiplicities are at most three and the
[bounded case](../README.md#ten-isolated-double-edges) gives
$a\ge10$. This use of the bounded case is one-way. Its proof
does not assume the present theorem. The centers counted by $a$
are exactly the required edges.

In particular, in the absence of even one isolated double edge,
the counting argument itself reduces the problem to the contact
pattern with all centers of type $1,2$ and all faces of type
$X_2$. The balanced-circuit proof rules out this last possibility.
