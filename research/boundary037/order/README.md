# A separator inside a shared component

Let $P$ be a longest simple cycle of its parity in a finite
simple graph, or a longest simple path of its parity between
two specified terminals. This includes a longest even cycle
and any longest terminal path. Let $Z$ be **one** component off
$P$ with $r$ distinct contacts on $P$. Fix one edge into
$Z$ from each such position. No degree bound is assumed.

Open the cycle at any edge to order the contacts, leaving the
edge for closure. A replacement follows a simple path through
$Z$ between two contacts, instead of their interval on $P$.
Let $q$ be the largest number of replacements saving positive
even lengths, with pairwise disjoint closed intervals and
pairwise disjoint interiors off $P$. Every subset of them
works simultaneously, giving a simple cycle or simple
terminal path of the same parity. Write $s=16q+1$.

**Theorem.** If $r\ge256s^2$, a set of at most $128s^2$
vertices of $Z$ separates the specified attachments into at
least $r/(20s)$ components, counting a cut attachment as
an isolated pendant contact. Precisely, adjoin to $Z$ one
leaf per contact using the selected edge, to obtain $J$.
After removing the set from $J$, at least $r/(20s)$
components contain leaves. This counts components in the
actual graph with the attachments, including all non-tree
edges of $Z$.

Also there is a vertex of $Z$ with a fan of at least
$r/(8s^2)$ internally disjoint paths through $Z$ to distinct
contacts. Thus either there are $\Omega(r^{1/3})$ independent
even shortenings or a fan of that order. The separator
conclusion is useful when many arms end directly on a
high vertex, as occurs in a star. It does not count the
isolated pendant leaves as surviving pieces of $Z$.

## From ordered triples to a sum of degrees

Take a tree $F$ in $J$ spanning the new leaves and having no
other leaves. We shall choose it more specifically below.
Color the leaves by the parity of their index on $P$ plus
their distance in $F$ from a fixed root. For any two of
the same color their tree path is no longer than their
index distance. It is a replacement of the same parity,
so otherwise it lengthens $P$ in the required class.

For any three leaves of one color in increasing order, the
path through the tree between the outer two saves at least
two. Indeed adding the two successive tree distances counts
the branch to the middle leaf twice. This branch has positive
length.

Use the [interval and tree piercing bound](../tree/README.md)
on the closed index intervals and three-leaf subtrees of
these triples. A disjoint packing gives at most $q$
replacements. Therefore at most $16q$ points, on the
ordered path and in the tree together, meet every such
pair of sets. Write $X$ for the tree points and $\delta_v$
for degrees in $F$. At most $16q$ contacts are directly
lost as path points or tree leaves. The remaining indices
are in at most $s$ unmarked runs. In a single run and a
single component of $F-X$ there are at most four remaining
leaves, or three would have the same color. Since the
number of remaining tree components is at most
$1+\sum_{v\in X}(\delta_v-1)$,
$$
             r\le16q+4s\left(1+\sum_{v\in X}(\delta_v-1)\right).
$$
Under $r\ge256s^2$ this implies
$$
                  \sum_{v\in X}(\delta_v-1)\ge r/(8s).       \tag{1}
$$
Some vertex has degree at least $r/(8s^2)$. Each of its
branches has a leaf, proving the fan assertion.

## Preserving the separation despite non-tree edges

Choose $F$ minimizing
$$
                  \sum_{v:\delta_v\ge3}3^{\delta_v}
$$
among trees spanning the leaves in $J$, pruning any other
leaves. Vertices of degree two cost zero. For $l\ge5$
let $S_l=\{v\in F:\delta_v\ge l\}$. We claim that two of
the specified leaves in different components of $F-S_l$
cannot be joined in $J-S_{l-1}$.

Otherwise list the visits to $F$ on such a joining path.
Two consecutive visits lie in different components of
$F-S_l$. The subpath between them has interiors outside
$F$ and ends of tree degree at most $l-2$. Add it to $F$.
The resulting cycle contains a vertex of $S_l$, since the
old tree path between its ends goes through $S_l$. Remove
a cycle edge incident with this vertex on the old tree path.
The new tree spans the leaves. The decrease in cost at
this vertex is at least $2\cdot3^{l-1}$. The increase at
either end of the added subpath is at most $2\cdot3^{l-2}$,
including an increase from degree two to three since $l\ge5$.
All newly used interior vertices have degree two. This is
a strict improvement, proving the claim.

For nonempty $S_l$ the number of components of $F-S_l$
containing specified leaves is at least
$$
                       2+\sum_{v\in S_l}(\delta_v-2).         \tag{2}
$$
Indeed contract each such component and each component
without leaves to a vertex, keeping the vertices of $S_l$
separate. This is a tree. Vertices from components without
leaves have degree at least two, as an entire pendant
subtree would contain a leaf of $F$. The tree degree sum
identity now gives (2). The claim shows that (2) is also a
lower bound on the number of leaf-containing components
in $J-S_{l-1}$.

Use
$$
                    l=2+\left\lfloor\frac{r}{64s^2}\right\rfloor
                      \ge6.
$$
In (1) the part of $X$ outside $S_l$ contributes at most
$s(l-2)\le r/(64s)$. The rest contributes at least
$7r/(64s)$, so $\sum_{v\in S_l}(\delta_v-2)\ge7r/(128s)$.
This exceeds $r/(20s)$. Finally $F$ has just $r$ leaves,
so $|S_{l-1}|\le(r-2)/(l-3)\le128s^2$. Taking $S_{l-1}$
as separator completes the proof.

## Where other attachments must occur

If four-cycles are absent, no three consecutive positions
on $P$ can all attach to $Z$. Take their selected leaves.
Each of the first
two successive tree distances must be even, since an odd
one would replace a single edge by a longer odd path.
Thus the outer pair has even tree distance, at most two
by maximality. Its distance is exactly two and closing
along $P$ gives a four-cycle. This also works across the
chosen opening by reindexing the cycle.

In particular at minimum degree three each such triple
has a position admitting an edge off the path or cycle
that avoids $Z$. Such edges can still go to unrelated
parts of the graph, and the argument does not ensure a
family of compatible detours through them.
