# The exact chord coverage bound

Use the [chord-only setup and crossing construction](CROSSING.md).
In particular $C$ has length $mM$, where $m\ge3$ is the least
odd part of any simple cycle length in the graph. The family
consists of arcs with a chord and length $w+1$ for $w$ a power
of two at least four, and $U$ is the union of their vertex sets.
For $M=2^s$ with $s\ge3$ we prove
$$
                  |U|\le2M+2s-12.                               \tag{1}
$$
Examples below reach $2M+2s-12$ at every such scale.

Recall that the retained components have independent weights $A_i$
with $A=\sum_i A_i\le M-4$. Exceptional components are those
covering more than $2A_i$ vertices. They cover at most $2A_i+2$
each. Let $J$ count shared junctions as in
[the gap formula](CROSSING.md#gaps-and-the-degree-condition).
In each exceptional component start from an end where the first
two arcs overlap in a single edge. Their weights $a\le 2c$ allow
the crossing described there. Either alternating set attains
$A_i$. Choosing the even indices provides that crossing option.
No set of simultaneous modifications may give total saving $M$.

## Refinement to a logarithmic error

Use half-units and put $T=M/2$, $g=(M-A)/2\ge2$,
so the baseline saving is $T-g$. Each exceptional
component has an additional flexible choice. Put $p=a/2$ for
its first chord, so its crossing permits a change $+(p-1)$.
Using the **odd** alternating set instead and omitting its
first chord permits a change $-p$, since either alternating
set has the same total weight. Two components with the same
$p$ therefore permit a combined change $-1$. There are $l=s-2$
possible powers $p$, as $2\le p\le M/4$.

**Claim.** The number $N$ of exceptional components is at most
$2g+l-4$. Consequently
$$
       |U|\le 2A+2N-J \le 2M+2s-12-J .                         \tag{2}
$$
Here $J=0$ for an empty family. Suppose $N\ge 2g+l-3$.
For each possible power $p$ write $n_p$ for its multiplicity
and put $E=\sum_p\lfloor n_p/2\rfloor$, counting disjoint
equal pairs. Put $o=|\{p:n_p\text{ is odd}\}|$, so
$N=2E+o$. Since $o\le l$, we have $E\ge g-1$. Furthermore
$$
            \sum_p p n_p\le T-g\le T-2=\sum_p p ,
$$
by using the odd alternating sets in the exceptional components.
Since $E\ge1$, some power must therefore be absent.
In case $E=g-1$ we have $o\ge l-1$, so **all positive
multiplicities are odd**. We will use the fact that removing one
component of odd multiplicity leaves the count of equal pairs
unchanged.

Call a component small if $p\le g$, and large otherwise, within
the exceptional components. If the small positive changes have
sum at least $g$, use them in nonincreasing order until the sum
first reaches or exceeds $g$. Let $k$ be the number used, $d$
the last positive change and $e$ the overshoot. Since $d\le g-1$,
we have $k\ge2$. The earlier $k-1$ changes total at least
$d+k-2$ and at most $g-1$, whence $k\le g+1-d$.
If $e=0$ we are done. Otherwise $d>1$ and $e\le d-1$,
so $k+e\le g$. Using the $k$ components consumes at most $k$
equal pairs. Thus when $k+e<g$ there are still at least $e$
pairs, which subtract the desired overshoot. If $k+e=g$, all
the bounds above are equalities. Since $d>1$, the first $k-1$
changes, each at least $d$, can total $d+k-2$ only for $k=2$.
The two changes are then equal and have consumed just one
pair. Again $E-1\ge g-2=e$ pairs are available.

Otherwise the number $k$ of small components is at most $g-1$.
Take the least large $p$, denoted $P$, and use its crossing.
Let $r$ be the largest power of two dividing $g$. We next
arrange a loss of $r-1$ half-units, before a final adjustment
with smaller coins. After reserving the crossing, at least
$g-1$ equal pairs remain. Indeed if $E=g-1$ then the chosen
power had odd multiplicity, and otherwise $E\ge g$. At most
$\lfloor k/2\rfloor$ pairs are small.

* If $g$ is not a power of two, $r\le g/2$. There are at least
  $g-1-\lfloor k/2\rfloor\ge\lfloor g/2\rfloor$ large pairs.
  Use $r-1$ of them for this loss. Put $b=0$.
* If $g$ is a power of two and any small component has $p=g$,
  it is the only small one since the sum of small gains is
  below $g$. All remaining pairs are large.
  Use $g-1$ of them and put $b=0$.
* In the remaining case $r=g$ and every small $p$ is at most
  $g/2$. Select small components with sum $b$ of their $p$'s
  in $[k/2,g-1]$. If $k=0$ take the empty set. Otherwise add
  terms until reaching $k/2$. The total is sufficient, and
  the sum stays strictly below $k/2+g/2<g$. Omit their first
  chords in the odd alternating sets, losing $b$. Use $g-1-b$
  equal pairs of large components, possible since
  $g-1-\lfloor k/2\rfloor\ge g-1-b$.

The net change is now $P-r$. The remaining overshoot
$P-g-r$ is nonnegative because $P>g$ and $r$ divides both.
To remove it consider the individual half-weights of the
baseline independent sets, using the odd alternating sets
where a first chord is omitted. These coins are powers of two
with sum $T-g$. The modifications at large components use only
coins at least $P$ in the following sense. A crossing replaces
the second chord, of half-weight $c\ge p\ge P$, leaving every
other even chord available to omit. An omission in an odd
alternating set uses only its first coin. At small components
only the coins totaling $b$ have been used.

The available coins below $P$ therefore have total congruent
to $P-g-b$ modulo $P$, with $0\le b<r$. Combine equal coins
in pairs up to denomination $P$, discarding coins of denomination
$P$. The remaining distinct powers are the binary expansion
of $P-g-b$, and each represents a disjoint set of available
coins. As $g/r$ is odd and $P/r$ even, $P-g-r$ is a multiple
of $2r$. Thus in
$$
                 P-g-b=(P-g-r)+(r-b)
$$
the two contributions have disjoint binary digits. We may omit
the coins representing $P-g-r$, reaching the forbidden net
change $g$. Omitting other chosen chords cannot interfere with
a crossing, because they lie in the disjoint remainder of its
alternating set. This proves the claim.

## Necessity of the logarithmic term

Take $m=3$ and $M=2^s$ with $s\ge3$. For every
$w=4,8,\ldots,M/2$ place a separate interval of $2w+2$ vertices
on the cycle, the intervals vertex-disjoint. This is possible
since their total is
$$
                 2(M-4)+2(s-2)=2M+2s-12\le3M.
$$
Within each interval label its vertices $0,\ldots,2w+1$
in order and join $0$ to $w+1$ and $w$ to $2w+1$. These are
the only added chords. The union of the designated arcs has
exactly the displayed size.

Each interval is a theta graph between $w$ and $w+1$ with
paths of lengths $1,w+1,w+1$. Its internal cycles have lengths
$w+2$ and $2w+2$, neither dyadic. A cycle using an edge
outside the intervals must go around the ring, since every
interval meets the rest only through its two end links.
The four possible simple routes between its ends have savings
$0,w,w,2w-2$. Their total saving over the ring is below $2M$,
so only saving exactly $M$ can give a dyadic cycle.

In half-units the baseline takes each power
$p=2,4,\ldots,M/4$ once and falls short by two. Let $S$ be
the set of powers where both chords are used and $j=|S|$.
The powers omitted elsewhere must sum to
$$
                       \sum_{p\in S}p-j-2 .
$$
Thus $j$ is even and nonzero. Write $P=\max S$. If $j\ge4$,
the other powers in $S$ total at least $2^j-2\ge j+2$.
The required sum is at least $P$ and below $2P$, so its
binary expansion would require the unavailable $P$. If $j=2$
the same applies whenever the other power is at least four.
For the remaining pair $\{2,P\}$ the required sum is $P-2$,
whose binary expansion needs the unavailable two. This rules
out all dyadic cycles. These triangle-free examples have
degree-two vertices. They establish equality in (1) for the
coverage bound alone.
