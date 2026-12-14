# Local splitting controls the total cost of enforcing the sums

Let $Q[U]$ range over the
[primitive cubic regions of packet 048](../../boundary048/local/CORES.md)
with $m=|U|\to\infty$ and $b(U)=o(m)$. Use any of the seven
assignments, including all singletons. Let $G$ be the actual
expansion and assume it contains no simple dyadic cycle.
We need just the following two consequences of the hypotheses.

* $G$ has uniformly bounded degree and order between $m$ and $15m$.
* Every packing of $o(m)$ vertex-disjoint simple paths of $G$
  covers $o(m)$ vertices. This follows from equation (1) of the
  cited proof because each visited site has at most 15 vertices.

Choose **any** family of $k=o(m)$ disjoint $K_{3,t}$ minor
models in $G$, allowing different $t\ge2$ in each.
A model in $Q[U]$ also gives one in $G$, by replacing each
site in its branch sets by the full connected region there.
For every model form the [three pruned trees](TREES.md).
All routing and length calculations below use $G$.
The **support** means only the union of the pruned trees,
which may be much smaller than the original branch sets.

## One deletion across the family

For each model choose arbitrary nonleaf roots and binary
groupings in its first two trees. There are sets of vertices
in the respective third trees, of **total** order $o(m)$,
such that after deleting them the [opposite-type sums](ROOTS.md)
in every model avoid **all** dyadic lengths simultaneously.
Each cost set uses the paths in its surviving third tree
forest and the original heights in the other two trees.

In fact let $D$ for one model be twice the sum of its three
tree diameters. All the sums for the model are bounded by
$D$. For the first trees, one diameter path per model gives
$k$ disjoint paths. Their total length is $o(m)$. Apply this
separately to the other two tree positions, since paths in
different positions can meet at labels. Thus $\sum D=o(m)$,
and the deletion bound $4D$ of [the cost theorem](ROOTS.md)
with cutoff $D$ gives the result.

Write $Z$ for the union of these deletion sets. For each
fixed $B$ all but $o(m)$ labels across the family survive
in third-tree components with more than $B$ labels. Indeed
the total number of components after deletion is at most
$k+\Delta |Z|=o(m)$ for the uniform degree bound $\Delta$.
The exceptions cost at most $|Z|+B(k+\Delta |Z|)$ labels.
All pairs of labels in each such component still supply
their exact original paths in the third tree.

Even the total order of the third-tree components with at
most $B$ labels is $o(m)$. Their leaves, counting isolated
vertices, are original leaves or neighbors of deleted vertices,
so number $o(m)$ in total. In a tree with at least two vertices
the number of vertices of degree at least three is at most
the number of leaves, by summing degrees. Delete those branching
vertices. This produces only $o(m)$ disjoint paths, including
singletons, by the degree bound. The second hypothesis now
proves the order assertion.

Consequently, if the total support is at least $\epsilon m$
for fixed $\epsilon>0$, the number of labels is $\Omega(m)$.
Otherwise on a subsequence with $o(m)$ labels apply the same
branching-vertex deletion argument separately to **all** trees
in each position before any other deletion. Every leaf of a
pruned tree is a label, so each position would have total order
$o(m)$. In this positive-support case, almost all labels in the
usual relative sense therefore survive in components of growing
label count.

## Simultaneous choices of roots

One can strengthen the conclusion to an increasing family of
splits. Write $s=\sum D$. Since $s=o(m)$ we may choose integers
$h\to\infty$ so slowly that $4^h s=o(m)$, for example the
integer part of $\frac12\log_4(m/(s+1))$ for large $m$.

For each of the first two trees in a model, successively split
its set of labels for $h$ rounds, stopping a class at one label.
For a class of size $r\ge2$, use a nonleaf vertex as root so
every component of its deletion has at most $r/2$ members
of that class. For $r>2$ walk toward any component exceeding
half until none remains. The walk cannot reverse an edge
and cannot stop at a leaf. For $r=2$ take an interior point
on their connecting path. Group the branches into two groups,
each with at most $2r/3$ members of the class. If one branch
has between $r/3$ and $r/2$, take that branch alone. Otherwise
accumulate branches until reaching $r/3$ for the first time.
This grouping defines a split on **all** labels, although
its balance was needed only within the class being split.

There are fewer than $2^h$ such root choices per tree. Take
the union of the third-tree deletions for every pair of root
choices within each model. The total cost is at most
$4\cdot4^h s=o(m)$, so the component estimates above still
hold. Every final class in either tree has at most
$\max(1,(2/3)^h t)$ labels. Any two labels in different
final classes are distinguished by a recorded split.

In particular, take any two surviving third-tree paths
$xy,zw$ in one model. Suppose $x,z$ are in different final
classes for the first tree and $y,w$ in different final
classes for the second. Then
$$
         d_3(x,y)+d_3(z,w)+d_1(x,z)+d_2(y,w)
$$
cannot be dyadic, **even when the third-tree paths meet**.
Use the pair of recorded splits distinguishing the indicated
labels. The displayed number is precisely the sum of the two
opposite-type costs for those roots. No inference of simplicity
for intersecting paths has been made.

The [minor necessity theorem](../../boundary048/topology/README.md)
forces large models, but it does not give positive density of
their pruned supports. Also, a deletion of negligible total
order may break a third tree into many components. The argument
does not show that the residual sums must contain a power.
