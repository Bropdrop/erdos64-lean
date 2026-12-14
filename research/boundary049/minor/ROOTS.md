# A simultaneous cost constraint for arbitrary minor trees

Use [the three trees of a complete bipartite minor](TREES.md#from-any-complete-bipartite-minor).
No balance, common depths, or constant distances across a split
are required here. We work in a graph containing no simple cycle
of dyadic length, where dyadic means a power of two at least four.

In each of $T_1,T_2$ choose any nonleaf root $o_i$ and divide
the components after deleting it into two groups. The trees
span at least two common leaves and a path between two of them
has length at least two. Such roots exist. Give each label $x$
its group bits $\alpha(x),\beta(x)$ and heights
$$
                     f_i(x)=d_{T_i}(o_i,x).
$$
For an oriented path $xy$ of $T_3$ between common leaves, put
$$
       \sigma(x,y)=(\alpha(x),\beta(y)),\qquad
       W(x,y)=f_1(x)+d_3(x,y)+f_2(y).
$$
The single vertex $x=y$ counts. Every cost is at least two.
All orientations and paths are included.

## All dyadic lengths up to a cutoff at once

**Theorem.** For each integer $L\ge4$ one can delete fewer than
$4L$ vertices of $T_3$ such that the sets $S_\sigma$ of costs
of the surviving paths satisfy
$$
          (S_\sigma+S_{\bar\sigma})\cap
          \{2^k: k\ge2,\ 2^k\le L\}=\varnothing
$$
simultaneously for all four bit pairs $\sigma$, where the bar
flips both bits. In taking the sumsets there is **no further
disjointness test**. The two chosen paths may even meet. Only
the paths in $T_3$ must avoid the deletion. The other trees
and the heights are unchanged.

Indeed if $xy,zw$ of opposite types are disjoint, the actual
$T_1$-path $xz$ runs through $o_1$ and the $T_2$-path $yw$
runs through $o_2$. These paths close the two in $T_3$ to
a simple cycle of length $W(x,y)+W(z,w)$, also when either
or both $T_3$ paths are singletons. Thus at every dyadic
$D\le L$, the families with entries
$$
                  (u,\sigma),\quad (D-u,\bar\sigma)
                  \qquad (2\le u\le D-2)
$$
are cross-intersecting. Here an entry prescribes the full cost
and the type. By the [tree intersection argument](HUBS.md#complementary-costs-force-an-intersection)
one vertex suffices to kill one whole entry in each pair.
Do this only when both entries are occupied. There are
$2(D-3)$ unordered pairs at $D$. Summing and taking the
union of the chosen vertices costs less than $4L$, by the
geometric series. Each forbidden sum lost at least one of
its entries. This proves the claim.

For example if the number of columns tends to infinity and
all three tree diameters are sublinear in that number, the
full simultaneous restriction on **all** dyadic sums costs
only a sublinear deletion. Use twice the sum of the diameters
as $L$. In the subcubic case deleting $q$ vertices leaves at
most $1+2q$ components of $T_3$. Thus almost every label,
in the sense of a fraction tending to one, is in a surviving
component having arbitrarily many labels. Indeed at most
$q+B(1+2q)$ labels are deleted or in components of at most
$B$ labels, for any fixed $B$. Pairs of surviving labels
within a component retain their exact original path costs.

## Two deletions for any one imbalance and any power

Write $\Delta(x)=f_2(x)-f_1(x)$. For a dyadic $P$ call a
label $x$ eligible after a deletion if, for each $i=1,2$,
there is a label $y_i$ joined to $x$ by a surviving $T_3$
path with
$$
                   f_i(x)+d_3(x,y_i)+f_i(y_i)=P.             \tag{1}
$$
The two partners need not agree. Again singletons are allowed.
For fixed $P$ and any fixed integer $h\ge0$ one can delete at
most **two** vertices so that all eligible labels with
$|\Delta(x)|=h$ are on a single side of one of the two splits.

To prove it, any partner $y_1$ in (1) must have $\alpha(y_1)
=\alpha(x)$. Otherwise the path in $T_1$ through the root and
the path in $T_3$ would give a simple $P$-cycle. Likewise
$\beta(y_2)=\beta(x)$. Now the directed paths $y_1x,xy_2$
have the same type $(\alpha(x),\beta(x))$ and costs
$P+\Delta(x),P-\Delta(x)$ respectively. Thus both costs
$P+h,P-h$ occur at the type of each such eligible label,
regardless of the sign of $\Delta(x)$. If $P-h<2$ there
are no eligible labels under consideration.

For the two unordered opposite type pairs, choose one
orientation $\sigma,\bar\sigma$ of each. Apply the same
intersection argument at $D=2P$ to entries $(P+h,\sigma)$
and $(P-h,\bar\sigma)$. This costs at most one vertex per
pair. No opposite types can now both carry eligible labels
of the specified absolute imbalance. The remaining types are
constant in at least one bit. This also holds simultaneously
for every $P$ with $2P\le L$ and every $h$ under the single
larger deletion of the first theorem, with the surviving side
allowed to vary.

All these assertions concern actual branch lengths of any
fixed minor model. They do not imply that the required sums
or partners are attained in a general graph.
