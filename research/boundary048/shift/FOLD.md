# Bounded shift for an arbitrary region

Use the [global minimum](README.md). Write $N=|H|$. The following
does not require a sparse pattern of terminals, an open packing,
a cubic hypothesis, or any cut connectivity. It applies in
particular to a proper region of the minimum. More generally the
only global input used here is that every nonempty simple graph
of order less than $N$ and deficit at most two has a dyadic cycle.

**Theorem.** Take any finite simple graph $U$ of order $n<N$ and
deficit $b=\sum_v(3-d_U(v))_+\ge3$. If
$$
                              n>4b-9,                        \tag{1}
$$
then $U$ has a simple cycle of length
$$
                 P+2r,\qquad 0\le r\le2(b-2),                \tag{2}
$$
where $P\ge4$ is a power of two. For a dyadic-free region the
shift is positive. If at every stage with no square one can avoid
folding a degree-two vertex on a triangle, the same proof gives
$r\le b-2$ and needs only $n>2b-3$. In particular the improved
bound holds for bipartite $U$.

There is an algorithmic version. Choose a leaf or isolate to peel
when possible, and otherwise choose **any** degree-two vertex to
fold. A fold deletes that vertex and identifies its two neighbors,
discarding the loop if they were adjacent. A neutral fold requires
one prescribed follow-up operation unless a square has appeared.
For **each** such procedure, the cycle can be required to project
to a simple dyadic cycle at the stopping graph, with $r$ exactly
the number of switches in the reverse lift below. Only the
existence of the final dyadic cycle uses a global minimum.

## Progress with no degree restriction

At the start of a round use the following stopping rules in order.

* If there is a four-cycle, use it.
* If the current deficit is at most two, use the smaller-graph
  hypothesis.

Otherwise a vertex of degree at most two exists. Deleting an
isolate or leaf drops the deficit by at least one. In the
remaining case the minimum degree is two. For a chosen vertex
$t$ of degree two let its neighbors be $a,b'$ of degrees $i,j$.
A fold does not create parallel edges since a second common
neighbor of $a,b'$ would give a square. Its new degree is
$i+j-2$ when they are nonadjacent and $i+j-4$ otherwise.
All other surviving vertices keep their degrees.

For nonadjacent neighbors the new deficit there is at most the
old total at $a,b'$, since $i,j\ge2$. The deficit at $t$ has
also disappeared. For adjacent neighbors compare
$$
                    (7-i-j)_+\quad\text{with}\quad
                    1+(3-i)_++(3-j)_+ .
$$
The former is smaller if either degree is at least four. Equality
is possible only when $i,j\in\{2,3\}$. In this neutral case stop
if a square has appeared. Otherwise immediately process the
merged vertex.

* If at least one degree was two, the merged degree is at most
  one, so peel that vertex.
* For $i=j=3$, the merged vertex has degree two. Its two
  neighbors $p,q$ were the unique outside neighbors at $a,b'$.
  They were distinct by square exclusion. They are nonadjacent,
  since $p,a,b',q,p$ would have been a square. Fold the merged
  vertex, this time with a strict decrease of the deficit.

Thus every completed round drops deficit by at least one and
removes at most four vertices, using at most two folds. This is
why even the neutral triangle case does not require a cutoff on
the number of adjacent exceptional vertices.

## Nonemptiness and cycle lift

At the start of any round before stopping, (1) still holds with
current parameters because the size loss is at most four for each
unit of deficit decrease. While the deficit is at least three,
there are at least four vertices. A fold always leaves a vertex.
A single peel also does, as does peeling immediately after a
neutral fold because that round deletes only three vertices.
Hence the procedure stops with a nonempty graph after at most
$b-2$ rounds including any final partial round. With no triangular
folds the same argument uses two vertices per round and the
invariant $n>2b-3$. In a bipartite graph the folded neighbors
always have the same color, and the coloring survives the fold.

Reverse the steps from a simple dyadic cycle in the stopping
graph. A peel requires no change. At a merged vertex used on the
cycle, each incident cycle edge has a unique old endpoint among
$a,b'$. If the two endpoints agree, lift to that vertex alone.
Otherwise insert the two-edge path $a,t,b'$ in the appropriate
order, **also when $a,b'$ were adjacent**. No other preimage
of these three vertices occurs on the current cycle. Thus every
reverse step preserves simplicity and adds either zero or two
edges. This proves (2) with the stated switch count.

For a proper nonempty region of order $n$ in a minimum, let $c$ be its number of
outgoing edges plus its number of ambient terminals. Its deficit
is at most $c$, regardless of degrees. Thus whenever $n>4c-9$
this gives a shifted cycle with $r\le2(c-2)$. In particular if
$c=o(n)$ the total shift is $o(n)$. The proof does not imply
that the shift is small relative to the cycle length, or that any
fold can be undone with zero total shift.
