# Two ends and a separator of order at most two

**Theorem.** Let $G$ be an infinite connected locally finite
vertex-transitive simple graph of minimum degree at least three
with exactly two ends. If a set of at most two vertices separates
the ends, then $G$ has a simple cycle of length four.

Two rays belong to the same end when, after any finite vertex
deletion, their tails lie in a common component. A set separating
the two ends leaves their tails in different components. A double
ray is a simple path indexed by the integers. We call it a rail
when its two tails represent the two different ends.

## Disjoint rails

Let $S$ be a smallest set separating the ends, and $k=|S|$.
Connectedness and the hypothesis give $1\le k\le2$. We first
construct $k$ disjoint rails using finite vertex Menger and
local finiteness.

Take increasing finite balls exhausting $G$, all containing $S$.
Outside each ball there are two infinite components $A,B$,
labelled consistently by the two ends. Indeed each infinite
connected locally finite graph contains a ray, obtained by choosing
successive initial segments admitting arbitrarily long simple
extensions. Different infinite components outside the ball give
different ends, and $S$ separates the two. There are only finitely
many components outside the ball since each meets its finite
external neighborhood. Thus the complement of $A\cup B$ is finite.

Keep this complement and the vertices of $A,B$ adjacent to it.
These latter two finite sets serve as the left and right terminals.
After fewer than $k$ deletions even allowing terminal deletions,
some path in $G$ still joins tails of the two ends. Take the
subpath between its last visit to $A$ before its first visit to
$B$ and that first visit to $B$, orienting the path from $A$ to
$B$. This subpath survives in the retained finite graph. Menger
therefore gives $k$ vertex-disjoint paths from the left terminals
to the right terminals. Each meets $S$, so each uses exactly one
vertex of $S$. Index the paths by those vertices.

As the balls grow, both terminal sets escape every fixed finite
set. The path on each side of its indexed vertex consequently has
length tending to infinity. By local finiteness pass to a diagonal
subsequence stabilizing arbitrarily long initial segments on both
sides of each of the $k$ indexed vertices. Simplicity and pairwise
disjointness persist since any violation would occur in finite
segments. Before the indexed vertex the paths lie entirely in
the component of $G-S$ of the left end, and after it in that of
the right end. The limits are thus $k$ disjoint rails.

## Every such family spans

Every vertex belongs to some automorphic image of $S$ by
transitivity. Each such image still separates the two ends,
since an automorphism permutes them. Any family of $k$ disjoint
rails has to meet each image in $k$ distinct vertices. Thus
**every** such family covers every vertex of $G$.

Fix one family. A chord of a rail would allow us to bypass at
least one vertex while retaining $k$ disjoint rails, impossible.
For $k=1$ the graph would now have degree two. Hence $k=2$.
Orient both rails from left to right and write them as
$(X_i)_{i\in\mathbb Z}$ and $(Y_j)_{j\in\mathbb Z}$.
Every vertex has a neighbor on the other rail by the degree
hypothesis. Call these edges rungs.

## Two rungs forming a square

Suppose there are rungs $X_iY_b$ and $X_jY_a$ with $i<j$ and
$a<b$. Follow the left tail of $X$ through $X_i$, cross to
$Y_b$ and follow the right tail of $Y$. Use the left tail of
$Y$ through $Y_a$, the other rung and the right tail of $X$
from $X_j$ for the second rail. These are disjoint rails. Since
they span, no vertex was skipped on either rail. Hence
$j=i+1$ and $b=a+1$, giving a square with the two rungs.

Otherwise the rungs are ordered. Every neighbor on $Y$ of
$X_i$ comes at or before every neighbor on $Y$ of $X_j$ for
$i<j$. Choose any $X_i$ and let $Y_b$ be its last neighbor
on $Y$, which exists by local finiteness. Let $X_l$ be the
first neighbor of $Y_{b+1}$ on $X$. Ordering gives $l>i$.
Then $X_{l-1}$ has a rung to $Y_b$. This holds by choice if
$l-1=i$. Otherwise its rung indices are between $b$ and
$b+1$ by ordering, and $b+1$ is excluded by the choice of $l$.
The four distinct vertices $X_{l-1},X_l,Y_{b+1},Y_b$ give
the required square.

The conclusion uses no exclusion of length eight and no
assumption about cuts separating a finite side.
