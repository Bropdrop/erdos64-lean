# A linear improvement for the pentagon boundary

Use the [pentagons, forest and selection theorem](README.md) in
a graph of minimum order with total deficit at most one and no
simple dyadic cycle. Write $p\ge1$ for the number of pentagon
blocks, $c$ for the number of their tree components, $R$ for the
remaining vertices of $Q$ and $r=|R|$. For $v\in R$ let $d_v$
count its neighbors among the blocks. Let $r_i$ count the vertices
with $d_v=i$, and set $E=\sum_{v\in R}(d_v-3)_+$.

**Theorem.** The following two inequalities hold simultaneously.
$$
   r+E\ \ge\ (11p+2c)/9 -1 +r_0+r_2/3,
   \qquad r\ge (p+2c-1)/2 .
$$
In particular when no outside vertex touches more than three
blocks, at least $11p/9-1$ original vertices are outside the
$15p$ vertices of the blocks. This includes the subcubic case.
The positive linear gain over $p$ uses order minimality.

## A single choice of links on a subset of the trees

Keep each **whole tree component** independently with probability
$q=3/4$. For any outcome keep its direct forest edges. At every
$v\in R$ with at least two surviving incident blocks, select any
one pair of them and draw an edge between them. This is one
simultaneous choice. It is a subgraph of the graph from the
selection theorem with no reserved vertices. In particular it
is simple and 2-degenerate. If $s$ blocks survive there are at
most $2s$ edges, also when $s=0$.

The expected number of direct edges is $q(p-c)$, since both
ends of each are in one tree. In contrast, every $v$ touches
**different trees** at its $d_v$ incidences, by the one-vertex
ring exclusion. Thus $v$ adds an edge with probability $q^2$ for
$d_v=2$, and at least $3q^2-2q^3$ for $d_v\ge3$ by considering
just three of its neighbors. No independence between different
$v$ is required. Take expectations, divide by $q$, and put
$h=\sum_{i\ge3}r_i$. This yields
$$
                  (3/4)r_2+(9/8)h\le p+c.
$$
The factor $9/8$ is the maximum of $3q-2q^2$ on the unit interval.
From the direct forest count we also have
$$
      3p+2c-1\le\sum_v d_v = r+E-r_0+r_2+2h .
$$
Eliminating $h$ gives the first claim. Equivalently, violation
would guarantee some actual selection with too many edges, and
hence a subgraph of minimum degree three. The argument imposes
no randomness assumption on the graph.

## Keeping every outside incidence

Use the bipartite incidence graph between blocks and $R$, with
no direct forest edges. Any square is forbidden by the two-vertex
ring exclusion. A dyadic cycle of length $P=2m\ge8$ in this graph
would visit $m$ distinct blocks and $m$ distinct other vertices.
Their total outside cost $b$ lies in $[m,2m]$, taking two vertices
at a triangle. The block sums cover $[6m,12m]$ and include
$8m-b$. The resulting cycle is simple and has length $4P$.
Hence the incidence graph is dyadic-free. It has smaller order
than the original graph, so again it is 2-degenerate. Counting
its edges gives $3p+2c-1\le2(p+r)$, as claimed.

The first inequality charges excess outside degree. The second
does not. Neither bound forces pentagon blocks to occur.
