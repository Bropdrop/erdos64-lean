# At least five triples away from the root

Continue with [the weight test](WEIGHTS.md) in a minimum
failure. The number $k-s$ of triples away from $t$ is odd.
The only remaining case with fewer than five is $k=7,s=4$.
We exclude it here, with the two selected pairs prescribed
arbitrarily.

Call a pair of the three nonroot triples suitable under
the same rule as before, with one change. The forbidden
set $A$ must catch a **union of whole matched pairs** of
the selected triples. This can be zero, two or four of
them. The existence proof in [the preceding note](WEIGHTS.md#a-pair-among-three)
is unchanged. In its common-mark case the intersection of
two possible sets again catches a union of whole matched
pairs among the selected triples, hence an even number.

We impose one more restriction. Let $y$ be the unique
direct neighbor of $t$. If there is a mark $v$ in three
selected triples, it is unique. Two such marks would require
at least two common edges in the selected forest. Avoid
choosing two triples that both contain $y$ and neither
contain $v$, in the case such $v$ exists.

This still permits a suitable pair whenever $v$ exists,
except possibly if all three nonroot triples share $y$
and none contains $v$. In this last case $y$ has no free
incidence to meet $v$, so we **waive** the restriction.
Indeed the extra rule excludes at most one pair otherwise.
Among three distinct pairwise intersecting triples the
previous proof excludes at most one pair. If a disjoint
pair exists we can simply use it. With a repeated triple
and a distinct third triple, any extra exclusion on choosing
one of each would force all three copies to share $y$ and
avoid $v$, where the rule was waived.

Take a suitable pair satisfying this convention as blue. We need
$$
                          W+r+z-\mu\ge4.
$$
Recall $z-\mu\ge-1$, with equality only when both blue
triples project to the same two parts. In that case they
are both caught. If there is just one part $A$ catching
them and their other common part is a singleton, then
they share its mark. In particular $d_H(A)=6$ with no
other nonroot catch and only whole matched pairs caught
is forbidden by suitability.

For $W=0$ we have $r=2,z=2,\mu=0$. If $r=0$, all four
selected triples are caught and $W\ge3$. In fact $W=3$
would require a single nonsingleton part $A$ catching
all four, with $d_H(A)=6$. Adding $t$ gives boundary three,
impossible even for singleton complement. When $W=4$ a
failure would need both blue triples caught as well. Six
catches at weight four again require a single part of
boundary six catching all selected triples, equally
impossible. Larger weights suffice.

If at least one whole matched pair has all its endpoints
in a part, we can now suppose $r=1$. We have $W\ge2$.
At weight two that pair uses up the whole catch allowance
of the sole nonsingleton part. Thus $z=2,\mu\le1$.
At weight three failure requires both blue triples caught.
Four catches again require just one nonsingleton part of
boundary six, catching the two blue triples and that matched
pair. The parallel projection needed for failure contradicts
suitability. This settles this case.

Suppose $r=2$. At weight one there is a single nonsingleton
part catching nothing, so $z=2,\mu\le1$. At weight two the
only possible failure again has both blues caught by one
part of boundary six, catching no other triple. Their
parallel projection contradicts suitability.

## Both mandatory links project to the same pair

It remains to have $r=1$ with neither matched pair contained
in one part, and $W\le3$. Since each offers a crossing link
but they cannot give an independent pair, both offer just the
same unordered pair of parts $A,B$ apart from possible loops.
Consequently all endpoints of the four selected triples are
in $A\cup B$, since each set of choices is a complete product.

First suppose $B=\{v\}$ is a singleton. Write $j$ for
the number of selected triples caught by $A$. The others
meet $v$, so $j\ge1$ by the cut of $t,v$. Thus $w(A)\ge2$
and no other part can catch any triple. Let $l$ count
nonroot triples caught by $A$. Failure at weight two
requires $l\ge1$ since otherwise $z=2,\mu\le1$.
Failure at weight three requires the two blue triples
projecting onto the same two parts, so $l\ge2$.

In the cut of $A\cup\{t,v\}$ each selected triple saves
two if caught and three otherwise. Hence its cost is at most
$$
  d_H(A)+5+4-12+j=1+2w(A)-l\le5.
$$
There can be at most one outside vertex. If there is none,
all three nonroot triples are caught. Then $W=3,j=1$ by
the weight formula, leaving only one incidence at $v$
outside the selected triples. Both blue triples cannot
project to $A,B$.

Let $x$ be the single outside vertex. Exactly $3-l$ nonroot
triples meet both $v,x$, since they are the ones not caught
by $A$. Write $p$ for the number of direct $vx$ edges and
$d$ for the number of direct $tx$ edges. There is no direct
$tv$ since $v$ lies in at least two selected triples, one
from each mandatory pair. Compute the cut of $A$ from
its complement $\{t,v,x\}$. This gives
$$
  4+2w(A)-j-l=d_H(A)=13-(4-j)-2p-2d-(3-l),
$$
so $p+d=1+j+l-w(A)$. At weight two this gives
$p+d\ge1$. But also $j+l\le2$, so $j=l=1$ and
two nonroot triples meet $v$ despite its three selected
incidences, impossible.

At weight three $j+l\le4$ and $l\ge2$. If $j=2$ then
$l=2$, giving $p+d=2$ despite a triple containing $v,x$,
impossible. Thus $j=1$ and both blue triples must contain
$x$ rather than $v$ since $v$ has only one spare incidence.
If $l=2$ then $p=0,d=1$ by the remaining triple through
$v,x$. If $l=3$ then $p=d=1$. In both cases $x$ is the
direct neighbor $y$ above and meets $v$ in an edge or a
triple, so the extra restriction was in force. It excludes
exactly this choice of blue pair.

Finally let both $A,B$ be nonsingletons. For $W=2$ these
are the only nonsingletons, each of boundary six and
catching nothing. Hence $z=2$ and $\mu\le2$. Failure
requires $\mu=2$. The two images must then both comprise
$A,B$ and the same singleton, since the triples share at
most one mark. But
$$
           d_H(A\cup B\cup\{t\})\le 6+6+5-12-2=3,
$$
by counting the four selected triples and the two blue
triples. This is impossible. At $W=3$ failure needs both
blue triples caught by one of $A,B$, say $A$, with no
other catches. Then $A,B$ both have boundary six. If
the common second part of the projected blue triples
is a singleton, suitability excludes the situation.
Otherwise it is $B$. The third nonroot triple meets
three parts since there are no other catches, so there
is at least one vertex outside $A\cup B\cup\{t\}$.
The same cut estimate again gives at most three.
This exhausts the partitions and proves the claim.
