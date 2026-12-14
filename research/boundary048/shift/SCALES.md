# How many different higher shifts are compulsory?

Use any open packing $S$ as in the [simultaneous deletion theorem](README.md),
with $m=|S|$. Use that theorem **for all nonempty subsets** $X$ of
$S$. For a simple cycle $C$ write $I=V(C)\cap S$. Record the pair
$(I,r)$ if the cycle can be a witness for some nonempty $X$, so in
particular
$$
              |C|=P+2r,\qquad r=|X\cap I|,\qquad 1\le r\le P
$$
for a power $P\ge4$. One may require all the incidence conditions
of the theorem, or just these numerical ones. Count each pair
**only once**, even across different cycles and powers. We prove
three constraints on this collection. These apply at the full
two-deficit minimum, without a degree ceiling.

## Growth by exact shift

Partition $S$ into classes by membership in the sets $I$ of all
records with $r<q$, where $q\ge1$ is any integer. Thus every such
$I$ contains either all or none of each class. Write $b_i$ for
the class sizes.

1. **Every** $q$ vertices of one class lie together on some
   $(P+2q)$-cycle with those vertices mutually nonconsecutive on
   the cycle. In particular they can prescribe many simultaneous
   chord endpoints. The power can vary with the selection.
2. The number of different recorded pairs with $r\ge q$ is at
   least
   $$
                       \sum_i (b_i-q+1)_+ .                  \tag{1}
   $$
   For $q=1$ this is $m$, and for $q=2$ it is $m$ minus the
   number of membership classes at the first shift.

For the first claim simply take $X$ equal to the chosen vertices.
Any smaller shift would meet all of $X$ or none, both impossible.
For (1) let $x\in\{0,1\}^S$ mark $X$. Form the real polynomial
$$
               F(x)=\prod_{(I,r):\,r\ge q}
                         \left(1-\frac1r\sum_{i\in I}x_i\right).
$$
It equals one at zero. On subsets taking **zero or at least $q$**
from each class, it vanishes everywhere else. Indeed a witness
exists, and no smaller shift could apply to any such selection.

Average $F$ over permutations within each class, on the Boolean
cube. This gives a polynomial $f(j_1,\dots,j_b)$ in the numbers
selected in the classes, of total degree no larger than the
product's degree. To see this, multilinearize by $x_i^a=x_i$ for
$a>0$. The average of a monomial using $a_i$ variables from
class $i$ is
$$
                \prod_i\binom{j_i}{a_i}/\binom{b_i}{a_i}.
$$
On the grid with coordinate sets $\{0\}\cup\{q,\dots,b_i\}$,
$f$ is the indicator of the origin. Reduce in each variable by
the monic polynomial with these coordinate values as its roots.
This does not raise total degree. The unique interpolating
polynomial of individual degrees below the respective grid sizes
is
$$
                    \prod_i\prod_{j=q}^{b_i}(1-j_i/j).
$$
Uniqueness follows by the univariate root bound in each variable
successively. Its degree gives (1). This extends the usual
Boolean cube covering argument to the restricted class sizes.

One cycle can account for at most two different records because
$|C|/3\le P<|C|$. If all pairwise graph distances in $S$ are
at least four, only **one** record per cycle is possible. Indeed
$4r\le|C|$ by the cyclic gaps for two or more chosen vertices,
and also for one by the length bound. Thus $|C|/2\le P<|C|$.

### Example of the quantifiers

Suppose the union $A$ of all $(P+2)$-cycles in a triangle-free
minimum is 2-regular. For $m$ centers on one component of $A$
satisfying the open packing condition, at least $m-1$ different
pairs with $r\ge2$ must occur. The proof applies separately on
any subpacking. No assumption on occurrences of the centers in
larger cycles was used. If the entire minimum is subcubic, choose
centers at pairwise distance at least four by greedily discarding
balls of radius three. Each ball has at most $1+3+6+12=22$
vertices. In particular a component of $A$ of order $a$ requires
at least $\lceil a/22\rceil-1$ **different cycles** with a shift
$2r\ge4$ recorded at that packing. The cycles need not be disjoint.
A cycle contributing here cannot itself be a $(P'+2)$-cycle, since
the half-open interval $[|C|/2,|C|)$ contains only one power.

## Simultaneously removing all lengths two modulo four

Let $L\subseteq\mathbb F_2^S$ be the span of the incidence vectors
of $I$ for the records with **odd** $r$. Those are exactly the
records from lengths $2\bmod4$. Write $\rho=\dim L$. Let $d$ count
the remaining records, i.e. the distinct pairs with even $r$.
Then
$$
         d\ \ge\ \max_{a\in\mathbb F_2^S}\min_{b\in L}|a+b|,
         \qquad
         \sum_{i=0}^{\min(d,m)}\binom mi\ \ge\ 2^{m-\rho}.     \tag{2}
$$
Here $|\cdot|$ denotes Hamming weight. Thus either the odd-shift
records span the entire binary space or some **actual simple cycle
of length divisible by four** is forced in these simultaneous
selections. If $m-\rho$ is a fixed positive fraction of $m$ then
$d$ is linear in $m$, by the binomial sum bound
$\sum_{i\le d}\binom mi\le(em/d)^d$ for $1\le d\le m$ (expand
$(1+d/m)^m$).

Indeed on the binary space $K=L^\perp$, selected as subsets,
**all** odd shifts are impossible since their intersection counts
are even. Take the preceding real product but now over just the
even records. Its restriction to $K$ is the indicator of zero.
Expand $x_i=(1-(-1)^{x_i})/2$. Every resulting character
$x\mapsto(-1)^{a\cdot x}$ has a representative $a$ of weight at
most $d$. On $K$ two characters coincide exactly when their
indices differ by an element of $L$. Every coset must occur,
since the indicator of zero has inner product one with each
character under the unnormalized sum on $K$, and distinct
characters are orthogonal by translating by a point where they
differ. This proves the covering radius bound and counting
cosets gives the second inequality.

These tests give lower bounds on **different constraints** needed
for complete coverage. They leave open whether the graph structure
permits all the forced overlaps and higher shifts simultaneously.
