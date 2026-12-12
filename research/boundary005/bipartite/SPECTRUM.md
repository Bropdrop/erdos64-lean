# A nonbacktracking bound for irregular graphs

The starting point is [Olsen's trace argument](https://github.com/mcolsen/erdos-gyarfas/blob/main/notes/trace-moore-bound.md)
for regular graphs. See also the stronger integer bounds for cubic
graphs in [Fang, *Power-of-two cycles in Petersen covers and sparse
graphs*, section on integer nonbacktracking bounds](https://zenodo.org/records/25118064).
For the **normalized** walk, the real-eigenvalue count used below
is a special case of [Mulas and Torres, arXiv:2611.02194](https://arxiv.org/abs/2611.02194)
applied to the nonbacktracking Laplacian I−B. We give the argument with
an indefinite Hermitian form and combine it with a modulus bound for the
nonreal spectrum to handle arbitrary minimum degree at least three. This proof
uses elementary finite-dimensional spectral theory. It is independent
of the finite enumeration. No claim of historical priority is made.

**Theorem.** In a finite nonempty simple graph with n vertices, m edges
and minimum degree δ ≥ 3, put t = 2 if the graph is bipartite and t = 1
otherwise. For a positive integer k, if there is no cyclically
nonbacktracking closed walk of length 2k, then

$$ n > t + \tfrac{t}{2}(\delta-1)^k. $$

Here a cyclically nonbacktracking walk has no immediate edge reversal,
including at the junction of its end and start. If the girth exceeds k,
the conclusion applies whenever there is no simple cycle of length 2k.
In particular, every such graph of girth at least nine on at most 129
vertices has a C16, and the bipartite range goes through 258 vertices.
Neither conclusion requires regularity. Thus a bipartite graph of
minimum degree at least three without a six-cycle through order 258
has a simple cycle of length 4, 8 or 16.

## Proof

Use complex column vectors on the 2m oriented edges. Let J swap each
oriented edge with its reverse. For each vertex v, on its d outgoing
edges let S average all the other coordinates with weight 1/(d−1)
per edge. The resulting block-diagonal S is Hermitian. On each block
it has eigenvalue 1 on constants and −1/(d−1) on the perpendicular
space. Its positive subspace therefore has dimension n. Write B = JS.
It acts by averaging over permitted next edges of a nonbacktracking walk.
All entries of B are nonnegative and every permitted transition has
positive weight. Thus the trace of its 2k-th power vanishes exactly
when no such cyclically nonbacktracking walk exists.

We bound the nonreal eigenvalues in size **and algebraic multiplicity**.
Since J is a Hermitian involution,

$$ B^* S = S B. $$

In particular, for the Hermitian form $[x,y]=x^* S y$ we have
$[Bx,y]=[x,By]$. The generalized eigenspaces at λ and μ are orthogonal
for this form whenever $\mu\ne\overline\lambda$. Indeed, if
$(B-\lambda I)^a x=0$, then
$[x,(B-\overline\lambda I)^a y]=0$ for all y, and the latter operator
acts invertibly on the μ generalized eigenspace. Hence the entire sum
U of the generalized eigenspaces in the open upper half-plane has
identically zero form.

The constant vector is a 1-eigenvector of B. In the bipartite case
there is also a −1-eigenvector obtained by signing the oriented edges
according to the part containing their tails. Their span W (just the
constant direction for t = 1) has dimension t, and S is the identity on W.
Therefore $U\oplus W$ has nonnegative form. Projection onto the positive
subspace of S is injective there, as the complementary subspace is
negative definite. Consequently $\dim U\le n-t$. By complex conjugation,
at most $2(n-t)$ eigenvalues of B are nonreal, counted with multiplicity.

For any eigenvector x with nonreal eigenvalue λ, $x^* S x=0$. Put
$b=1/(\delta-1)$. The spectrum of S lies in $[-b,1]$, so
$S^2\le (1-b)S+bI$ by applying the scalar inequality to each eigenvalue.
Since J is unitary,

$$ |\lambda|^2\|x\|^2=\|Sx\|^2\le b\|x\|^2. $$

The real eigenvalues include the t directions above. All are nonzero
since S and J are invertible. There are strictly more than t of them
counting multiplicities, since $2m\ge3n$ and at most $2(n-t)$ are nonreal.
Summing eigenvalue powers, and taking real parts, now gives

$$ \operatorname{tr}(B^{2k}) > t-2(n-t)b^k. $$

Vanishing implies the theorem. For the girth assertion, a repeated
vertex before the final return would split a cyclically nonbacktracking
walk into two nonempty closed walks with no internal backtrack. Each
contains a simple cycle by taking a shortest repeated-vertex segment.
If girth exceeds k the two lengths cannot sum to 2k.

## A local obstruction for the general problem

Take 2k to be any power of two at least four with
$n\le t+t(\delta-1)^k/2$. A graph without a power-of-two cycle must
contain **two distinct simple cycles** of lengths a and b whose vertex
sets are at distance d, with

$$ a+b+2d\le 2k. $$

Indeed, a cyclically nonbacktracking walk exists by the theorem.
It cannot be simple. Take a shortest nonempty segment between repeated
vertices, a simple cycle C of length a. The complementary closed walk
starts and ends at a vertex x of C, has no internal backtrack, and its
support contains a cycle. If the only simple cycle of that support
were C, the support would consist of C with trees attached. No such
tree can be visited on a walk from x to x without an internal backtrack.
The full walk would then be a repetition of C, making its length
a divisor of 2k and hence a power of two. Thus the complementary support contains
a distinct cycle D of length b. The complementary walk uses all b
edges of D and needs at least d further steps to reach D from x and
d to return. This proves the inequality, including when the cycles
meet or share some edges.

For instance, a nonempty simple graph of minimum degree at least three
on at most 129 vertices with no C4, C8 or C16 has such a pair with
$a+b+2d\le16$ (the same proof needs only the divisors of 16). In a
bipartite graph through 258 vertices this forces either a C6 meeting
a C10 or two distinct six-cycles at distance at most two. These are
necessary conditions. The proof does not turn arbitrary repeated-vertex
walks into simple cycles of the same length.
