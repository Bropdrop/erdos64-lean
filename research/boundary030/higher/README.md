# The last double links and three simultaneous detours

Use the [second grouping](../merged/README.md), before merging
the doubles into D. Write $A$ for one of R,S,V,W,X. Each
remaining double is between $A$ and O and they form a matching.
The [triangle calculation](../regroup/) for a single doubled
side uses only these ten block types, independently of the D
calculation. Thus no outside block meets both parts. As in the
[proof of simplicity](../merged/README.md#simplicity-after-merging-each-remaining-double),
after merging these doubles the graph is simple. In particular
we do not assume simplicity as a hypothesis on the initial contacts.

**Lemma.** The union of the two parts of such a double has no
simple cycle of length 40.

The union has 48 vertices and 16 free marks, thirteen on $A$
and three on O. A 40-cycle omits eight vertices. Each free mark
has both endpoints of degree two in the union. Hence every such
mark touched by the cycle is traversed and at most four marks can
be missed. Choose nine traversed marks of $A$. Each meets a
distinct outside block by the matching property. None of these
blocks meets the O part. The [single-link test](../merged/README.md#returning-along-one-link)
excludes B and all the merged short circuits as neighbors of $A$.
The nine neighbors therefore belong to O,T,U and are unmerged
vertices in the earlier simple graph on O,T,B,U.

These nine cannot contain a clique on four vertices. A clique
containing U would contain a triangle through U, excluded in the
[earlier simple graph](../doubles/README.md#triangles-and-squares).
A signed clique on O,T contains a balanced triangle or square.
Indeed take an edge and two two-edge paths with those ends.
Two of the three paths have the same sign sum. All vertices of
the resulting balanced circuit would already have been grouped.

So there are three pairwise nonadjacent neighbors. Here is the
short Ramsey argument. In the complement on nine vertices assume
there is no triangle. No independent set of size four exists,
so the neighbors of any vertex form an independent set of size
at most three. There are at most five other nonneighbors,
since six vertices contain a triangle or an independent triple
(consider three neighbors or three nonneighbors of one vertex),
and an independent triple among the nonneighbors would extend
to four. Thus every degree is three, impossible on nine vertices.

Through each of these three disjoint neighbors replace the
corresponding shared mark by the other nine edges of a constituent
ten-cycle containing it. Each replacement meets the union only
in its two prescribed endpoints. The resulting cycle is simple
and has length $40+3(9-1)=64$, proving the lemma.

## Replaying the reduction

Run `python3 -B research/boundary030/higher/check.py`. The
[constructor](blocksD.py) uses the numbering and rotations and
reflections of O described in the preceding proof. If the links
are $(i,j,r),(p,q,s)$ with $i<p$ and bits denoting reversal, put
the first O mark at zero without reversal. The second O mark is
then $(-1)^r(q-j)$ modulo five and has sign $(-1)^{r+s}$.
No symmetry of $A$ is required. The 1,190 rows become 119 cases.
The [checker](check.py) visits simple paths with their least
vertex first, testing for a closing edge at 40 vertices and
rechecking the length, distinctness, adjacency and the nine
traversed marks. This eliminates 89 cases. It compares the
remaining 30 cases and their full list of 300 unnormalized rows
with [remaining.txt](remaining.txt). Only these 30 D graphs
are required in the final circuit calculation. No assertion of
realizability is needed.
