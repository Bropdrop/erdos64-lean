# Projecting pairs in the opposite direction

Use the [pentagon blocks](README.md) $X$ and outside vertices
$R$ in a minimum of total deficit at most one. There are $p\ge1$
blocks. Each is a pentagon of contracted triangle positions, so
a block has at most five incidences to $R$. Ignore the direct
forest edges in this argument. The incidence graph is simple,
since a repeated edge is a ring with one outside vertex. No two
outside vertices have two common blocks, by the analogous ring
exclusion with two outside vertices.

## Using a pentagon twice

At each block mark **any even subset** of the incidences to $R$,
so zero, two or four. At a block with two marks, join the two
outside ends by an edge. For four marks, the remaining pentagon
position has no mark. Pair its two neighbors around the pentagon
and pair the remaining two marked positions with one another.
Add both edges on their outside ends. The resulting projection
on $R$ is simple by the incidence observations above.

**Theorem.** For every simultaneous marking, every nonempty
subgraph of the projection has deficit at least two.

Suppose otherwise. Order minimality forces a simple cycle of length
$P=2^k\ge4$ in the smaller graph. Each edge goes through a block.
Write $s$ for the number of blocks used once and $t$ for the number
used twice. Thus $s+2t=P$ and $s$ is even.

* A block used once has the full turn menu
  $[4,6]\cup[10,15]$ or $[6,12]$ from the [pentagon proof](README.md).
  This applies even if a second edge through the block was marked
  but unused.
* At a block used twice, take the arc through the unmarked position
  for the first pair, and the direct edge for the other. The two
  arcs visit disjoint sets of three and two triangle positions.
  They contribute $[6,9]$ and $[4,6]$, hence every integer from
  10 to 15 together.

For $s=0$ the block totals therefore include $[6P,7P]$. For
$s\ge4$ the single visits give $[6s,12s]$, so adding the double
visits again covers $[6P,7P]$. If $s=2$, then $t\ge1$. The two
single visits give 12 and $[14,24]$. Adding $[10t,15t]$ covers
the whole interval $[12+10t,24+15t]$, including $[6P,7P]$.

The $P$ distinct outside vertices cost $b\in[P,2P]$, using
two vertices at each outside triangle. Choose block contributions
summing to $8P-b$. The resulting cycle in the original graph
is simple. Each projected edge uses its two marked incidences,
the two routes at a repeated block are vertex-disjoint, and
the outside vertices are all distinct. At every used triangle
the incoming and outgoing edges use different corners and both
internal lengths are available. This gives the contradiction
of a simple cycle of length $8P$.

## A parity restriction on all neighborhoods

Write $d_v$ for the number of incident blocks at $v\in R$.
At each $v$ choose a binary code on its $d_v$ incidences with
minimum distance at least three. A singleton code is allowed.
Map a tuple of codewords to its $p$ parities at the blocks.

**Distinct tuples must differ at two or more output positions.**
Otherwise mark the incidences where the tuples differ. Every
active outside vertex has at least three marks. If one block
has odd parity, discard one of its marks. Every block now has
even parity and all active outside vertices survive, with total
deficit at most one. Their marked degrees are exactly their
degrees after the simultaneous pairing. This contradicts the
theorem on the nonempty subgraph they induce.

In particular any choices of three incident blocks at each
$v$ with $d_v\ge3$ have linearly independent indicator vectors
over $\mathbb F_2$, even after deleting any one block coordinate.
Use the two words zero and the triple indicator at each of those
vertices and the singleton zero elsewhere.

More generally the product of the code sizes is at most $2^{p-1}$,
since deleting one output coordinate preserves injectivity.
With $a_v=\lceil\log_2(d_v+1)\rceil$, assign distinct nonzero
binary labels of length $a_v$ to the incidences at $v$.
The kernel of the matrix of these labels as columns has dimension
at least $d_v-a_v$ and no word of weight one or two. Therefore
$$
     \sum_{v\in R}\big(d_v-\lceil\log_2(d_v+1)\rceil\big)\le p-1.
$$
This coding argument uses only the parity and distance conditions
above, with no bound on the outside degrees.
