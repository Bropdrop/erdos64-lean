# Actual lengths on three trees with the same leaves

Here a power is a power of two at least four. All lengths count
edges of the given simple graph. We give a sufficient condition
requiring only **two specified distance levels** in one tree and
two splits of the leaves in the others. The proof may use two
separate passages in the same tree. These passages must be
vertex-disjoint.

## From any complete bipartite minor

Take three disjoint connected row sets and $t\ge2$ disjoint
connected column sets, all rows disjoint from all columns.
For every row $i$ and column $x$ fix an actual edge $u_{ix}v_{xi}$
with its first end in the row and second in the column. In
each set fix a spanning tree. It suffices to work in a finite
connected subtree containing the chosen ends. Repeated ends
inside any set are allowed.

In column $x$ let $m_x$ be the median in its tree of the three
ends $v_{xi}$. The paths to the median intersect only there,
even if some are trivial. Enlarge each row tree using its
chosen contact edges and these paths, and prune to the subtree
spanning the $m_x$. The result is three trees $T_1,T_2,T_3$
intersecting pairwise exactly in the common leaves $m_x$.
We identify each label $x$ with its leaf. Write $d_i(x,y)$ for
the distance in $T_i$. For distinct $x,y$ this is precisely
$$
 d_i(x,y)=1+d_{C_x}(m_x,v_{xi})+d_{R_i}(u_{ix},u_{iy})
             +d_{C_y}(v_{yi},m_y)+1,
$$
with the distances on the right measured in the fixed trees.
For instance the path between rows $i,j$ through column $x$
costs $2+d_{C_x}(v_{xi},v_{xj})$, including both contact edges.

The following two costs always occur on simple cycles.
For distinct rows $i,j$ and distinct labels $x,y$ one has
$$
                    d_i(x,y)+d_j(x,y).                         \tag{1}
$$
For distinct rows $i,j,k$ and distinct labels $x,y,z$ one has
$$
                    d_i(x,y)+d_j(y,z)+d_k(z,x).               \tag{2}
$$
Indeed each row path is simple and its interior misses all
common leaves and all other trees. These formulas are exactly
the two sums obtained by collecting the costs of the row and
column paths. [Lean](../../../Erdos64/MinorLengths.lean)
proves these simple-cycle constructions with exact support and
length, for the sums **before** regrouping. The independent
[specifications](../../../MinorLengthsChallenge.lean) allow
arbitrary index types. The theorem `minor_routes` supplies
the routes from connected branch sets and the existence of
the contacts. It takes arbitrary connected spanning subgraphs,
so the distance costs can also be taken in the induced graphs
themselves. The four other theorems allow arbitrary compatible
simple routes and include both dyadic implications. The tree
regrouping, distance forcing and repeated-row construction below
are written proofs.

## Two splits and two distance levels

Work with any subset $S$ of at least two labels. Assume that on
$S$ there are two nontrivial partitions $\mathcal A,\mathcal B$
with the following properties.

* Labels in different classes of $\mathcal A$ have $d_1=A$.
* Labels in different classes of $\mathcal B$ have $d_2=B$.
* For a vertex $o$ of $T_3$ all labels in $S$ have the same
  distance from $o$.

Here $A\ge B>0$ after exchanging the first two trees if necessary.
A partition can have more than two classes. For example different
branches about a root give such a partition on labels at a fixed
depth. No condition is made on distances within a class in the
first two trees.

Fix **any** power $P>A$ and put $a=P-A$, $b=P-B$. A label
supports a level $L$ if another label in $S$ is at distance
exactly $L$ from it in $T_3$.

**Theorem.** Take $x,z$ separated by both partitions. Suppose
one of the following holds.

1. $A+B=P$.
2. $A+B<P$ and $x$ supports $a$ and $P-A-B$.
3. $A+B>P$, $x$ supports $a,b$ and $z$ supports $b$.

Then there is a simple cycle of length $P$ or $2P$.
Two nontrivial partitions on the same set always have a pair
separated by both. Indeed if every pair separated by the first
is together in the second, even two labels together in the first
are together in the second by going through a different class.
This would make the second partition trivial.

**Proof.** Case 1 follows from (1). Assume henceforth no cycle
of length $P$ occurs by (1). At any supported level $L$ in
$T_3$, the labels within distance $L$ of a supporting label
are exactly the marked descendants of its ancestor $L/2$ edges
up the tree rooted at $o$. Indeed the leaves have equal depth,
so $L$ is even and the distance is twice the distance up to the
last common ancestor. At least two child branches of this
ancestor carry labels. Points in different such branches are at
distance exactly $L$, so the graph on this cluster joining pairs
at distance $L$ is connected. Clusters at one level are equal
or have vertex-disjoint descendant subtrees.

At level $a$ an exact-distance pair must be in the same
$\mathcal A$ class, or (1) costs $A+a=P$. Thus each supported
$a$-cluster lies in one $\mathcal A$ class. Likewise each
supported $b$-cluster lies in one $\mathcal B$ class.

In case 2 choose $y$ with $d_3(x,y)=P-A-B<a$. It lies in the
$a$-cluster of $x$, so $y$ and $z$ are separated by $\mathcal A$.
In particular $x,y,z$ are distinct. The three paths from $x$
to $y$ in $T_3$, $y$ to $z$ in $T_1$ and $z$ to $x$ in $T_2$
give a simple cycle of length $P$ by (2).

In case 3 the two $b$-clusters at $x,z$ are disjoint since
their $\mathcal B$ classes differ. Choose $y,w$ with
$d_3(x,y)=a\le b$ and $d_3(z,w)=b$. The paths $xy$ and $zw$
in $T_3$ are vertex-disjoint, being in the two different
descendant subtrees. The leaves $y,w$ are separated by
$\mathcal B$. Follow the actual paths
$$
       x \xrightarrow{T_3} y \xrightarrow{T_2} w
         \xrightarrow{T_3} z \xrightarrow{T_1} x .
$$
The four joins are distinct, each path is simple and all
interiors are disjoint. Its length is exactly
$a+B+b+A=2P$. This finishes the proof.

## All heights and missing levels

For example suppose there are three rooted trees with identical
leaf labels meeting only at those leaves. Each has all its
leaves at one positive depth $h_i$, possibly different between
trees, and each root separates at least two nonempty branches.
Relabel so $h_1\ge h_2$ and $h_3\ge h_1$. Suppose every
nonleaf in the third tree has at least two children.
Then a dyadic cycle exists at **every** choice of such heights.
Use $A=2h_1,B=2h_2$ and take the least power $P>A$. In case 2
the required positive levels are at most $P-A\le A$. In case 3
they are at most $P-B<A$. All are even and supported at every
leaf by branching in $T_3$. The theorem applies. In particular
three complete binary trees of equal height suffice for **any**
identifications of their leaves. Additional edges in the ambient
graph do not matter.

There is a quantitative necessary loss in incomplete models.
In case 2 or 3 let $E$ be the labels supporting both indicated
levels at $x$ and let $M$ be the maximum class size of the two
partitions. In a dyadic-free graph
$$
                             |E|\le M .
$$
Otherwise both partitions restricted to $E$ would be nontrivial,
giving $x,z$ meeting all requirements simultaneously. Thus
$|S|-M$ labels must lack at least one specified distance.

For a more concrete bound, suppose $T_3$ is rooted with at most
two children per vertex, labels in $S$ at depth $H$, and both
required levels are even and at most $2H$. In a dyadic-free
graph
$$
                            2|S|\le 2^H+M .
$$
Indeed encode the labels by binary strings of length $H$,
assigning the two children different bits at each fork. A label
missing level $2d$ has an ancestor $d$ steps up with no label
in the opposite child slot. For each deficient label take the
highest such deficient ancestor among the required levels.
Distinct chosen ancestors have disjoint descendant subtrees,
since an earlier deficiency also applies to the entire lower
subtree. Flip the bit immediately below the chosen ancestor.
This maps the deficient labels injectively to unused addresses,
so $|S|-|E|\le2^H-|S|$. The displayed bound follows. For
balanced two-class splits it requires $|S|\le 2\cdot 2^H/3$.

In particular take three rooted trees with at most two children
per vertex, with $n$ common leaves all at depths **at most** $H$
in each tree, possibly at different depths. If $H\ge1$ and
$n>15\cdot 2^H/16$, a dyadic cycle is forced. Each tree has at
most $2^H-n$ leaves above depth $H$, since each such leaf
occupies at least two depth-$H$ slots. Thus more than
$3\cdot2^H/4$ leaves are at depth $H$ in all three trees.
Use these for $S$ and $A=B=2H$. The first two root partitions
have maximum class size at most $2^H/2$. With the least power
$P>A$, case 1 settles $P=2A$ and otherwise the missing-level
bound gives a contradiction.

The forced [complete bipartite minors](../../boundary048/topology/README.md)
alone place no upper bound on branch-path lengths. Arbitrary
subdivisions can even make every length divisible by three.
The remaining question is how the additional incidences of
minimum degree three constrain the missing levels or supply
new paths with the required costs.
