# Short cycles and two-edge links with a few degree-two vertices

The normalized nonbacktracking argument in
[packet 005](../../boundary005/bipartite/SPECTRUM.md) uses the minimum
degree to control all transitions. For the bipartite obstruction in
[packet 006](../../boundary006/rooted/README.md), the minimum degree is
two. We reduce weights **only at the degree-two vertices** and use the
frequency of visits to those vertices to bound the change in exponential
growth. This is a written argument without a finite census or Lean claim.

**Theorem.** Let $H$ be finite, nonempty, simple, bipartite, of order $n$,
size $m$, minimum degree at least two and with $s$ vertices of degree two.
There is no upper degree bound. Suppose $m>2s$. If there is no cyclically
nonbacktracking closed walk of length $2k$, then
$$
 n > 2 + 2^k 2^{-2ks/m}.
$$
For $k=8$ and girth at least ten this applies in the absence of a C16.
In particular, a graph of girth at least ten without a C16 has the
following lower bounds.

| Maximum $s$ | Lower bound on $n$ |
|---:|---:|
| 0 | 259 |
| 1 | 251 |
| 2 | 243 |
| 3 | 235 |
| 4 | 227 |

Each bound also applies in the absence of C4, C8, C16 and the two local
configurations below, even if there is a C6. In particular, the last row
applies to the cyclic bipartite equality case with deficit four from
[packet 006](../../boundary006/rooted/README.md), where there are
exactly four terminals and all other vertices have degree at least three.

## Proof of the estimate

On the $2m$ directed edges let $J$ reverse direction. Define a Hermitian
block matrix $S$ indexed by the outgoing edges at each vertex. On a block
of degree $d$ the diagonal is zero and each off-diagonal entry is
$1/\max(2,d-1)$. Put $B=JS$. The positive transitions are exactly the
allowed nonbacktracking steps. At a vertex of degree above two the row
sum is one. At degree two it is one half. A trace of a power of $B$
is zero exactly when the corresponding cyclically nonbacktracking closed
walk is absent. The real spectrum of $S$ lies in $[-1/2,1]$ and its
positive subspace has dimension $n$, by taking the constant direction
in each block. All other directions are strictly negative.

To bound the spectral radius $\rho$ below, start a usual nonbacktracking
random walk on a uniform directed edge, choosing uniformly from the
allowed transitions at each step. The edge stays uniform since each
column of the usual transition matrix also sums to one. If $X$ counts
the degree-two transitions among $a$ steps, then $\mathbb E X=as/m$.
Summing over the walk probabilities and using convexity gives
$$
  \frac{\mathbf{1}^{T}B^a\mathbf{1}}{2m}
  =\mathbb E 2^{-X}\ge 2^{-as/m}.
$$
The maximum row sum dominates the left side. Taking $a$-th roots and
the limit (spectral radius formula) yields
$\rho\ge 2^{-s/m}>1/\sqrt2$. By the Perron–Frobenius theorem, $\rho$
is a real eigenvalue. Changing signs according to the part containing
the tail of each directed edge conjugates $B$ to $-B$, so $-\rho$ is
also an eigenvalue. These statements do not require irreducibility.

Use the form $[x,y]=x^*Sy$. Since $B^*S=SB$, generalized eigenspaces at
$\lambda,\mu$ are orthogonal for this form if $\mu\ne\bar\lambda$.
Indeed one can move $(B-\lambda I)^j$ from the first argument to
$(B-\bar\lambda I)^j$ on the second. For large $j$ the former kills the
first generalized eigenspace and the latter is invertible on the second.
Hence the sum $U$ of upper-half-plane generalized eigenspaces has
identically zero form.

For each eigenvector $x$ at $\lambda$, the spectral inequality
$S^2\le (S+I)/2$ gives
$$
 |\lambda|^2\|x\|^2 = \|Sx\|^2
 \le ([x,x]+\|x\|^2)/2.
$$
Thus nonreal eigenvalues have modulus at most $1/\sqrt2$.
Eigenvectors at $\rho$ and $-\rho$ have strictly positive form and are
mutually orthogonal for it. Together with $U$ they span a nonnegative
space of dimension $\dim U+2$. Projection to the positive subspace of
$S$ is injective on this space. It follows that at most $2(n-2)$
eigenvalues of $B$ are nonreal, counted with algebraic multiplicities.

All real eigenvalues are nonzero by invertibility of $S,J$ and at least
$2m-2(n-2)\ge4$ are real. Taking real parts in the eigenvalue sum,
$$
 \operatorname{tr}(B^{2k}) >
 2\rho^{2k}-2(n-2)2^{-k}.
$$
Trace zero implies the theorem. At girth greater than $k$, a cyclically
nonbacktracking closed walk of length $2k$ must be simple. A repeated
vertex would split it into two nonempty closed subwalks, each containing
a cycle since it has no internal reversal.

## Local alternatives at length sixteen

Suppose there are no C4, C8, C16. Any cyclically nonbacktracking closed
walk of length 16 forces either

1. a C6 and a C10 with a common vertex, or
2. two distinct C6s connected by a simple two-edge path with its middle
   vertex outside both cycles and each endpoint on just its respective
   cycle.

Indeed the walk is nonsimple and a shortest nonempty segment between
equal vertices has length at most eight. It is a C6 by bipartiteness
and the forbidden lengths. The complementary closed walk of length ten
has no internal reversal. If it is simple the first alternative holds.
Otherwise repeatedly cancel the first and last edges while they are
reverses. The remaining closed walk cannot vanish since this would
require an internal reversal. It is cyclically nonbacktracking and
has length at most ten. It must be simple, as two closed nonbacktracking
pieces would each contain a cycle of length at least six. Thus the
remainder is a C6 and the canceled tail has length exactly two.

The original cyclic walk therefore consists of the first C6, the tail,
the second C6 and the reversed tail. The first tail edge cannot be on
the first cycle, since it would force a reversal at one of the two
junctions there. The analogous fact holds at the second cycle.
The tail is simple, and its middle vertex cannot be on either C6,
since any chord of a C6 in this graph would give a C4. If both tail
ends belonged to one C6, they would have distance two on it by
bipartiteness, creating a C4 through the external middle vertex.
This also proves that the cycles are distinct.

For the table, the hypotheses ensure $n\ge10$ in the girth-ten case.
In the case allowing C6, $n\ge10$ also holds. A C6 has at least two
vertices of degree above two since $s\le4$. All its off-cycle edges
have distinct external endpoints by absence of C4. If $n\le9$, each
external vertex has at most one cycle neighbor and therefore at least
one external neighbor. The external subgraph on at most three vertices
is a forest with a leaf, of degree two in the full graph. More
directly, on $q=n-6\in\{2,3\}$ external vertices there are at most
$q-1$ internal edges and at most $q$ edges back to the cycle. Hence
the total degree is at most $12+2q+2(q-1)=10+4q$, below the required
$3(6+q)-4=14+3q$. Thus $n\ge10$ as claimed.

Now $m\ge (3n-s)/2>2s$ for every row. A necessary condition for trace
zero at length sixteen is
$$
 (n-2)^{3n-s} 2^{32s} > 256^{3n-s}.
$$
This only becomes easier with increasing $s$ before exponentiation.
The exact finite arithmetic checks are

~~~python
for s, bound in enumerate([259, 251, 243, 235, 227]):
    for n in range(10, bound):
        assert (n-2)**(3*n-s) * 2**(32*s) <= 256**(3*n-s)
~~~
