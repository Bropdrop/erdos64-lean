# Consequences for arbitrary minimum degree and all contact choices

Let $G$ be a finite simple graph with no dyadic cycle. Take any
$p\ge2$ disjoint pentagons, called blocks, with **no edges between
distinct blocks**. Assume every vertex on a block has degree at
least three, except possibly one of degree two. There are no degree
conditions elsewhere. In particular the argument applies in the
one-deficit minimum of the [terminal reduction](../../docs/TERMINAL_SELECTION.md).

There is no chord on any block since a chord would create a square.
At each block vertex of degree at least three select **any one**
neighbor outside the blocks. Call these neighbors hubs. Make all
the choices once. On a subfamily call a hub private if just one
block of that subfamily selected it, even if several positions on
that block did so.

## A deletion rule holding simultaneously on every subfamily

If all block positions have a selection, every subfamily of at
least two blocks has at least two **different blocks** with
private hubs. Otherwise erase the assignments to private hubs.
This leaves at most one block incomplete, the other blocks full,
and every surviving hub used by two different blocks. The
[shared-hub theorem](HUBS.md) is a contradiction. If the position
of degree two occurs on a block $D$, in any subfamily containing
$D$ and another block, some block other than $D$ must have a
private hub by the same argument.

Thus one can order the blocks to end at **any** prescribed block
in the full case, or at $D$ in the exceptional case, by successively
removing another block with a private hub. The witnesses for the
removed blocks are different and none belongs to the final block.
This gives a triangular submatrix with nonzero diagonal in the
hub-by-block incidence matrix, over any field and for any nonzero
entries on its incidence pattern. Indeed take one additional row
from the last block, which has at least two distinct hubs by
square exclusion. In the full case one can even delete any one
hub row before testing column independence. In any nontrivial
dependence with support of size at least two, some private row
survives and sees exactly one nonzero coefficient. A single
column has at least three nonzero entries.

## Counting the exterior

If $G$ is triangle-free and $p\ge3$, at least
$$
                              p+8-\epsilon
$$
distinct vertices outside the blocks touch them, where $\epsilon$
counts the degree-two exception on the blocks. In fact a repeated
hub within a block would make a triangle or square. Remove $p-3$
blocks as above. The last three have $15-\epsilon$ incidences.
They lose at most four when counting distinct hubs. If at most
one pair shares two hubs, the sum of the three pairwise intersection
sizes is at most four, by the order-two ring test. Otherwise the
[two doubles](HUBS.md#repeated-pairs) use the same two hubs,
each shared by all three, and no pair can have any other common
hub. Each of the two costs just two in the count. The $p-3$
private witnesses removed earlier are additional, as required.

## Testing all choices without enumerating them

Let $S$ be the set of assigned positions on the blocks. Assign
an arbitrary probability distribution $p_{xh}$ on the available
neighbors of each $x\in S$, extended by zero elsewhere. Then
$$
 \sum_{x\in S}\sum_h p_{xh}
       \prod_{y\in S:\,B(y)\ne B(x)}(1-p_{yh})\ \ge\ 2-\epsilon ,
$$
where $B(x)$ is the block of $x$. Indeed choose independently
at every position. The left side is the expected number of
positions choosing a hub that no other block chooses. Every outcome
contributes at least the stated number by the deletion rule.
This bound holds on every subfamily of at least two blocks using
the corresponding exception count. A strict violation gives
one choice obstructing simultaneous avoidance. It is a sufficient
test, with no assertion that high degrees alone force a violation.

Even an arbitrarily large graph may have no pentagons. These
statements give necessary conditions wherever such families occur.
