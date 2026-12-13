# A limit on local descent and doubling

Here is an obstruction to several possible **sufficient** conditions
for the desired structural step. The construction uses only counting.

**Theorem.** Fix a power of two $M\ge1$, an integer $R\ge6M$ and
a power of two $P>R$. Also fix any positive integer $L$.
There exists $\delta(L)>0$ such that for all sufficiently large
even $n$ there is a simple cubic graph on $n$ vertices with
the following properties.

* It is 3-edge-connected. No nonempty subgraph of smaller order has
  $D\le2$, where $D$ is total degree deficit from three.
* There is no subdivision of any nonempty simple graph of
  deficit at most two in which every edge has length two.
* Even allowing different replacement lengths in $[1,L]$, every
  subdivision of a nonempty simple graph $Q$ with $D(Q)\le2$
  requires more than $\delta(L)n$ branch vertices.
* There is exactly one simple cycle $C$ of length at most $R$.
  Its length is $3M$.
* The graph has a simple cycle of length $P$.

Thus $C$ is the longest cycle of least odd part **among cycles up to
any fixed cutoff** between $3M$ and $R$. No proper arc of $C$ has
a shortening by a replacement path with interior outside $C$ and
edges outside $C$. Indeed replacing it gives another simple cycle.
The only possible collapse, to length two, would require reusing
the complementary single edge. Likewise no such replacement can have
positive increment at most $3M$, since it would give another cycle
of length at most $6M$. In particular there are no increments in
the [mixed test](../../boundary011/DETOURS.md) with odd part one
or three and dyadic weight at most $M$.

These graphs **contain** dyadic cycles. This rules out forcing local
detours or a reduction of common length one or two by cubicity,
edge connectivity and avoidance up to a bounded length alone. It
does not address a cycle chosen by global minimization of odd part,
nor large subdivisions of common length at least four.

## The pairing space

At each of $n$ labeled vertices give three distinct half-edges.
Choose a uniform perfect matching of the $3n$ half-edges. This
gives a multigraph and no conditioning is needed in the
first-moment estimates below. A fixed set of $j$ disjoint matched
pairs occurs with probability
$$
            \frac{(3n-2j-1)!!}{(3n-1)!!}
              =\prod_{i=0}^{j-1}(3n-2i-1)^{-1}.
$$

## Almost surely there is no doubled graph

Here and below asymptotic probability is along even orders tending
to infinity. A possible graph $Q$ for doubling has maximum degree
at most three and $k\ge4$ vertices since at most three vertices
would have total deficit at least three. Put $e=D(Q)\le2$ and
$p=3k-e$. The number $p$ is even. The branch vertices use $p$
half-edges in total, all paired to the $p/2$ different middle
vertices. Necessarily $k+p/2\le n$. A union bound on all choices
at these parameters gives
$$
   B_{k,e}=\binom nk\binom{3k}e\binom{n-k}{p/2}
               3^{p/2}p!\,\frac{(3n-2p-1)!!}{(3n-1)!!}.       \tag{1}
$$
The first two factors choose the branch vertices and their unused
half-edges. Choose the middle vertices disjointly, choose two
half-edges at each of them, then biject the $p$ branch half-edges
to the chosen middle half-edges. The count permits repeated pairs
of branch vertices and other extraneous patterns, as is valid for
an upper bound.

All logarithms in this proof are natural. With
$s=p/(3n)\in(0,2/5]$, factorial expansion gives uniformly
$$
 \log B_{k,e} = n f(s)+O(\log n),
 \quad
 f(s)=\tfrac12s\log s -(1-5s/2)\log(1-5s/2)
      +\tfrac32s\log 2+\tfrac32(1-2s)\log(1-2s).              \tag{2}
$$
Use $0\log0=0$. For clarity, combine the vertex choices into
$n!/(k!(p/2)!(n-k-p/2)!)$. Use
$\log(j!)=j\log j-j+O(\log n)$ and
$\log((j-1)!!)=\tfrac j2(\log j-1)+O(\log n)$ for positive
even $j\le3n$. Replacing $k$ by $sn$ in the leading terms
changes them by $O(\log n)$ since $k-sn=e/3$. The other
binomial factor contributes at most $O(\log n)$.

In fact $f(s)\le-cs$ throughout this interval for an absolute
$c>0$. To see this, differentiate in the interior.
$$
 s f'(s)-f(s)=\log(1-5s/2)-\tfrac32\log(1-2s).
$$
Its sign is that of
$(1-5s/2)^2-(1-2s)^3=s(1-23s/4+8s^2)$.
Only the smaller root $\alpha=(23-\sqrt{17})/64$ of the quadratic
is in the interval. Thus $f(s)/s$ is maximized there and the
maximum is $f'(\alpha)$. Writing $t=s/(1-2s)$ gives
$$
                2 f'(s)=\log\big(8t(1-t/2)^5\big).
$$
At $s=\alpha>2/7$ we have $t>2/3$. The expression inside this
logarithm decreases from $t=2/3$ to $t=2$, and at $2/3$ it is
$512/729<1$. This proves the claimed strict bound, including the
endpoint by continuity.

By (2), summing (1) for $k\ge K\log n$ gives $o(1)$ if the
fixed constant $K$ is sufficiently large. For $4\le k<K\log n$
use the pairing product bound $(2n)^{-p}$ for sufficiently large
$n$. Bounding the remaining factors directly gives
$$
       B_{k,e}\le n^{-(k-e)/2}(Ck)^{4k}
                 \le n^{-k/8}
$$
for some absolute $C$ and large enough $n$ depending on $K$.
Here $k-e\ge k/2$. Summing also this range over the at most
three choices of $e$ gives $o(1)$.

## Excluding small edge cuts

We need only exclude cuts of size at most two whose smaller
vertex side has size $4\le k\le n/2$. Smaller sides cannot
give such cuts in a simple cubic graph. At cut size $e\le2$,
again put $p=3k-e$ even. Choose a side, mark the $e$ half-edges
on it that leave, then require all its other half-edges to pair
among themselves. An upper bound is
$$
     \binom nk\binom{3k}e
        \frac{(p-1)!!(3n-p-1)!!}{(3n-1)!!}.
$$
At $s=k/n$ its logarithm is
$\tfrac n2(s\log s+(1-s)\log(1-s))+O(\log n)$ by the same
factorial estimates. The main term is at most $-k(\log2)/2$.
The range $k\ge K\log n$ therefore contributes $o(1)$ for
large fixed $K$. For $4\le k<K\log n$, bound $(p-1)!!$ by
$p^{p/2}$ and the remaining ratio by $(2n)^{-p/2}$ to obtain
the same small-order estimate $n^{-(k-e)/2}(Ck)^{4k}$.
These cut events have total probability $o(1)$.

On simplicity and exclusion of these cuts every nonempty proper
vertex subset has at least three outgoing edges, hence deficit
at least three even before omitting any internal edges. A proper
spanning subgraph obtained by deleting just one edge, however,
has deficit **two**. Thus the order reduction excluded here is
to a graph of strictly smaller order.

## Longer subdivisions on few branch vertices

For each fixed $\varepsilon>0$ there is a constant
$\gamma>0$ such that with probability tending to one, every
nonempty set of $j\le\gamma n$ vertices has fewer than
$(1+\varepsilon)j$ internal edges. To see this, take
$t=\lceil(1+\varepsilon)j\rceil$. For $2t>3j$ no such
failure is possible. Otherwise choose the vertices and
$2t$ of their half-edges to pair internally. For $j\le n/3$
the union bound is at most
$$
 \binom nj\binom{3j}{2t}(2t-1)!!\,(2n)^{-t}
    \le (\mathrm e n/j)^j 2^{3j}(3j/(2n))^t
    \le \left(C(j/n)^\varepsilon\right)^j
$$
for an absolute $C$, using $t\le3j/2$. Choose $\gamma\le1/3$
so $C\gamma^\varepsilon<1/2$. Summing for $j\le\sqrt n$
gives $o(1)$ by the geometric bound with ratio
$Cn^{-\varepsilon/2}$, and the larger terms sum to $o(1)$
by the geometric tail with ratio $1/2$.

For a possible $Q$ as in the theorem, put $k=|V(Q)|\ge4$ and
$e=|E(Q)|$. Then $e-k\ge k/2-1\ge k/4$, and $e\le3k/2$
by cubicity of the host. Subdivision preserves edges minus
vertices. With path lengths at most $L$ there are at most
$Ak$ vertices where $A=1+3(L-1)/2$. Thus the image has at
least $1+1/(4A)$ edges per vertex. Apply the preceding result
with $\varepsilon=1/(4A)$ and take $\delta(L)=\gamma/A$.

## Prescribing the cycles

For completeness count cycles of lengths in the fixed set
$\mathcal L=\{1,2,\ldots,R\}\cup\{P\}$. Count loops at length one,
pairs of parallel edges at length two and unoriented simple
cycles otherwise, always specifying the half-edges used.
Write $X_j$ for the counts. For fixed nonnegative integers $r_j$
the expectation of $\prod_{j\in\mathcal L}(X_j)_{r_j}$, with falling
factorials, tends to
$$
                      \prod_{j\in\mathcal L}\lambda_j^{r_j},
             \qquad   \lambda_j=2^j/(2j).
$$
Indeed with $b=\sum j r_j$, vertex-disjoint ordered lists of
cycles give
$$
         \frac{(n)_b\,6^b}{\prod_j (2j)^{r_j}}
                 \frac{(3n-2b-1)!!}{(3n-1)!!}.
$$
There are six ordered choices of half-edges per visited vertex,
and $2j$ choices of starting point and direction for each
cycle, also for a loop or a pair of parallel edges. Intersecting
lists contribute $O(1/n)$ since every compatible union with
a component containing two distinct cycles has more edges
than vertices in total. For each fixed union shape with $a$
vertices and $d$ edges the contribution is $O(n^{a-d})$,
and only finitely many shapes occur.

To obtain exactly one cycle of length $3M$, one of length $P$
and none of the other lengths in $\mathcal L$, first distinguish the two
required cycles and apply inclusion-exclusion to all additional
cycles. At truncation order $j$ the unsigned term has limit
$$
    \lambda_{3M}\lambda_P\,\frac{(\sum_{i\in\mathcal L}\lambda_i)^j}{j!}
$$
by the factorial-moment calculation. The even and odd truncations
bound the probability from either side. Their limits converge to
the same strictly positive number
$\lambda_{3M}\lambda_P\exp(-\sum_{i\in\mathcal L}\lambda_i)$.
This event enforces simplicity. Discarding the three events of
probability $o(1)$ established above leaves positive probability
for all large even $n$, which proves existence.
