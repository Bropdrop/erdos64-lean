# Two vertices of the third tree and a restriction on all costs

Use [the three trees from a minor](TREES.md#from-any-complete-bipartite-minor)
and a subset $S$ of their common leaf labels. We keep two
nontrivial **binary** partitions $\mathcal A,\mathcal B$ of
$S$, with distances $A,B$ between different sides in $T_1,T_2$
respectively. Label each side by a bit, writing $\alpha(x)$
and $\beta(x)$ for the bits of a leaf. More general partitions
can be coarsened to two classes. Here $T_3$ is **arbitrary**.
In particular its marked leaves need not be at a common depth.

For an ordered pair $x,y$ of labels use its actual path in
$T_3$. Its length is $d_3(x,y)$ and its type is the two bits
$(\alpha(x),\beta(y))$. Allow $x=y$, with length zero and the
one-vertex path. Both orientations are available. Write
$\bar\sigma$ for the type with both bits reversed.

## Complementary costs force an intersection

Fix any power $D\ge4$ of two and suppose $d=D-A-B\ge0$.
For each integer $0\le u\le d$ and type $\sigma$ take the
family $\mathcal F(u,\sigma)$ of these paths of length $u$
and type $\sigma$. The complementary family is
$\mathcal F(d-u,\bar\sigma)$.

If the original graph is dyadic-free, **some single vertex**
of $T_3$ meets all members of one of the two families. The
assertion is vacuous for an empty family.

Indeed, if disjoint paths $xy,zw$ occur in complementary
families, follow $xy$ in $T_3$, $yw$ in $T_2$, $wz$ in
$T_3$ and $zx$ in $T_1$. The two row paths have lengths
$B$ and $A$ by the type comparison. Dropping any trivial
paths gives a simple cycle, since the interiors in the
different trees are disjoint and no interior contains a
common leaf. Its length is $u+B+(d-u)+A=D$. Thus **every**
member of one family meets **every** member of the other.

If the first family contains two disjoint paths, any path
meeting both must contain the unique shortest connection
between their subtrees. Any vertex on that connection
suffices for the second family. Otherwise the first family
is pairwise intersecting. Root $T_3$ anywhere and choose a
member whose nearest point to the root is deepest. For each
other member take a common vertex. The root path to this
vertex passes through the two nearest points, so the chosen
deepest point belongs to the other member as well. This
proves the assertion.

In consequence at most $2(d+1)$ of the $4(d+1)$ entries
$(u,\sigma)$ can admit **two vertex-disjoint realizations**.
Indeed complementary entries are paired without fixed points.
This test concerns disjointness within each entry separately.
It makes no assumptions on compatibility between the choices
for different entries. It also holds on replacing the interval
of lengths by any subset closed under $u\mapsto d-u$, with
the bound twice the cardinality of that subset.

When $u=0$ an occupied type already rules out the complementary
entry altogether. A singleton of that type cannot be an endpoint
of an opposite path by the bit comparison, or an interior vertex
since it is a leaf. In particular, if **all four cells** of the
two splits contain labels, distance $D-A-B$ is absent everywhere
on $S$. No parity or spacing of other distances is required.

## Two deletions for simultaneous support

Let $P>A\ge B$ be a power of two at least four. Put $a=P-A$
and $b=P-B$. A label supports a length in $T_3-Z$ when a
path of that length to another label avoids every vertex
in $Z$.

**Theorem.** If there is no cycle of length $P$ or $2P$,
there is a set $Z\subseteq V(T_3)$ of at most **two vertices**
such that every label supporting **both** $a,b$ in $T_3-Z$
belongs to a single side of one of the two splits.

To prove it, compare the two **unordered** pairs of opposite
types, $00,11$ and $01,10$. In each choose one orientation
$\sigma,\bar\sigma$. Use the preceding intersection theorem
with $D=2P$ and $u=a$, so the complementary length is $b$.
Delete one vertex killing the first entry or its complement,
for each pair. This uses at most two vertices in total.

Every $a$-path in $T_3$ joins labels with equal $\alpha$ by
exclusion of the length $A+a=P$ in the first and third trees.
Likewise a $b$-path joins labels with equal $\beta$. Thus a
label $x$ supporting both levels in $T_3-Z$ realizes both
entries at type $(\alpha(x),\beta(x))$. Orient its $a$-path
**toward** $x$ and its $b$-path **away** from $x$. This proves
the claim about the type even if the other endpoint changes
its other bit. For each opposite pair, at least one of the two
types can no longer occur on a label with both levels. Any set
of two-bit strings containing no opposite pair is constant in
at least one coordinate. The theorem follows.

If $M$ is the largest side size, a sufficient condition for
a $P$- or $2P$-cycle is therefore that after **every** deletion
of at most two vertices of $T_3$, more than $M$ labels still
support both levels. These tests also cover $a=b$.

For a version requiring no deletions in the test, suppose $T_3$
is subcubic, let $N$ count the labels supporting both levels in
the intact tree, and put $m=|S|$. A radius-$b$ ball has at
most $1+3(2^b-1)$ vertices. Outside the two such balls centered
at the deletions, no path of length at most $b$ from a label
can meet a deleted vertex. Hence the absence of a cycle of
either length requires
$$
                   N\le M+2(3\cdot2^b-2).
$$
For fixed $A,B,P$ and balanced splits this forces at least
$m/2-O_b(1)$ labels to miss one of the two distances already
in the intact tree.

A large minor supplies the trees, but it need not supply the
two splits with constant crossing distances on many labels.
Even given the splits, the lengths at issue can be missing or
the required paths can be concentrated through the two vertices.
The conclusion is a restriction on those possibilities.
