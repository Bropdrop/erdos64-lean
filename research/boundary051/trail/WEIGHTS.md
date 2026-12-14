# At least seven triples in total

Let $H$ be the hypergraph of [a minimum failure](README.md),
and write $k$ for its number of triples, including the ones
at $t$. Then **$k\ge7$**, irrespective of the number of marks.
We use the six-edge cut bound, the restrictions on repeated
nonroot pairs, and the selected forest at $t$. Write $s$
for the number of selected incidences, either two or four.
Thus exactly $s$ of the triples touch $t$. The degree sum
gives $k$ odd.

## A two-tree criterion with a fifth incidence

Use the [red and blue construction](../../boundary050/hyper/RED.md#assigning-a-resource-to-either-tree)
on the mark set $V$ excluding $t$. Delete the unselected direct
incidences. Each matched pair at $t$ offers a mandatory link
with one endpoint chosen from each of the two corresponding
edges of the selected forest. Reserve some triples away from
$t$ as blue. The remaining triples away from $t$ and all direct
edges on $V$ are red.

For a partition of $V$ into $q\ge2$ parts, define

* $r$ as the greatest forest size on the parts using at most
  one offered link per mandatory pair,
* $z$ as the number of blue triples meeting three parts,
* $\mu$ as the cycle rank of the incidence graph between
  parts and crossing blue triples, joining each triple once
  to each part it meets,
* $W=\sum_A w(A)$, over the parts $A$, where
  $w(A)=2(|A|-1)-i(A)$ and $i(A)$ counts hyperedges
  entirely inside $A$.

Say $A$ catches a triple if it contains at least two members.
For the number $a(A)$ caught,
$$
                      2w(A)=d_H(A)-4+a(A).
$$
Hence singleton parts have weight zero and every other part
has weight at least $1+\lceil a(A)/2\rceil$ by the six-edge
cut bound.

The criterion for success by the two trees becomes
$$
                    W+r+z-\mu\ge (k+1)/2.                     \tag{1}
$$
Indeed let $e_R,e_B$ count crossing red and blue resources,
and $c_B$ count components of the parts connected by blue
resources alone. Then $q-c_B=e_B+z-\mu$. In the sum of the
$d_H(A)$, add the numbers $a(A)$. Every crossing edge away
from $t$ contributes twice, with one extra per triple, where
an internal triple contributes one in total. At $t$ each
direct incidence contributes one, each selected triple two.
Thus $4q+2W=2(e_R+e_B)+k+5$, proving (1) equivalent to
$e_R+r\ge q+c_B-2$. The one-part condition is automatic.
As in the cited proof, if (1) holds for all partitions the
resulting closed trail uses exactly the required incidences
and turns through $t$.

## The first cases

If $r=0$, each matched pair has all its possible endpoints
in one part, since every choice of endpoints is offered.
Thus all $s$ selected triples are caught and $W\ge1+s/2$.
When $W=0$ the rank is $s/2$. Indeed each mandatory link
offers at least two distinct nonloop pairs on the singleton
parts, by distinctness of the selected forest edges. Two
lists, if present, can therefore avoid parallel choices.

For $k=3$ we have $s=2$. For $k=5,s=4$ the same argument
works. Make the unique triple away from $t$ blue, giving
$\mu=0$. When $z=1$ we have $W+r\ge s/2$ by the preceding
observations. When $z=0$ some part catches that blue triple,
so $W\ge2$, and if $r=0$ then $W\ge1+s/2$. These bounds
give (1).

## A pair among three

Now $k=5,s=2$. There are three triples away from $t$.
Call two of them suitable if they share at most one mark
and the following situation does not occur.

> They have a common mark $x$ and there is $A\subseteq V$
> missing $x$ but containing both remaining members of each.
> Its cut size is six. It catches no third triple away from
> $t$, and catches either both selected triples or neither.

A suitable pair always exists. Repeated triples have
multiplicity at most two by the six-edge bound on a mark
pair. If two are identical, choose one and the distinct
third triple. Their intersection has size at most one by
the nonroot pair restriction. The displayed situation is
impossible since the repeated copy would also be caught.

For three distinct triples any two meet in at most one
member and disjoint triples suffice. Suppose then they
meet pairwise. If the three pairwise intersections are
distinct, the set $A$ for any pair would contain two
members of the third, impossible. The remaining possibility
is a common mark $x$ in all three.

If no pair works, take sets $A,A'$ for two different
pairs sharing a triple $E$. Their intersection contains
both members of $E$ other than $x$, and their union still
excludes $x,t$. Thus intersection and union cuts cost at
least six. By submodularity both cost exactly six.
But the intersection catches precisely $E$ among the
nonroot triples, and either zero or two selected triples.
Its odd catch count contradicts the weight identity.
This proves the existence of a suitable pair.

## Checking all partitions

Use the suitable pair as the two blue resources. If $N$
parts meet both blue triples, then $\mu=\max(0,N-1)$ by
the union of two stars. In particular $z-\mu\ge-1$,
with equality only if both triples project onto the very
same two parts. This follows by considering whether each
image has one, two or three elements.

* For $W=0$, all parts are singletons, $z=2,\mu=0,r=1$.
* For $W=1$, only one nonsingleton part exists and it
  catches nothing. Thus $z=2,r=1,\mu\le1$, the last
  bound using at most one common singleton.
* For $W=2,r=0$ one part catches both selected triples.
  This is the only nonsingleton and it catches no other
  triple. Again $z=2,\mu\le1$.

In the remaining cases $W+r\ge3$. Failure of (1) requires
$W+r=3$ and both blue triples projecting onto the same two
parts. If $r=1,W=2$, the two blue triples must be caught
by a single nonsingleton part $A$ of weight two, and it
catches exactly those two. If $r=0,W=3$, four triples are
caught including both selected ones. Again there can be
just one nonsingleton part $A$, now of weight three, and
it catches exactly those four. These conclusions follow
from $w(A)\ge1+\lceil a(A)/2\rceil$ on every nonsingleton.

In either case $d_H(A)=6$ by the weight formula. The
other part meeting both blue triples is a common singleton
$\{x\}$. This is exactly the situation excluded by the
suitable pair. Thus (1) always holds. This contradiction
excludes all odd $k\le5$, as claimed.
