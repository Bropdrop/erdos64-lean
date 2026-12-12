# Short simple cycles in affine covers of K₄

The starting point is the [packet 004 proof](../research/boundary004/covers/AFFINE_ALL_FIELDS_PROOF.txt).
Here we give the argument implemented in Lean, including a choice of starting
sheet that avoids small-order field classification. The [separate
challenge](../AffineChallenge.lean) and [solution](../AffineSolution.lean)
specify only the theorem in the first paragraph.

**Theorem** ([Lean](../Erdos64/AffineCover.lean)). Let $F$ be any finite
field. Assign a permutation of $d$ sheets to each oriented edge of $K_4$,
using its inverse on the reverse edge. Suppose some bijection from the
root fiber to $F$ makes every monodromy element act by $x\mapsto Ax+b$
with $A\ne0$. Then the original simple graph contains a simple cycle of
length 4, 8 or 16. The bijection forces $d=|F|$. The action may be
intransitive. There are no hypotheses about a finite census, the
characteristic, or commutativity.

## Coordinates and square transports

For input labels $\sigma_{ij}$ let $s_0=1$ (the identity permutation),
$s_i=\sigma_{0i}$ for $i\ne0$. Use the rooted labels
$s_j^{-1}\sigma_{ij}s_i$ on $ij$, $i\ne j$. The star labels become
identity, and every rooted label is realized by a triangular walk or
the empty transport. Conversely in any closed walk based at 0 the
successive changes of coordinates telescope. Thus their generated
subgroup is precisely the monodromy. No diagonal label enters.

Write $e$ for the hypothesized bijection. In field coordinates the
forward non-star maps are
$$
p(x)=Ax+a,\quad q(x)=Bx+b,\quad r(x)=Cx+c
$$
on edges 12, 13, 23 respectively. The map
$(i,x)\mapsto(i,s_i(e^{-1}x))$ is injective and sends all six
forward edges to actual input edges. Symmetry supplies the reverse
edges. [StarEmbedding](../Erdos64/StarEmbedding.lean) even permits
an injection of a single invariant set with these transports. The
independent target uses the full bijection.

Read paths from left to right, so the last map acts on the left.

| Square | Return map | Formula on the starting sheet |
|---|---|---|
| 01230 | $rp$ | $CAx+Ca+c$ |
| 01320 | $r^{-1}q$ | $(B/C)x+(b-c)/C$ |
| 02130 | $qp^{-1}$ | $(B/A)x+b-Ba/A$ |

If a multiplier $D$ differs from one, $x\mapsto Dx+u$ fixes
$u/(1-D)$. A fixed point produces a closed four-edge lift with four
distinct colors before return. Thus we may assume
$CA=B/C=B/A=1$, giving $A=B=C=m$ and $m^2=1$.

In characteristic two both signs are one. The first square acts by
translation by $a+c$. A fixed point gives a C4. Otherwise a second
turn returns to the start. Each of the four colors sees two distinct
sheets by bijectivity of prefix transport, giving a C8. In any other
characteristic, $m=1$ is exactly the already proved
[translation theorem](../Erdos64/Translation.lean) on the additive
group of $F$. Its cycle is transported by the same embedding.

## Reflections

Suppose now $m=-1$ and $2\ne0$. If two shifts agree a square fixes
a sheet, by the table. Otherwise $a,b,c$ are pairwise distinct.
Each non-star label is its own inverse. Use the cyclic table below
with the repeated last vertex omitted.

| Index | Color | Sheet | Index | Color | Sheet |
|---:|---:|---|---:|---:|---|
| 0 | 0 | $x$ | 8 | 3 | $-x+a-b+c$ |
| 1 | 1 | $x$ | 9 | 0 | $-x+a-b+c$ |
| 2 | 2 | $-x+a$ | 10 | 1 | $-x+a-b+c$ |
| 3 | 0 | $-x+a$ | 11 | 2 | $x+b-c$ |
| 4 | 1 | $-x+a$ | 12 | 0 | $x+b-c$ |
| 5 | 3 | $x-a+b$ | 13 | 1 | $x+b-c$ |
| 6 | 0 | $x-a+b$ | 14 | 3 | $-x+c$ |
| 7 | 2 | $x-a+b$ | 15 | 2 | $x$ |

Each step follows the specified label, including the return along 20.
Among same-color pairs with equal signs of $x$, the differences up to
sign are $a-b,a-c,b-c$. For opposite signs every collision is one of
$$
2x\in\{a,\ 2a-b,\ a-b+c,\ 2a-2b+c,\ a-2b+2c\}.
$$
All five equations actually occur at color zero, at index pairs
$(0,3),(3,6),(0,9),(6,9),(9,12)$ respectively.
[Reflection.word_nodup_iff](../Erdos64/Reflection.lean) checks the
equivalence in both directions and `bad_starts` constructs the finite
exceptional set of cardinality at most five.

Use normalized shifts $0,1,t$ with $t=(c-a)/(b-a)\notin\{0,1\}$.
The map **back** is $f(z)=(b-a)z+a/2$. It is a bijection, and
$f(-z+d)=-f(z)+(b-a)d+a$ gives the three required transports.
In particular this is the inverse of the affine conjugacy in the packet.
Setting $2x=t$ in the normalized table leaves only the possible
exceptions $t=-1$ and $t=2$. The other three equations would force
$t=0$, $1=0$ or $2=0$.

The [eight-cycle witnesses](../Erdos64/ReflectionCycles.lean) work
uniformly over fields. The third row is included to reproduce the
remaining five-element witness even though it is unnecessary for the
general start choice.

| Condition | Ordered vertices, final return omitted |
|---|---|
| $t=-1$ | $(0,0),(1,0),(2,0),(3,-1),(0,-1),(2,-1),(1,1),(3,0)$ |
| $t=2$ | $(0,0),(1,0),(3,1),(0,1),(2,1),(1,-1),(3,2),(2,0)$ |
| $2t=1$ | $(0,0),(1,0),(2,0),(3,t),(1,t),(0,t),(2,t),(3,0)$ |

For each row, sheets agree across a star edge and sum to the
corresponding shift across every non-star edge. The last vertex and
first vertex are star neighbors, and each color has distinct entries.
In the three-element field $2=-1$. In the five-element field the rows
give $4,2,3$ respectively. These checks use field identities and hence
also work inside extension fields. The proof never models an arbitrary
field by integers modulo its cardinality.

All tables go through `CycleSequence`, whose injectivity is on indices
strictly before return and whose last adjacency wraps to index zero.
The existing [cycle-graph embedding](../CycleTransfer.lean) produces
a Mathlib walk satisfying `IsCycle` of exactly that length.

## Consequences

For a selected uniform $K_4$ subdivision of length $L$, lift each of
the six paths and contract its interiors. Only this induced cover needs
affine monodromy. The [path-ring proof](../K4Lift.lean) expands a
simple cycle using disjoint half-open lifted paths. The result is
simple of length $4L,8L$ or $16L$. In particular
[the three recorded instances](../Erdos64/AffineSubdivision.lean)
with $L=4$ yield 16, 32 or 64 in the ambient graph. This reasoning
does not assert that arbitrary subdivisions preserve powers of two.

For a connected cover of prime degree $p$ the
[orbit equivalence](../Erdos64/PrimeCover.lean) gives a transitive
monodromy action. Suppose it is solvable. The
[group proof](../Erdos64/SolvablePrime.lean) takes the last nontrivial
derived subgroup $N$. It is normal and abelian. A transitive action of
prime degree is primitive, since the blocks of an invariant partition
have equal size dividing $p$. Thus $N$ is transitive, since singleton
orbits would make it trivial by faithfulness. An element fixing one
point fixes all by commutativity and transitivity, hence is identity.
So $N$ acts regularly, has order $p$, and is cyclic. Use its generator
as translation by 1 on $\mathbb F_p$. Normality gives
$g(x+1)=g(x)+A$ for every monodromy element, for some $A\ne0$.
Induction through the residues gives $g(x)=Ax+g(0)$. The affine theorem
now applies. The group argument is classical and requires no classification.
