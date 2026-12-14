# Six triples and the weight of a part

Continue with the [reduced hypotheses and notation](RED.md).
Suppose there are exactly **six triples**, with arbitrarily
many marks. We prove the prescribed assertion in both cases

* all four incidences are selected, with any matching,
* two are selected and **at least one of the other two
  incidences** is a triple.

This leaves prescriptions omitting two direct edges. The
following weight identity applies to any number of triples.

## The weight formula

For a nonempty part $A$ of a partition of $V=V(H)-t$, put
$$
  w(A)=2(|A|-1)-i(A),
$$
where $i(A)$ counts hyperedges entirely in $A$. If $a(A)$
counts triples with **at least two** members in $A$, then
$$
                     2w(A)=d_H(A)-4+a(A).                     \tag{3}
$$
Indeed sum the four degrees per mark and check internal and
crossing contributions. We say such a triple is caught by
$A$. A singleton has weight zero. In a partition with at
least two parts every nonsingleton has weight at least one.
In particular a weight-one part catches at most one triple,
and if so has boundary five.

Keep the mandatory links and shortened pairs of the red and
blue construction. Allow an arbitrary subset of triples away
from $t$ to be blue. Let $k$ count all triples in $H$, $z$
the number of blue triples on three parts, $u$ the number of
unselected triples at $t$ whose other members split between
two parts, and $r_F$ the rank of the mandatory links on the
parts. Let $\mu$ count independent cycles in the incidence
graph of the crossing blue resources after projection to the
parts. This graph has one vertex per part and one per crossing
blue edge. It joins each blue edge to each of its incident
parts once. Thus $\mu=e_B+z-(q-c_B)$. Using the boundary count
in [the preceding proof](RED.md#the-only-potentially-bad-partition),
criterion (1) becomes
$$
        W+r_F+u+z-\mu\ \ge\ k/2,\qquad W=\sum_A w(A).          \tag{4}
$$
Here the triples meeting three parts, counting also $\{t\}$
as its own part, number $k-\sum_A a(A)$. The sum of weights
accounts for the other triples and the boundary excess.

## A choice avoiding all tight direct pairs

For the two assertions above $k=6$. There are at least two
triples away from $t$, and we use exactly one of them as
blue, so $\mu=0$. Call a triple $E$ away from $t$ excluded
for a matched pair of direct incidences if there is some
$A\subseteq V$ containing the two direct neighbors in the
pair, with $d_H(A)=5$, catching $E$ and no other triple.

Such an $A$ has at least two vertices of $V$ outside it.
Otherwise every triple away from $t$ is caught. For later
use write $x$ for the number of incidences of $t$ with **all**
their other endpoints in $A$, and $y$ for the number of
triples there with just one of their other endpoints in $A$.
Then
$$
                   d_H(A+t)=d_H(A)+4-2x-y .                   \tag{5}
$$
It follows that $x=2,y=0$, since $x\ge2$ and $d_H(A+t)\ge5$.
An exclusion for a given pair is therefore unique if present.
Indeed two witnesses for different excluded triples at this
same pair intersect in at least two vertices and their union
still misses $t$ and the other endpoints of the unpaired
incidences at $t$. Both cuts would have to cost five by
submodularity. The intersection catches no triple, contradicting
(3).

Choose as blue a triple away from $t$ excluded for **none**
of the matched direct pairs. There are at most two such
exclusions, and if there is even one direct pair then there
are at least four triples away from $t$.

## Checking the low weights

Consider a partition with $q\ge2$. If $W\ge3$ the test holds.
When $W=0$ all parts are singletons, so $z=1$. For the
two-incidence prescription we have $u\ge1$ and $r_F=1$.
For four incidences the rank is two. Otherwise both mandatory
links would offer just the same nonloop pair apart from loops,
so all incidences of $t$ have their other endpoints among
two vertices. The cut of those two vertices together with $t$
then costs at most four, impossible for at least five marks.
Here and below we take at least five marks by
[the small cases](../../boundary049/ports/FOUR.md).

Suppose $W=1$, with unique nonsingleton $A$ of weight one.
The case $r_F=u=0$ is impossible. Both ends of each mandatory
link including every possible choice lie in $A$, as do both
other ends of every unselected triple at $t$. No mandatory
resource has only one possible endpoint in total. Thus $x\ge3$.
The part $A$ catches at most one triple, so at least two
vertices of $V$ are outside it as above. Now (5) gives a cut
of size at most four since $d_H(A)\le6$.

Consequently failure at $W=1$ requires $r_F+u=1$ and $z=0$.
The part $A$ catches the blue triple alone and has boundary
five. It cannot contain the endpoints of a whole matched pair,
since that would either catch another triple at $t$ or give
a forbidden exclusion of our blue choice. For two selected
incidences this settles the case. Indeed if $r_F=0$ the pair
is contained, and if $u=0$ at least one unselected triple is
caught.

For four selected incidences each mandatory resource must
therefore offer a nonloop link on the parts. Rank one would
force both to offer only the same unordered nonloop pair,
allowing loops in addition. All endpoints involved lie in
those two parts. This follows because the options of each
resource are all cross-pairs between two nonempty sets. At
least one of these parts is a singleton, say $\{v\}$. All
remaining endpoints lie in $A$, or in another singleton
which would give the cut of three vertices already excluded
for $W=0$. Let $p$ count direct $tv$ edges. All incidences at
$t$ except $p$ direct edges and $y$ triples have their other
endpoints entirely in $A$, since none of the triples at $t$
can have both other ends at $v$. Thus $x=4-p-y$, and
$2p+y\le3$ by the cut of $\{t,v\}$. Formula (5) would give
$d_H(A+t)=1+2p+y\le4$, again impossible.

Finally let $W=2$. A failure needs $r_F=u=z=0$. Thus the blue
triple is caught, as are all triples incident to $t$, and
every mandatory pair has its endpoints wholly in a single
nonsingleton part. If there is just one nonsingleton $A$, we
have $x\ge3$. With four prescribed incidences $x=4$, so
$d_H(A+t)\le8-1+4-8=3$. With two prescribed incidences $A$
catches the blue triple and at least one unselected triple,
so $d_H(A+t)\le8-2+4-6=4$. This contradicts the cut condition
unless the complement is a singleton in the latter case.
But then every triple away from $t$ is caught as well as
all triples at $t$, giving $a(A)=6$ and contradicting (3)
with $w(A)=2$.

If there are two nonsingletons $A,B$, both have weight one.
Let $A$ catch the blue triple. Again it cannot house any
mandatory pair. Thus $B$ contains all mandatory pairs and
catches all unselected triples at $t$. At least three incidences
of $t$ have every other endpoint in $B$. As $d_H(B)\le6$,
(5) gives $d_H(B+t)\le4$ with at least $A$ outside, impossible.
This proves (4) in all required cases and the two assertions.

## Two omitted direct edges

Here is an exact test for **this method** on the remaining case
of six triples. The two selected incidences form one matched
pair. Let $X$ be the union of its two possible endpoint sets,
so $|X|\ge2$. Reserve any two distinct triples $E,G$ away
from $t$ as blue. For each nonempty $A\subseteq V$ set
$$
 \begin{aligned}
  f(A)&=w(A)-[X\subseteq A],\\
  g(A)&=f(A)-[|A\cap E|\ge2]-[|A\cap G|\ge2].
 \end{aligned}
$$
Here brackets give zero or one. Then (4) holds for every
partition if and only if the following two tests pass.

1. $g(A)\ge0$ for every nonempty $A$.
2. Among the $A$ with $g(A)=0$ meeting both $E$ and $G$,
   no two are disjoint.

Indeed $u=0$ and $r_F=1-\sum_A[X\subseteq A]$. Each blue
triple either hits three parts or is caught by exactly one
part. Consequently (4) is equivalent to $\sum_A g(A)\ge\mu$.
For two blue triples $\mu=\max(0,N-1)$, where $N$ counts
parts meeting both triples. This follows by counting cycles
in the union of two stars with $N$ common leaves. Removing
a star meeting just one part does not change the cycle rank.
Each singleton has $g=0$. Thus either kind of failure gives
a violating partition by taking the indicated set or sets
and all remaining singletons. Conversely, if both tests
pass, all but at most one part meeting both triples
contribute at least one to the sum, proving the inequality.

In particular triples sharing two marks cannot serve as
this blue pair. To finish the case by this criterion one
would need to find a pair passing both tests. A negative
result for all pairs would obstruct this choice of trees,
without ruling out a prescribed closed trail.
