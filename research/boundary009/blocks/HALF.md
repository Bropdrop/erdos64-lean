# At least half the distant vertices admit a long power path

In the cubic minimum C, fix any root $r$. Among vertices at distance
at least three, at least half have a simple path from $r$ of dyadic
length **strictly greater** than the girth. This strengthens the
[sparse exceptional set argument](README.md). Retain its notation
$V_*,A,L,g,q$. It remains to treat $g=q+1$, since otherwise $A$
is independent. If $q<8$, the exceptional distance bound and the
requirement of distance at least three imply $A$ is empty.

Set $d=q/2\ge4$. The ball out to distance $d$ has a unique shortest
path to each of its vertices since $g=2d+1$. These paths give the
full rooted cubic tree to depth $d$, with possible additional edges
only on its last level. There are $N=3\cdot 2^{d-1}$ vertices on
that level. Call the three classes by first step branches and divide
each in two by the second step. Put

* $a$ equal to the number of edges within $A$ at distance $d$,
* $b$ equal to the number of members of $L$ at that distance,
* $c$ equal to the number of all vertices farther than $d$,
* $i$ equal to the number of members of $A$ closer than $d$.

All vertices counted by $c$ belong to $L$. The earlier argument shows
that each edge counted by $a$ joins different branches and that a
vertex has at most one such neighbor in any other branch. Each
last-level vertex has one predecessor and two remaining incidences,
so counting the incidences leaving the last-level members of $A$,
apart from those to predecessors, gives
$$
 2(N-b)-2a\le 2b+3c.                                      \tag{1}
$$

Call a branch mixed if these $A$-edges go from it to both other
branches. In a mixed branch all their ends must belong to one half.
Indeed take edges $xy,uv$ with $x,u$ in different halves of that
branch and $y,v$ in the two other branches. The tree path from $x$
to $u$ has length $2d-2$, stays in the first branch and avoids the
root. The tree path from $y$ to $v$ has length $2d$ and is disjoint
from it. The two edges close a simple cycle of length $4d$, a
forbidden power of two. Thus ends going to different branches lie
in the same half, which proves the claim by comparison with one
edge of each kind.

If no branch is mixed then at most one pair of branches is joined
and $a\le N/3$. If just one is mixed, every edge touches the active
half of that branch, so $a\le 2(N/6)=N/3$. Two mixed branches force
all three to be mixed. Then the active halves together have $N/2$
vertices of degree at most two within $A$, giving $a\le N/2$.

For $d\ge8$, (1) now gives $4b+3c\ge N$. The only possible distances
of closer members of $A$ are powers between $4$ and $d/2$, so even
counting every vertex on levels $4$ through $d/2$ gives
$i\le3(2^{d/2}-8)$. The levels $3$ through $d-1$ together contain
$N-12$ vertices. Hence
$$
 |L|-|A|=2b+c-12-2i\ge N/3-12-2i\ge0,
$$
using $2^{d-1}\ge 6\cdot 2^{d/2}$ for $d\ge8$.

Finally let $d=4$, so $N=24$ and $i=0$. If all three branches are
mixed, any pair has at most two of these edges. Three would have
distinct endpoints in the active half on each side. On one side
two of those endpoints must have a common parent, since that half
has only two parents at depth three. Their tree distance is two,
and their mates have tree distance at most four in the other half.
These disjoint tree paths and the two edges give a cycle of length
at most eight, contrary to girth nine. Thus in this case $a\le6$,
and in all cases $a\le8$. Equation (1) gives $4b+3c\ge32$, whence
$2b+c\ge11$. The order $46+c$ is even by cubicity, so $2b+c\ge12$.
This proves the same half bound at girth nine.

This is a written consequence for C. The argument uses the full cubic
tree count and does not apply that count to the irregular case R.
