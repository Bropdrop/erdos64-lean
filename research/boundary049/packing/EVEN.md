# Many even edge sets still leave a connectivity problem

This observation compares the result here with Michael Devine's
[*The Cycle-Space Relaxation of the Erdős–Gyárfás Conjecture*](https://zenodo.org/records/25075222/files/cycle-space.pdf),
10 December 2026. His weight argument gives a dyadic even
edge set for minimum degree at least three. We use its binary
digit calculation inside the disjoint four-edge shores.

Work on the carrier of the [packing theorem](README.md), with
$m=|U|$ large, $b/m$ sufficiently small, and the assigned
expansion dyadic-free. Fix $a\ge20$. There is a constant $L$
such that for **each** power of two $P\in[m/8,m/4]$ there
are at least $2^{P/8}-1$ different nonempty even edge sets of
$Q[U]$ of cardinality $P$ or $2P$, each wholly internal to
a family of disjoint four-edge shores of orders in $[a,L]$.
Such a power always exists, and the shore family can be fixed
before choosing $P$.

Indeed choose the family covering at least $9m/10$ sites.
For the specified $P$ take a prefix of these shores of total
order $s$ first reaching $5P/2$, so $s<3P$ once $P>2L$.
A shore of order $u$ has $(3u-4)/2$ internal edges and
cycle-space dimension $u/2-1$ by connectivity. The direct
sum of the cycle spaces has dimension
$$
             D\ge (1/2-1/a)s\ge9P/8.
$$
Its words have weight at most $s$, since an even edge set in
a subcubic graph consists of vertex-disjoint cycles.

For completeness, in basis coordinates over $\mathbb F_2$,
each edge indicator is a linear form. For $P=2^k$ the
indicator of weight divisible by $P$ is
$$
                \prod_{i=0}^{k-1}(1+e_{2^i}),
$$
where $e_j$ is the elementary symmetric polynomial of degree
$j$ on those edge indicators. At weight $w$ its value is
$\binom wj$ modulo two. At $j=2^i$ this is bit $i$ of $w$
by expanding $(1+x)^w$ in characteristic two. The product
has degree at most $P-1$ and is one at zero.

A nonzero multilinear Boolean function of degree at most $d$
on $D$ variables has support at least $2^{D-d}$. Reduce
squares first. For a nonconstant function take a variable
on which it depends. The sum of its restrictions at zero and
one has degree at most $d-1$ and is nonzero. Each point of
its support contributes at least one to the original support,
so induction gives the bound, with constants immediate.
Thus the product is one on at least $2^{D-P+1}$ words.
Omit zero. Since $s<3P$, the other weights are $P$ or $2P$,
giving the claim.

These words already need at least $P/L$ components. In fact
**every** even edge set in $Q[U]$ of size at least $m/8$
has linearly many components, even without localization.
Break one edge per cycle to obtain disjoint paths on all
used sites and apply [the local path bound](../../boundary048/local/CORES.md).
So counting such witnesses alone cannot ensure a single
cycle. The edge counts in this observation are on the
carrier. No equality of lengths across substitutions is used.
