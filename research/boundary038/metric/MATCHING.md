# Counting contacts covered by vertices as well as components

The [endpoint argument](ENDPOINTS.md) below removes the
exceptional term for the longest even cycle. This preliminary
bound also treats terminal paths and unrestricted longest cycles.

Use the [settings and conventions of the union theorem](UNION.md).
This argument also permits an unrestricted longest cycle of
either parity in place of a longest even cycle. Take an interval
$I$ of $N$ positions. All spans still use the original $P$.
Call a vertex inactive if it has no short bridge. A long edge
at a position is a long chord or an edge from the position into
a long component.

We allow two kinds of coverage at positions of $I$.

* **H.** A long edge from the position to one of $h$ specified
  vertices. These vertices can lie on $P$ or inside long components.
* **Z.** Adjacency to one of $t$ specified long components.
  They may have any size and may contain specified vertices.

Let $R$ be the union of the covered positions. Let $W$ count
inactive positions outside $R$. Give priority to H whenever
both kinds are possible. In the cycle case let $q$ be the
maximum number of disjoint intervals in $I$ of length one
or two edges with both ends inactive and adjacent to the
**same** specified component, with at least one end classified
Z. Thus the other end may have a direct edge to a specified
vertex in that component. For a longest
terminal path, or an unrestricted longest cycle, put $q=0$.
In these cases such intervals cannot occur. Replacing one
through that component would lengthen the path or cycle,
since equality at distance two gives a square.

**Theorem.** For absolute constants $C,c>0$,
$$
 |R|\le Ca(W+q+a+(h+t)^2)
       +Ca^2(1+t)(1+h)^2 N^{1-c/\log a}.                    \tag{1}
$$
In particular the $q$ term vanishes if we specify **only
vertices**, even on a longest even cycle and without degree
restrictions. A vertex of $P$ can cover arbitrarily many
long chords. One cannot regard it as an exterior component
for a longest-cycle comparison.

## Two different spacing tests

Mark all specified vertices on $P$, the endpoints in the path
case and the $W$ positions. Use the opening, deleted-edge
and lengthening marks for available short bridges as in the
[local theorem](../hubs/CLASSIFY.md). This costs $O(h+W+a)$.
For an unrestricted longest cycle, no lengthening mark is
needed. Use the following additional marks.

* For each inactive H position not already marked, select
  one witnessing vertex. Two such positions two apart cannot
  use the same vertex, by a four-cycle. In a disjoint family
  of these two-edge intervals avoiding the marks, each
  unordered pair of witnessing vertices occurs at most once.
  Each interval extends by its two edges to the witnesses
  to a path of length four. Its interior is just the interval,
  avoiding the specified vertices. Two with the same ends
  would give an eight-cycle. Thus $O(h^2)$ further marks
  hit all these intervals.
* For inactive Z positions choose one witnessing component.
  Hit all pairs of different chosen components at spacing
  one or two by $O(t^2)$ marks, by the
  [two-interval switch](../hubs/CLASSIFY.md#switching-two-intervals-of-different-colors).
  On an unrestricted longest cycle one can ignore parity in
  that switch. With at most $q$ additional marks hit all
  same-component pairs in the definition of $q$, including
  pairs with just one end classified Z. Each hitting assertion uses the
  greedy first-right-endpoint rule for linear intervals.

Thus on an unmarked interval the inactive positions carry
letters H and Z with **no H two apart** and **no Z one or two
apart**. Short bridge choices with all contacts inside a
clean block avoid every specified vertex, since any specified
one off $P$ lies in a long component.

## Which moduli remain?

Use the same $b=20a$ blocks as in [the union proof](UNION.md).
In each clean block the allowable savings include zero and
are nonnegative. An available exterior component with all
attachments inside gives gcd one or two by the attachment
ring argument. Otherwise use just chords. In the inner
range $[a,19a]$ positions with no usable chord are exactly
the inactive ones. Every three consecutive inactive positions
must read HHZ or ZHH. A run of four must read ZHHZ and
five are impossible.

There is therefore a chord with an endpoint in $[9a,11a]$,
and the gcd $g$ of the savings is positive. For $g\ge3$
every chord spans at least $g+1$ edges. Start at the left
endpoint of the chosen chord and take the first subsequent
right endpoint of a chord. The active position immediately
preceding it has a chord starting there. Both positions lie
in $[8a,12a]$ and their gap $d$ is at most five. If $g\ge6$
the two chords cross, since both spans exceed $d$, so
$g\mid 2d$ by the [crossing calculation](../../boundary037/order/CLASSIFY.md#crossings-and-the-first-transition).
Consequently
$$
                     g\in\{1,2,3,4,5,6,8,10\}.
$$
For $g\ge3$ there must be an inactive H in the inner range.
Otherwise inactive positions are at least three apart, and
the first transition and modulus-four arguments of the
[local classification](../../boundary037/order/CLASSIFY.md#modulus-four)
force $g\le2$. More precisely, if $g=4$ there must be
two inactive positions at distance two. That proof uses only
the assumption of no such pair to obtain a contradiction
from chords and an eight-cycle. The pair must consist of H
and Z in some order. If $g=8$ the gap $d$ is four, so
there is a Z with two H positions at distances one and
two on the same side.

## Aligning a closure with two extra chords

Trim endpoint blocks exactly as in the union proof with
the marks above, at total cost $O(a(W+q+a+(h+t)^2))$.
Consider the surviving blocks meeting $R$. Build lists
according to $g$ and the following extra data.

* For $g=1,2$, use any one covered position per block.
  Group by its witnessing vertex or component. For a component
  keep a larger parity class of position plus leaf depth,
  using its fixed tree. For a specified vertex use the two
  edges to it as a return of length two and keep a larger
  parity class of positions. When this vertex lies on $P$,
  separate the list into the two sides of it **before** taking
  the parity classes.
* For $g=3,5,6,10$ use an inactive H as the contact.
  Group by its witness, side as above, and position modulo $g$.
  The arc and its two-edge return now total $2$ modulo $g$.
  Powers $2^j$ for $j\equiv1\bmod 4$ all have this residue.
* For $g=4,8$ use the Z position described above. Record its
  component, its position modulo $g$, the side on which the
  required H positions lie relative to Z, and the witnessing
  vertex for each H. Also record which side of each such
  witness on $P$ contains the block. Within each list keep a
  larger parity class of Z positions plus leaf depth. This
  costs at most a factor two. The two H witnesses need not
  be distinct.

There are $O((1+t)(1+h)^2)$ lists. In the last case each relevant H
witness lies outside the component of the chosen Z position.
Otherwise that H and Z are inactive contacts of one specified
component within two steps and so their interval has already
been hit by the marks for $q$. Thus the H routes below never
use the tree chosen for Z.

Take Z positions $x_i<x_j$ in one list. Their spacing
$\delta=x_j-x_i$ and tree return length $s$ have even
sum and $s\le\delta$. We can change the residue of
$\delta+s$ by using the same H role in a nearby block.
For a role at signed offset $r$ from Z, use the path
from $x_i$ along the block to $x_i+r$, through the witness
to $x_{i'}+r$ in the next block of the list, then forward
to $x_j$. Here $i'$ denotes a later list member, **not**
necessarily the next block of the full partition. This
changes length by
$$
                2+|r|-r-(x_{i'}-x_i).
$$
Alternatively, at the right end use the preceding member
$j'$ of the list. The change is
$$
                2+|r|+r-(x_j-x_{j'}).
$$
The spacings subtracted are multiples of $g$. Thus a choice
of at most one of these modifications, including the unchanged
case, gives offsets $0,2,6$ for $|r|=2$, sufficient modulo four.
For $g=8$ the extra role with $|r|=1$ also gives offset four.
We can always reach zero modulo $g$. These traversals are
simple if the witness avoids the Z return. In particular a
witness on $P$ lies outside the whole spanned portion, by
the side choice. Changes of intervals strictly between the
two inner blocks will never meet it.

## Quantitative estimate

Before taking pairs in the last case, discard as endpoints
the first and last list members and those with either adjacent
list spacing greater than $\sqrt N$. This costs $O(\sqrt N)$
per list because the gaps sum to at most $N$. Keep the
original neighbors for use in the formulas. Now thin every
list to every $(10b+6)$-th member, to leave at least $10b$
intervening clean blocks of gcd $g$ even after skipping the
ones through $i'$ or from $j'$ on the modified side.

Put $\lambda=1/(2000b)$ and $B=300b^2+10\sqrt N$.
For two retained marks suppose $\lambda\delta\ge B$.
There are at least $\delta/(4b)$ clean intervening blocks
apart from the reserved $10b$ and those skipped in a
modification. Indeed prior to skipping there are at least
$(\delta-b)/(2b)$ by trimming. The skipped part has length
at most $\sqrt N+2b$ in the original order. Reserve $10b$
blocks of gcd $g$, divide by $g$, and use the
[sumset theorem](../../boundary035/sumset/README.md).
As in [the union proof](UNION.md#the-closing-calculation-for-a-list)
this realizes every multiple of $g$ in
$[100b^2,\delta/(200b)]$ by grouping remaining blocks into
batches of $g\le10$.

For a vertex return use $s=2$ and the tree metric of a
star. For component returns use the actual tree. In all
cases $s\le\delta$, since retained blocks are far apart
for vertex returns. The possible correction has absolute
value at most $\sqrt N+6$. Therefore a power of two in
$$
                  [\delta+s-\lambda\delta,\ \delta+s-B]
$$
of the prescribed exponent class could be reached exactly
by the indicated changes. The cycles use disjoint segments
and the simple return. This contradicts dyadic exclusion.

The [relative tree estimate](../../boundary037/metric/GAPS.md#a-metric-estimate-with-a-relative-forbidden-interval)
applies directly in the cases $g=1,2,4,8$, giving
$O(N^{1-c/\log a})$ retained positions as in the union proof.
For the vertex-only cases $g=3,5,6,10$ the metric is constant
off the diagonal. Here is a direct proof with the sparser
powers. For a half-open interval of length $U\ge 1000B/\lambda$,
take the largest $R=2^j\le U/2$ with $j\equiv1\bmod 4$.
Then $R>U/32$. No pair of retained positions has difference
in $[R+2B,R+\lambda R/2]$ by the preceding exclusion with
$s=2$. Divide the interval into $k=\lceil 10^5/\lambda\rceil$
equal bins. Pair each of the first $\lfloor k/3\rfloor$
bins with the one later by the shift $\lceil(R+2B)k/U\rceil+1$. The resulting
differences lie in the forbidden interval since $2B+3U/k
\le\lambda R/2$. Each bin occurs in at most two pairs,
so at least $k/7$ bins are empty. Recurse on the other bins
until length less than $1000B/\lambda$. The number of
retained integers is $O((1000B/\lambda)^\theta N^{1-\theta})$
where $\theta=\log(7/6)/\log k$, counting at most twice the
terminal bin length in a nonempty bin. Indeed the last
length is at least $1000B/(\lambda k)>1$ for our $b$, or
we started below threshold. This is $O(N^{1-c/\log a})$
after reducing $c$, since $B=O(a^2\sqrt N)$.

Restoring thinning, lost list members and positions per block
gives (1).
