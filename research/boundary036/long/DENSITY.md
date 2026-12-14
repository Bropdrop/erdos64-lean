# A stronger bound by looking at all shifted gaps

Under the hypotheses of the [ordered contact theorem](README.md),
including its general version, there is an absolute $c>0$ such that
$$
                      m=O(N\exp(-c\sqrt{\log N})).
$$
This improves the logarithmic cost to a factor growing faster
than any fixed power of $\log N$. The argument uses all the
forbidden differences at a common scale.

Use the same integer marks $w_0<\cdots<w_r$ and
$s\le2\sqrt N+1$. Recall that for any two marks at index
distance $h$ and difference $D$, all even lengths
$$
                         [D+2,\ D+2+h-2s]                    \tag{1}
$$
occur as simple cycles. All marks have the same parity.

## Density increment

Consider any half-open interval of dyadic integer length $L$
with integer endpoints containing $n\ge256(s+1)$ marks. Its
density is $n/L\le1$. We claim there is a subinterval with
integer endpoints and dyadic length at least $n/128$
in which the density
is at least $7/6$ times as great.

First divide the interval into four equal parts. If any
quarter has fewer than $n/8$ marks, another has at least
$7n/24$. This gives the desired increase. Otherwise let $B$
be the largest power of two at most $n/64$. Partition the
interval into $L/B$ consecutive bins of length $B$. All
quarter boundaries are bin boundaries, and $B>n/128$.

For each bin in the first quarter except the first two,
pair it to the bin shifted by $R-2B$, where $R=L/2$.
This shifted bin lies in the third quarter. Do the same
from the second quarter to the fourth, again excluding the
first two bins of the starting quarter. These are disjoint
pairs of bins. No pair can have both bins occupied. Indeed
the difference of their marks would satisfy
$$
                     R-3B<D<R-B .
$$
A full intervening quarter gives $h\ge n/8$. Hence
$h-2s\ge3B$. Since $B\ge4$, the even length $R$ belongs
to (1), a contradiction.

There are $L/(2B)-4$ paired bins on the left, so at most
$L/(2B)+4$ occupied bins overall. As $B\le L/64$, their
combined length is at most $9L/16$. Some bin has density
at least $(16/9)n/L$, proving the claim.

## Iteration

Translate the marks to start at zero. Start with the least
dyadic length $L_0>N$, so $L_0\le2N$, and let $n_0=r+1$.
Write $\rho=L_0/n_0$. Each increment increases density by
a factor of at least $7/6$. Thus there are at most
$\log_{7/6}\rho$ increments until the count falls below
$256(s+1)$. At each step the density was at least $1/\rho$.
The new length was at least $n/128$, so the mark count falls
by at most a factor $128\rho$. Consequently
$$
              n_0\le 256(s+1)(128\rho)^{\log_{7/6}\rho}.
$$
If $n_0<N^{3/4}$ the theorem follows immediately from
$m+1\le2n_0$. Otherwise, since $s+1=O(\sqrt N)$, taking
logarithms yields $\log N=O((1+\log\rho)^2)$ and hence
$\rho\ge\exp(c\sqrt{\log N})$ for a positive absolute $c$
and large $N$. Using $n_0=L_0/\rho$ gives the bound.

No monotone subsequence of this size is forced just by
the number of unordered contacts. The need for compatible
order and simultaneous exchanges remains.

## Sharpness on three intervals of one path

The exponential loss on the square-root logarithmic scale
is sharp up to constants even with $A,B,C$ disjoint intervals
of one Hamiltonian path. The examples contain vertices of
degree two and satisfy the degree bound $2\le\deg v\le3$.

Take $k\ge6$, $b=2^k$. Order all numbers with $k$ base-$b$
digits from $0,3,6,\ldots,3\lfloor b/12\rfloor$, allowing
leading zeroes, and multiply by $b$ to give
$0=w_0<\cdots<w_m$. There are $u=1+\lfloor b/12\rfloor$
digit choices, with $b/12\le u\le b/10$. If two numbers
first differ at digit $i$ counting places from zero and
comparing most significant first, their positive difference
has the form
$$
           D=b^{i+1}(3q+e),\qquad q\ge1,\quad |e|<1/3 .
$$
Indeed the lower digits contribute at most $b/(4(b-1))$
in these units. As positive multiples of three are at least
one away from every integral power of two, $D$ is at least
$2b^{i+1}/3$ away from every power of two, including those
below $b^{i+1}$. Their index gap $h$ is less than $u^{i+1}$
by the common higher digits. Thus
$$
            13(h+1)\le13(b/10)^{i+1}<4b^{i+1}/3 .
$$
Doubling the distance bound shows that
$[2D,2D+13(h+1)]$ misses every power of two.

Construct $m+1$ disjoint pieces indexed by $0,\ldots,m$.

* In piece $j<m$ take a six-vertex segment of $A$ starting
  at $a_j$, a five-vertex segment $B_j$ of $B$ and a vertex
  $c_j$ of $C$. Add $a_jc_j$. Counting positions from zero,
  add edges from positions one, three and five of the
  $A$ segment to positions zero, two and four of $B_j$,
  respectively.
* Piece $m$ consists of $a_m,c_m$ and the endpoint of $B$,
  with edges from $a_m$ to each of the other two vertices.
* In piece zero join the start of $B_0$ to $c_0$ by a
  two-edge path with a fresh internal vertex.
* Form $A,B,C$ by joining their respective segments in
  successive pieces. In each case use a path of length
  $w_{j+1}-w_j$ from the last vertex in piece $j$ to the
  first vertex in piece $j+1$, with all interiors fresh.
  A single vertex counts as both first and last.

These are all the edges. A Hamiltonian path follows $A$
forward, takes the final edge to $B$, follows $B$ backward,
uses the new two-edge path and follows $C$ forward. The
indicated contacts and three edges per $B_j$ are chords.

Inside one piece a cycle confined to the $A,B$ segments
and the three joining edges uses two of those edges by
parity, giving length six or ten. The last piece is a tree.
The only additional cycles within a piece use the three-edge
route from $a_0$ through $c_0$ to the start of $B_0$. They
are odd because these endpoints have the same color in the
bipartite graph on the two segments with their three joining
edges. In that coloring give both segments alternating colors
starting with the same color.

Now let a simple cycle visit pieces from index $p$ to index
$r>p$, taking these indices extreme. Every intervening gap
has a three-edge cut, one edge on each of the three joining
paths. The cycle must cross it, and does so evenly, hence
exactly twice. The paths have private degree-two interiors,
so the cycle uses two full paths per gap. Its contribution
between pieces is exactly $2D$ for $D=w_r-w_p$. Within
pieces there are at most $13(h+1)$ further edges, since
each piece has at most 13 vertices and $h=r-p$. The
displayed exclusion gives the desired absence of dyadic
cycles.

The order is $N=3w_m+9m+4=\Theta(b^{k+1})$, while
$m+1=u^k\ge(b/12)^k$. Hence $m\ge N\exp(-C\sqrt{\log N})$
for an absolute $C$ and large $k$.
