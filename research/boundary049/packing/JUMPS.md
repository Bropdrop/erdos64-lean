# Ordered tripods are forced, with actual length restrictions

In [the local limit](LIMIT.md) of any sequence in the
[packing theorem](README.md) with $b=o(m)$ and $m\to\infty$,
the following holds almost surely.

1. The carrier contains three disjoint rays with infinitely
   many disjoint ordered tripods, one arm to each ray, in
   the sense of the [rail diagram](../length/README.md).
2. In **every** such arrangement fix a pair of rails and a
   constant $B$. Suppose there are infinitely many disjoint
   three-column intervals with all arm lengths and both
   intercolumn gaps on all three rails bounded by $B$. Write
   $N_j$ for their count strictly before column $j$. Then
   along a subsequence
   $$
                   D_{j-1}^v+A_j^v\ge c N_j
   $$
   for some $c>0$. Here $v$ denotes the omitted rail,
   $D$ sums the two actual gap lengths on the fixed pair
   and $A$ sums their two closing arms. In particular two
   rails cannot both have bounded gaps and bounded arms
   under this recurrence hypothesis.

These are restrictions on the **carrier**, also when all we
know is dyadic exclusion in its seven-region expansion. This
requires checking the lengths after substitution.

## Getting the order

Choose four disjoint rays maximizing the number of recurring
adjacencies. Their [recurrence graph](../../boundary048/topology/RAYS.md#the-recurring-connections)
is connected and [has a triangle](../../boundary048/topology/README.md#what-the-local-result-forces-together).
It therefore has a vertex adjacent to the other three.
Keep those three other rays as rails. Farther than any finite
prefix find three separate connections from the fourth ray
to them in succession. The interiors miss all four rays.
At each choice avoid all earlier paths and all rail prefixes
through the earlier endpoints. Join the three new attachments
on the fourth ray by its intervening segment. This is a
tripod after taking the middle attachment as center. The
attachments are distinct, and each arm has positive length.
Repeat farther out on all four rays. This gives the required
order, without any bound on the gaps.

## Counting the substituted vertices

Keep the decoration by region and port assignment at each
site when taking a convergent subsequence. The labels take
only finitely many values. Almost surely every finite decorated
ball occurs in some finite input. Thus the infinite expansion
has no dyadic cycle, as any such cycle would have a finite
witness. The carrier stays connected after any two vertex
deletions by one-endedness, cubicity and the four-neighbor
property in [the limit theorem](LIMIT.md).

For a singleton let $w=1$. For regions $3,7,15,K,A,B$ choose
$w=3,5,7,5,5,5$ respectively. These are attainable vertex
counts between **any** two ports by the [passage table](../../boundary046/obstruction/README.md#seven-exact-regions).
For every nonsingleton $w-1$ is also attainable for every
pair. Give the edge $xy$ of the carrier the positive integral
length $(w(x)+w(y))/2$. The resulting length of a carrier
simple cycle equals the sum of $w$ over its sites. This is
an actual simple cycle length in the expansion since each
visit uses exactly one internal path and one following link.
A designated nonsingleton can decrease it by one, independently.

We verify the [finite prefix argument](../length/ALL.md#a-finite-prefix-which-covers-all-even-residues)
in this metric. For any modulus $q>2$ and fixed omitted rail,
arbitrarily far out and avoiding any prescribed finite set
of external vertices, there is a two-path replacement whose
total change is nonzero modulo $q$. Allow the decrease by
one at an interior nonsingleton of a replacement. Indeed
if every change were zero, no sufficiently late nonsingleton
could occur internally on **any** permitted replacement,
including a straight passage. Otherwise the two costs at
that site already differ by one. Every sufficiently late
diagram vertex can occur internally. Reach any rail with
a state change in an earlier column, or use any arm and
its center in a switch there, restoring the prescribed pair
later. Consequently the diagram tail has unit lengths.
The [fan proof](../length/ALL.md#replacements) on that tail
uses only additional vertices internal to such replacements,
avoiding the finite forbidden set. They too would have to be
singletons. Its two congruences would force $q\mid2$.
This proves the claim in the required metric.

Now use the [sparse replacement proof](../length/SPARSE.md).
On the bounded three-column intervals the new lengths are at
most $7B$. The same single- and double-switch calculation
supplies a bounded nonzero change on each. All other distances
in the hypothesis on endpoint jumps have increased by at most
a factor seven. If $D_{j-1}^v+A_j^v=o(N_j)$ in the carrier,
the same upper bound holds in the new metric. The parity
calculation uses the integral edge lengths, and the finite
prefix can supply all even residues by the preceding claim.
It follows that **every sufficiently large even length** is
realized in the expansion, impossible. This proves assertion 2.

The obstruction can also be read as a dichotomy. Either
bounded three-column intervals eventually disappear for every
bound, or for each rail pair a jump at least proportional to
the accumulated number of such intervals occurs infinitely
often. The large minors alone do not preclude either behavior.
