# Two separate obstructions to weakening the detour tests

In the notation of [the geodesic theorem](README.md), test 1
asks for a bypass from $x_{i-1}$ to $x_{i+1}$ after deleting
$x_i$ and optionally one more vertex other than those two
ends. Test 2 asks for a bypass from $x_{i-1}$ to $x_{i+2}$
after deleting $x_i,x_{i+1}$. The following finite simple
graphs show that neither test 2 nor the extra deletion
in test 1 can simply be dropped, even with **uniform bounds**
on all retained costs.

Take $n\ge4$ arbitrary. In both constructions $X=x_0\ldots x_n$
is a unit-edge path. It stays geodesic since its vertices can
be given heights $0,\ldots,n$, extended to all other vertices
with every edge changing height by at most one.

## Keeping test 1 alone

For each $1\le i<n$, add two paths of length 12 between
$x_{i-1}$ and $x_{i+1}$. All their internal vertices are new
and distinct, of degree two. For height, put all internal
vertices on these two paths at level $i$. Every vertex of $X$
has degree at least three. Any one extra deletion keeping
the ends misses at least one of the two paths, so test 1
has cost at most 12 throughout. But deleting $x_i,x_{i+1}$
separates $x_{i-1}$ from $x_{i+2}$, since no added path
spans three positions of $X$.

Any simple cycle using one edge of an added path uses it
in full. If it uses both paths with the same ends it is
their union and has length 24. Otherwise we can describe
the cycle by a simple cycle on indices, with consecutive
indices joined at cost one and indices two apart joined at
cost 12. There are no other edges. This description records
the actual lengths before suppression.

Let $s,t$ be the least and greatest indices used. Then
$t-s\ge2$. At $s$ the cycle must use both edges to $s+1$
and $s+2$, and at $t$ both edges to $t-1$ and $t-2$.
For every $s<i<i+1<t$ both arcs of the cycle between $s$
and $t$ must hit $\{i,i+1\}$, since deleting that pair
separates the extremes. The arcs have disjoint interiors,
so each uses exactly one of the pair and the cycle cannot
use the edge between them. Thus every index from $s$ through
$t$ occurs, and the only unit edges are the two at the
extremes. This includes $t-s=2$ directly. The cycle has
$t-s+1$ edges in the index description and hence length
$$
                        2+12(t-s-1)
$$
in the original graph. This is two modulo four. Neither
these lengths nor 24 are powers of two.

## Keeping test 2 and just the single deletion in test 1

Add a second row of vertices $y_0,\ldots,y_n$. Join $x_i$
to $y_i$ by a single edge for each $i$. Join $y_i$ to
$y_{i+1}$ by a path of length three, using new degree-two
internal vertices for each path. Assign $y_i$ height $i$
and the two internal vertices following it heights $i,i+1$.
Using the second row bypasses $x_i$ alone at cost eight,
and bypasses $x_i,x_{i+1}$ at cost eleven. The extra
deletion of $y_i$ together with $x_i$ separates the two sides.

Every simple cycle is a rectangle. Indeed, record each
length-three path as a single edge of weight three since
any use of it is complete. Between the least and greatest
columns visited, the cut after any intervening column has
exactly two available edges. A cycle visiting both sides
must cross an even positive number of times and so uses
both edges. This forces all row edges across the interval,
leaving room only for the two end rungs. Thus the original
length is $4t+2$, where $t\ge1$ is the difference of the
two extreme column indices. Again no dyadic cycle occurs.

The examples concern the hypotheses of the detour theorem.
Their degree-two vertices keep them outside the minimum-degree
hypothesis of Erdős 64.
