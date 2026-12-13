# Sufficiently large vertex-transitive graphs

**Theorem.** There is an absolute integer $N$ such that
every finite connected vertex-transitive simple graph of
order at least $N$ and degree at least three contains a
simple cycle of length $2^j$ for some $j\ge2$.

In particular this applies to **all sufficiently large
finite Cayley graphs** defined by symmetric generating
sets of size at least three excluding the identity.
Left translation acts transitively. There is no restriction
on the group, on the parity of its order or on the number
of generators. For a disconnected graph the size condition
would have to be applied to a component.

This is an asymptotic written proof, with no practical cutoff.
It does not settle every finite transitive graph. In particular
it leaves a finite range without specifying the checks that
would be required to finish that range. For comparison,
Michael C. Burkhart, [*Odd-ordered Cayley graphs satisfy
Erdős–Gyárfás*](https://arxiv.org/abs/2611.05060), proves
the conclusion for odd-order Cayley graphs and Cayley graphs
of finite nilpotent groups without a size cutoff. We use
neither of those results as an input. No historical priority
claim is made.

## Compactness and small external boundaries

Assume instead there is a sequence of such connected graphs
of orders tending to infinity without dyadic cycles. A
dyadic cycle always means a simple one of length at least
four. By [Liu and Montgomery, Corollary 1.3](https://arxiv.org/abs/2010.15802v2),
the average degrees are bounded by an absolute constant,
as explained in [the even-cycle argument](../recursive/UNIVERSAL.md#relation-to-earlier-results).
Vertex transitivity makes the graphs regular. Pass to a
subsequence of one degree $d\ge3$.

Root each graph at any vertex. For each fixed radius there
are only finitely many rooted ball types, using all edges
induced by the ball. Pass to a diagonal subsequence on
which each radius stabilizes. The nested balls give an
infinite connected locally finite graph $G$. Indeed one
can identify each smaller ball with the central ball in
the next, and the finite graphs have unbounded diameter
by their degree bound. No dyadic cycle occurs in $G$,
since any such cycle lies in a finite ball. Every vertex
has degree $d$.

The limit is vertex-transitive. For any two vertices and
any radius, a larger ball containing both neighborhoods
in full realizes them in a finite graph of the sequence.
The two rooted neighborhoods are therefore isomorphic.
By local finiteness one may choose isomorphisms at growing
radii and pass to a diagonal subsequence stabilizing on
each smaller ball. Their union is an automorphism.

Each finite graph is 2-connected. A leaf of a spanning
tree is not a cut vertex and all vertices are equivalent.
Use [the uniform splitting theorem](../recursive/README.md)
at degree ceiling $d$. For arbitrarily small fixed $\epsilon>0$
we can delete at most $\epsilon n$ vertices and leave
components of size bounded by a number $s(\epsilon,d)$
independent of the order $n$. The sum of the external
boundary sizes of the components is at most $d\epsilon n$.
Some nonempty component $A$ therefore satisfies
$$
                |\partial A|/|A|\le d\epsilon/(1-\epsilon).
$$
It and its entire external neighborhood fit in a ball of
radius $s+1$ around any of its vertices. By transitivity
this pattern occurs at the chosen root and hence also
in $G$. The boundary count is exact since the extra layer
includes all neighbors. This proves vertex amenability of
$G$.

## Excluding the ends obstruction

By [the elementary end and boundary lemmas](ENDS.md), $G$
has at most two ends and no finite nonempty set with at
most two external neighbors. If at most two deletions
disconnect it, all remaining components are infinite,
so there are precisely two and the deletions separate
the ends. But the [two-ended argument](TWO.md) then gives
a square. Hence $G$ stays connected after any two deletions.

## Uniform detours and the finite cycle

Fix one vertex $u$. For each $v$ at distance one, two or
three from $u$, use the following finite construction.

Choose a simple path. For each internal vertex of it choose
a path avoiding that vertex. For each internal vertex of
the new path choose another path avoiding both indicated
vertices. All these paths exist by connectivity after
deletions. One member of the finite family survives any
two deletions keeping the ends, as in the
[three-rail construction](../corridor/TUBE.md).
Finitely many choices of $v$ suffice. Let $L\ge3$ be a
common bound on their lengths. By transitivity it works
for **every** pair at distance at most three.

Take a geodesic of length $n_L$ in $G$, possible by
infinitude and local finiteness. Here $n_L$ is the
threshold in [the local connectivity theorem](../corridor/README.md).
That theorem applies inside a finite ball. In detail put
$R=3L+5$ and retain the ball of radius $n_L+10R+L+3$
about the start. The geodesic is still shortest, and any
pair within distance $10R$ of it in this ball at mutual
distance at most three also satisfies those bounds in
$G$. Every required path of length at most $L$ in $G$
lies inside the ball. Thus the local theorem gives a finite
dyadic cycle in $G$, a contradiction.

See [the extension to few local types](QUASI.md) for a
version with no exact symmetry of the finite input.
The arguments concern finite graphs through their bounded
neighborhoods. No claim is made that every infinite graph
of minimum degree three contains a cycle.
