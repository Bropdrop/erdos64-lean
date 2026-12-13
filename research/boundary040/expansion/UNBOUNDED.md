# No expanding region with a small exterior in the selected graph

Assume Erdős 64 fails. Take the single graph $K$ chosen by
[the minimum in packet 039](../../boundary039/pairs/REDUCTION.md).
It is dyadic-free, is 3-connected before one edge is deleted,
and has the private-contact property used in
[the cut-vertex argument](PENDANT.md).

**Theorem.** For every induced subgraph $G$ of $K$ of sufficiently
large order $n$, put $D=\exp(10^{-6}\sqrt{\log n})$. Then
$$
   |N_K(V(G))|\le n/D^{50}\quad\Longrightarrow\quad
                 \xi(G)<1/D.                                   \tag{1}
$$
Here the first neighborhood is external to $G$ and expansion
is measured **inside** $G$. In particular this holds for
$G=K$. There is no maximum degree hypothesis. The minimum
in the choice of $K$ matters for the proof.

Suppose to the contrary $\xi(G)\ge1/D$. We will produce
all the units required by [the periodic placement theorem](PERIOD.md),
**in $G$ itself**. Write $t=\lceil n^{1/10}\rceil$,
$W=\lceil D^{30}\rceil$. For each odd prime at most $W$ and
also for four, construct $\lfloor n^{1/20}\rfloor$ disjoint
units with their respective increases nonzero modulo that
number. We build all the families one unit at a time.
Let $g$ denote the current modulus.

## Retaining access despite large degrees

There are $O(n)$ edges of $G$. In fact every vertex-proper
subgraph of $K$ is 2-degenerate, since a nonempty subgraph
of minimum degree three there would give a dyadic cycle by
the one-deficit minimum $B$ and $|K|\le|B|$. For $G=K$ one
can first remove an end of the deleted edge, of degree two.

For the current construction forbid the following vertices
of $G$.

* Both ends of the deleted edge if present, and enough
  additional vertices to forbid at least four.
* All vertices of degree greater than $n^{7/10}$ in $G$.
* Every earlier unit, **including both its trees**.

The total is $O(n^{3/10}+W n^{1/20}(2t+D^{30}))$ by the
edge count and the inductive bound on unit sizes. Apply
[the tree construction and accessibility argument](PRODUCTION.md#keeping-large-trees-available)
with these forbidden vertices as $Z_0$. It uses only expansion
and the deletion sizes up to the end of the accessibility
inequality. We obtain $b=\lceil D^4\rceil$ disjoint candidate
trees of order $t$ and diameter at most $D^5$, and an induced
graph $F$ disjoint from them of expansion at least
$\beta=1/(64D)$. Pruning twice omits from $F$ at most
$O(D^2(|Z_0|+bt))\le n^{2/5}$ vertices of $G$. After any
two vertex deletions in $F$, even ignoring any two candidate
trees, some remaining tree touches the large component.

Let $X$ be all omitted vertices of $G$ together with all
outside neighbors of $G$ in $K$. This covers the entire
outside neighborhood of $F$ and has order at most $2n/D^{50}$.
The number of vertices of $F$ seeing any candidate tree is
at most $bt n^{7/10}=n^{4/5+o(1)}$, since these trees were
built after the high-degree vertices were forbidden.
Declare exceptional in $F$ all such vertices, all cut vertices
of $F$, and the set meeting the two kinds of losses given
by [the boundary bounds](PENDANT.md). There are at most
$$
  n^{4/5+o(1)}+O((1+1/\beta)|X|\log n)\le n/D^{35}
$$
exceptions. In particular a single outside vertex may have
many neighbors in $F$ without all of them being exceptional.

## Reaching the cycle from three directions

Use the [torso construction](TORSO.md) on $F$ with those
exceptions. Write $J$ for this torso and $Y$ for its short
induced cycle of length at most $D^{10}$. Here $J$ is a
local graph, unrelated to the name for the completion of $K$.
Let $U$ consist of $Y$ and all the interiors of $H_{uv}$
for $uv\in E(Y)$. Thus $|U|\le D^{10}(1+2/\beta)\le D^{13}$.
No vertex of $U$ is exceptional. More generally no omitted
component of the torso incident to $Y$ contains any exception.

Join one vertex per candidate tree to its neighbors in $F$.
There are three vertex-disjoint paths from positions of $Y$
to distinct tree vertices. Indeed after any two deletions
at least one position of $Y$ survives, all survivors belong
to the large component in $F$ by the torso property, and
that component still touches a surviving tree. The
[short augmentation argument](PRODUCTION.md#three-short-disjoint-connections)
therefore gives three disjoint paths of total order $O(D^{11})$.
Trim at their last visits to $Y$ and use actual tree edges
at their other ends, yielding three arms.

Each arm reaches a vertex of $J-V(Y)$ before reaching its
tree. It cannot go directly to a tree, nor can it reach a
tree through just one omitted component incident to $Y$,
by the flags. It cannot pass through another vertex of $Y$.
Thus after its start each arm stays clear of $U$, since
the only exits of an interior in $U$ are back to $Y$.
The vertices of $J-V(Y)$ belong to a common component of
$F-U$, by expanding the edges of the connected graph
$J-V(Y)$. Every position of $Y$ has a neighbor in this
component of $F-U$, by taking the first step along the
expansion of an edge leaving $Y$ in $J$.

As in [the arm coloring argument](PRODUCTION.md#choosing-the-two-arcs),
keep the three starts in their own distinct colors and grow
a breadth-first forest in this component from the three arms
there, using a different color per arm. Give each remaining
position a color via one neighbor in the component. A position
can follow that edge, its forest path and the corresponding
arm suffix to its tree. Routes of different colors are
disjoint, and their interiors avoid $U$. Each has length
at most $D^{20}$ by [the diameter estimate](README.md#deletion-and-regrowth)
in $F-U$ and the arm bound.

## A change of length for every required modulus

For every two positions of different colors we can take either
arc of $Y$, independently expanding each edge $uv$ on the arc
by **any** simple $u$–$v$ path in $H_{uv}$. These are simple
paths in $U$ by the torso construction. Attach the two fixed
routes of their end colors, using the routes of these specific
positions. The result in each case is a simple path between
the same two tree landings.

Suppose for every differently colored pair all its resulting
lengths agree modulo $g$. Fix one such pair. Every edge lies on
one of its arcs, so by changing that edge alone we see that
all pole-to-pole paths in each $H_{uv}$ agree modulo $g$.
Unless the edge is already a single path, apply
[the marked path theorem](../minimum/MARKED.md). Indeed the
completion is 2-connected, 4- and 8-cycles are excluded in
$K$, and all degree-two interior vertices are loss vertices
in $F$. Two cannot have a common neighbor in $H_{uv}$ since
the whole graph $H_{uv}$ avoids the exceptional set, including
the two poles. Hence **each edge represents just a path**
of at most three edges. For an edge already represented by
a path the same length bound follows from the absence of
three consecutive degree-two interior vertices.

Orient the expanded cycle and call its length $L$. For any
positions of different colors the clockwise distance $a$
satisfies $2a\equiv L\pmod g$ by comparing the two arcs.
Take positions of three different colors in cyclic order.
Adding the three congruences gives $2L\equiv3L\pmod g$,
so $L\equiv0\pmod g$. Hence differently colored positions
have the same coordinate modulo $g/\gcd(2,g)>1$ around
this cycle. The same is true for positions of one color
by comparison with a position of another color.
Consequently every edge of $Y$ represents a path of length
at least two. At each position the first interior vertices
on its two incident paths are distinct loss vertices with
a common neighbor, all three outside the exceptional set.
This contradicts the choice of that set.

Some pair therefore admits two paths with increase $w$
nonzero modulo $g$. The union outside the two landing
vertices is connected since the same two nonempty arms
lead to the same two positions. Its order and $w$ are at
most $|U|+2D^{20}\le D^{30}$. Keep just these paths and their
two trees. This proves the induction for every unit in
every family. [Periodic placement](PERIOD.md) now gives a
dyadic simple cycle in $G$, proving (1) by contradiction.

This conclusion limits where the graph selected by the
minimum could occur. No argument here forces its order to be
large, nor is expansion preserved by passing to an arbitrary
subgraph of the original hypothetical counterexample.
