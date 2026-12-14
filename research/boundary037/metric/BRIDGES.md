# When a single component supplies all the closing paths

Take a finite simple graph $G$ and a simple path $P$ of length
$D$ with prescribed ends, or a simple cycle of length $D$ opened
at a fixed edge. Number the positions in order, retaining the
opening edge when making replacements. Take one component $Z$
off $P$. At any set of distinct positions meeting $Z$ choose
one edge into it per position. Use a tree in $Z$ containing
the chosen neighbors, and attach a leaf for each position
by its chosen edge. Write $t_{ij}$ for tree distance between
the leaves at positions $x_i,x_j$. A tree route becomes an
actual detour when the leaf copies are replaced by their
positions.

Suppose $P$ is longest with the prescribed ends, or a longest
cycle, **of its parity**. Keep any contacts of one color, where
color is the parity of the sum of the index on $P$ and the
depth of its leaf from a fixed tree root. At least half can
always be kept. For any two such contacts
$$
         t_{ij}\le x_j-x_i,\qquad L_{ij}=x_j-x_i+t_{ij}
                          \ \text{is even}\quad(i<j).
$$
Indeed replacing that interval gives a simple path or cycle
of the original parity. A closing tree route of length at
least two cannot duplicate an edge of $P$. This is the only
use of longestness here. It suffices to have the two displayed
properties directly.

## A sufficient criterion with no prescribed contact order in the tree

Take $m$ contacts as above, with integer parameters $b\ge2$
and $f\ge0$. Assume that for **each** pair at index difference
$h=j-i$, after fixing its tree route, at least $h-f$ intervals
inside $[x_i,x_j]$ have the following properties.

* Intervals can meet only at a shared endpoint. Each has
  at most $b$ edges. On each interval use any one of a family of
  simple paths between its ends, including the original
  segment. Each path meets $P$ only inside that interval.
* All options in different intervals are disjoint off $P$.
  Every option avoids the interior of the closing tree route.
* The savings (original length minus the new edge count)
  lie in $[0,b]$ and their gcd on each interval divides two.
  A constant zero set does not qualify.

The intervals and options may depend on the pair. If $G$
contains no dyadic simple cycle and
$$
                   B=4(b^2+f+1)\le D^{2/3},
$$
then
$$
                   m=O(D\exp(-c\sqrt{\log D}))             \tag{1}
$$
for an absolute $c>0$. Thus for any fixed positive contact
density and bounded parameters, sufficiently long examples
satisfying the criterion **must contain a power of two**.
The bound also allows both parameters to grow.

To prove this, take a pair with $h/4\ge B$. At least
$(h-f)/2$ intervals have one common gcd $g=1$ or $2$.
Divide their savings by $g$ and reserve $b$ of the sets.
All contain zero, lie in $[0,b]$ and have gcd one. By the
[sumset theorem](../../boundary035/sumset/README.md)
their sum contains $b+1$ consecutive integers starting
at most at $b^2$. Each further set extends the upper end by
at least one, since its maximum is between one and $b$.
The result includes every integer from $b^2$ through
$\lfloor(h-f)/2\rfloor$. In original units this gives
all even savings between $B$ and $h/4$. For $h/4<B$ that
requirement is empty.

Apply the replacements **between** the selected contacts.
They concatenate into one simple path, because the original
segments have disjoint interiors and off-path vertices
cannot be reused between intervals. Closing it along the
selected tree path gives a simple cycle of exactly the sum
of its two path lengths. In particular the closing path is
still available after every choice. This gives every even
length in $[L_{ij}-h/4,L_{ij}-B]$. The
[unordered tree estimate](README.md) proves (1).

## Checking compatibility within the same component

Here are useful tests that only involve paths within $Z$.
For the saving assertions below one can assume absolute
longestness for $P$, or check directly that none of the
indicated replacements lengthen it.

Choose three positions $p<q<r$ in a short interval and
the minimal subtree joining their three leaves. Let $w$
be their median, the unique common point of the three
pair paths, and put $a=d_T(q,w)$. Use as alternatives
the original interval and each of the three single
detours. Write $u,v$ for the savings on $[p,q]$ and
$[q,r]$. The four savings are
$$
                         0,\ u,\ v,\ u+v+2a.
$$
This is the tree distance identity, obtained by cancelling
the two copies of the middle arm. If the three attachments
are represented on a common path with disjoint arms, the
[Lean identity](../../../BridgeChallenge.lean) includes
the cost when the middle arm lands beyond the other two
contacts. In particular $a=1$ suffices for the gcd condition,
as does an odd $u$ coprime to $2a$. If a position $q$ is
joined directly to the branch point the condition is automatic.

For each gap between the $m$ selected contacts, suppose
there is one such interval of at most $b$ edges inside
the gap. Require its three leaves strictly inside the gap,
and the subtrees for different gaps disjoint off $P$. Require
the gcd of the savings of every candidate triple to divide
two. The following alternatives suffice.

1. If every path between selected leaves meets at most $f$
   of these subtrees, omit those intervals for that pair.
   For example the diameter of the selected leaves plus one
   is an upper bound on $f$. Another useful bound is two
   if the subtrees lie in distinct branches off one path
   in the tree, each disjoint from that path.
2. Each gap may instead contain three eligible subtrees
   in three different components after removal of a single
   tree vertex, with that vertex outside all three. No simple
   path can touch all three. Keep a missed subtree in each
   gap. Here $f=0$. Require disjoint off-path supports across
   gaps for all candidate subtrees. The separating vertex
   may be different in each gap.

These tests give (1) with the **same component** supplying
both the closing route and the adjustable paths. Neither
requires the selected contacts to lie on a common tree path.
A [caterpillar example](../tree/EXAMPLE.md) shows the danger
of using the contact count alone. Every closing path can run
through the same spine that the proposed interior exchanges
would need. That example has degree-two vertices along $P$.
