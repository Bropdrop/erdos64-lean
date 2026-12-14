# Bounding the total number of exceptions

Use the notation $B,n,c_i,e_i,m(i,j)$ of the
[theorem](README.md) and [interval lemma](COSTS.md). Assume
the arm gcds satisfy the hypothesis and that there is no
dyadic cycle. Call a gap defective when $e_i$ is a power of
two, allowing one. Every other gap has $e_i=p$ for an odd
prime $p$ as in the hypothesis, both adjacent arm gcds equal
to $p$ and the three rail lengths congruent modulo $p$.

We will frequently move the right endpoint to fit a large
power $P$. Given a fixed start and a later position where
$m$ is below $P-C-6B$, stop at the first still later endpoint
where $m\ge P-C-6B$. There $m\le P-C$, by the step bound,
so for sufficiently large $P$ the interval lemma applies
provided its control and residue hypotheses hold. Indeed
$h\ge(P-C-10B)/(2B)$ and $P-m\le C+6B$. For several starts
in a bounded prefix use a larger fixed backoff in place of
$6B$ to accommodate their bounded differences in $m$. This
places $P$ simultaneously inside (3) for all of them.

## Long runs of power-of-two arm gcds are impossible

First there is a uniform bound depending only on $B$ for
the length of a segment on which every $c_i$ is a power of
two. Otherwise, by taking a subsequence on successively
longer prefixes over the finite alphabet of lengths, obtain
an infinite one-sided such diagram without a dyadic cycle.
Any forbidden finite cycle would already occur in a finite
prefix.

Let $v$ be the smallest power of two occurring infinitely
often among the $c_i$ and discard a finite prefix so that
$v$ divides every $c_i$ left. Use $q=2v$. At infinitely
many positions $u$ we have $c_u=v$, hence $e_u\mid v$.
Pass to an infinitely recurring value $e$ of $e_u$, giving
arbitrarily many disjoint controls with $2e\mid q$. Fix a straight state $x$, put
$z_i=\sum_{u<i}D_u^x$ in this tail and color each endpoint
$i$ by $(z_i,A_i^x)$ modulo $q$.

Keep one early representative for each color occurring
infinitely often. Every sufficiently late endpoint has a
represented color. For $P$ a sufficiently large power of
two take a late endpoint with $P$ in (3) simultaneously
for all these representatives, by the bounded-prefix
observation above. This endpoint $j$ and its representative
$i$ give straight length $z_j-z_i+A_i^x+A_j^x$ divisible by
$q$, since $2A_i^x$ is divisible by $q$. The reference
argument applies because every arm is divisible by $v$.
The interval contains enough controls of value $e$, and
$P$ is divisible by $q$. This contradicts the interval
lemma, proving the bound.

## A bounded number of defective gaps

Suppose instead that the number of defective gaps is
unbounded in a sequence of diagrams. Then $n\to\infty$.
Divide the gaps into $100B$ consecutive parts of as equal
size as possible. One part contains an unbounded number
of defective gaps along a subsequence. Reverse the order if
necessary so that at least $(n-1)/3$ more gaps are available
after this part. Discard four gaps at each end of the part
when selecting controls.

We can select arbitrarily many disjoint controls of one
defective value $e$, by the bounded number of values and
the fixed control size. We can also select arbitrarily many
of an odd value $e'$ in the same part. Indeed a column with
odd $c_i$ occurs in every sufficiently long segment by the
preceding bound, and its following gap has odd $e_i$.
The two families can be chosen mutually disjoint to any
fixed required size, by choosing the first family of that
size before the second. If $e=e'=1$ just one family is
needed. In all cases the gcd of the specified $2e,2e'$ is
two.

Start at the beginning of the part and move the ending
column beyond the part. At its end the minimum is at most
$2B\lceil(n-1)/(100B)\rceil+4B$, below $n/10$ for large
$n$. At the last available endpoint the minimum is at
least $2(n-1)/3$. Choose a power of two in $[n/4,n/2]$.
The endpoint placement and the interval lemma with $q=2$
now give this power, since the required controls are already
in the part. This contradiction proves the asserted uniform
bound on the defective count.

## Congruence becomes divisibility

Removing the defective gaps leaves a bounded number of runs.
In each nonsingleton run there is one common prime $p$ with
all $c_i=e_u=p$ for its columns and gaps. The rail lengths
agree modulo $p$ at each gap. Use the prefix colors $r_i$
modulo $p$ from the end of [the interval lemma](COSTS.md).
For $q=2p$ every sufficiently long interval has enough
controls automatically. Thus for every large $P=2^k$ in
(3) we must avoid the equality
$$
                        r_j-r_i=2^{k-1}\pmod p .                \tag{4}
$$
We prove that a sufficiently long run must have **constant**
prefix color.

First choose a threshold $L$ such that any constant-color
stretch of $L$ columns cannot have a differently colored
immediate neighbor. If that neighbor is on the left use it
as the start. Choose a large power $P$ for which $P/2$ has
residue equal to the nonzero difference to the constant
color. Such powers exist arbitrarily far out since $2$
generates the nonzero residues. For each possible nonzero
difference fix one large enough for the endpoint placement,
then choose $L$ larger than all the required spans. An
endpoint in the constant stretch gives the forbidden (4).
For a neighbor on the right reverse the run, changing the
prefix convention accordingly. A constant stretch still
has constant color. There are finitely many choices of $p$
for fixed $B$.

If nonconstant runs of unbounded order exist, they therefore
contain no constant stretch of length $L$. Fix $p$ on a
subsequence. Among their subintervals of unbounded order
take a family with the fewest distinct colors, passing to a
subsequence so the palette is fixed. In the first $L$ places
of each there are two different colors, say $a,b$, also
fixed along a subsequence. Choose a start of color $a$ there.
Take $P=2^k$ tending to infinity but smaller than the
subinterval order, with $P/2\equiv b-a\bmod p$. This is
possible since the corresponding powers are periodic in
the exponent.

There is a whole interval of ending positions of unbounded
order for which $P$ lies in (3). For detail, take a fixed
$\delta>0$ smaller than $\min(1/10,\eta/(20B))$. Stop at
the first endpoint with minimum at least $(1-\delta)P$.
Take as the other end the position immediately after the
last earlier endpoint with minimum below $(1-2\delta)P$.
Both exist within the subinterval by the initial bounded
cost and the lower bound on $m$. There are at least
$\delta P/(6B)-1$ steps. Throughout, $h\ge P/(4B)$ for
large $P$, and
$$
                 C \le \delta P-6B \le P-m \le 2\delta P
                    \le \eta h .
$$
None of those ending columns can have color $b$, by (4).
This contradicts the minimum palette size. Thus every
sufficiently long run is constant in prefix color, so all
its individual rail lengths are divisible by $p$.

## One prime for the whole diagram

We now have a bounded number of runs, each either bounded
in order or having all its lengths divisible by its prime.
If the claimed global bound on exceptions failed, choose
a sequence in which even the best single prime has unbounded
exception count tending to infinity. Fix the number and types
of runs along a subsequence, making each order bounded or
tending to infinity. At least two unbounded runs must have
different primes. Choose consecutive unbounded runs with
different primes, so everything between them has bounded
order.

Use $R$ disjoint controls from the end of the first unbounded
run and $R$ from the beginning of the second. Their respective
values $e,e'$ are different odd primes and the gcd of $2e,2e'$
is two. Their entire span is bounded, while the second run
has unbounded remaining length. Starting just before the
controls and proceeding beyond them, the endpoint placement
for $q=2$ gives a dyadic cycle. This contradiction proves
the global bound. If there are no eligible primes within
the length bound, the initial power-of-two case already
bounds the diagram order.
