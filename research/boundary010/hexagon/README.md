# Alternating turns in a bipartite hexagon factor

**Theorem.** Let $G$ be a finite, nonempty simple bipartite graph
partitioned into cycles of length six. If
$$
  \sum_{v\in V(G)}\max(0,3-\deg_G(v))\le1,
$$
then $G$ contains a simple cycle of length $2^r$ for some $r\ge2$.

There is no upper degree bound, connectivity assumption or comparison
with smaller graphs. We call the six-cycles **blocks**, their vertices
**corners**, and an edge joining two blocks a **link**. A turn distance
is always the shorter distance on the hexagon, measured in edges.

## Two local observations

Suppose no such dyadic cycle exists. Each block is induced. A chord
in a bipartite graph must join opposite corners and makes a square.
Only one vertex in the graph can have degree less than three. Thus all
corners have an external link, with at most one exception.

First, in *any* simple graph without dyadic cycles, two links from
corners at distance two on one block cannot reach corners at even
distance on another block. For a shared far endpoint the two links
and the two-edge arc give a square. For distinct far endpoints at
distance two, take a two-edge arc on one block and the four-edge
complement on the other. Adding the two links gives a simple
eight-cycle. In particular, three corners of the same parity around
one block cannot all have links to a single other block. The three
far contacts would have to be pairwise at odd distances.

Second, consider entering a block $Z$ from a block $Y$ at a corner
called $0$ of $Z$. Provided $Z$ has links at every corner, we can
exit to a block other than $Y$ at either **prescribed distance**
one or two.

* For distance two use corners $2,4$. The preceding observation
  applied to $0,2,4$ shows that at least one has a link away from
  $Y$, and in fact one of $2,4$ does since $0$ has a link to $Y$.
* For distance one use corners $1,5$. If both linked to $Y$, the
  two far contacts would have even distance along $Y$. Indeed $1,5$
  have the same bipartite color and both contacts have the opposite
  color. This contradicts the first observation.

This reasoning allows multiple links at a corner and multiple links
between the same pair of blocks. In particular, links joining contacts
at distances one and three on their respective blocks can form cycles
of lengths six and ten. We do not exclude them.

## A path and its return

Start at the block containing the possible low-degree vertex or an
arbitrary block if there is none. It has a link. Take a longest path
$v_0,\ldots,v_t$ of distinct blocks with specified links between
successive blocks such that every internal turn at $v_i$ has distance
two for $i$ odd and one for $i$ even. Then $t\ge1$ and every corner of
$v_t$ has a link. By the preceding observations we can make the
prescribed turn at $v_t$ without going to $v_{t-1}$. By maximality
this link must go to $v_s$ for $0\le s\le t-2$.

Consider the resulting cycle of distinct blocks. There are
$k=t-s\ge2$ prescribed turns, with counts $a,b$ at distances one and
two respectively. Thus $a+b=k$, $a,b\ge1$ and $|a-b|\le1$.
The closing turn at $v_s$ has arbitrary distance $d\in\{0,1,2,3\}$.

For two distinct contacts use either arc of the hexagon. For equal
contacts simply join the two links at that corner. Counting vertices
contributed by each block gives the table

| Distance | Weights |
|---:|---|
| 0 | 1 |
| 1 | 2, 6 |
| 2 | 3, 5 |
| 3 | 4 |

Every choice gives a simple cycle of length equal to the sum. Each
internal path is simple, including the single-vertex case. Distinct
blocks have disjoint vertex sets and the specified links connect the
endpoints in cyclic order.

## The length calculation

Let $l,u$ be the least and greatest weights in row $d$. The sums
realize every other integer in
$$
 [L,U]=[2a+3b+l,\ 6a+5b+u].
$$
Indeed a distance-two turn first gives increments $0,2$. The remaining
increments of two or four now extend that progression without gaps.
The actual graph is bipartite, so $L$ and every term are even. In
particular $b+l$ is even.

Since $a\ge b-1$, the width estimate is
$$
 U-2L=2a-b+u-2l\ge b-2+u-2l.
$$
Rows zero, one and two have $u-2l\ge-1$, giving $U\ge2L-2$.
For row three we have $u-2l=-4$ and $b$ is even. The same conclusion
holds for $b\ge4$. When $b=2$ it still holds for $a\ge2$.
The sole remaining case $b=2,a=1,d=3$ has $[L,U]=[12,20]$ and
contains sixteen, witnessed by $2+5+5+4$.

Whenever $U\ge2L-2$, take the least power of two at least $L$.
As $L\ge6$ is even, that power is even, strictly less than $2L$
and hence at most $U$. This proves the contradiction.

This is a written proof. The bipartiteness assumption enters both
the local distance-one exit argument and the parity of the final sum.

## A graph that becomes bipartite after deleting one block

There is a variant requiring no coloring at the starting block $R$.
Let a finite simple graph be partitioned into hexagons, one of them
designated $R$. Assume

* $R$ has at least one link and every corner outside $R$ has a link,
* deleting all vertices of $R$ gives a bipartite graph,
* between two blocks distinct from $R$ there are no two links with
  contact distances one at one end and three at the other.

Then a simple dyadic cycle still exists. For example, the link
condition holds if every vertex outside $R$ has degree at least three
and $R$ has a neighbor outside. A chord of any outside hexagon would
already give a square by bipartiteness there.

Suppose otherwise. Use the same longest path starting at $R$, with
distance two prescribed at the first position. The distance-two
argument above does not need bipartiteness, so $t\ge2$.
The predecessor of the terminal block is therefore outside $R$.
Now *neither* of the two prescribed exit corners can have a link back
to that predecessor. For distance two this follows by bipartiteness
outside $R$ and the first local observation. For distance one the
contacts on the predecessor would be at odd distance, with distance
one giving a square and distance three excluded by hypothesis.

Take one link at each exit corner. By maximality both lead to earlier
blocks. Any return outside $R$ yields an entirely bipartite cycle of
blocks, contradicting the length calculation. Thus both lead to $R$.
Each gives a cycle of blocks with odd minimum lift length, since even
minimum length alone suffices in the length calculation. The prescribed
turns have identical weights in both minimum lifts, so the two closing
turns at $R$ have minimum weights of the same parity. The minimum is
$1+d$ in every row. Thus the two return contacts are at distances of
the same parity from the starting contact and hence at even distance
from each other on $R$. The two exit corners have distance two from
each other, whether the prescribed turn is one or two. The first
local observation again gives a contradiction.
