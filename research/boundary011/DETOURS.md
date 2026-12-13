# Detour budgets on a cycle of least odd part

In a finite simple graph having a cycle, let $m$ be the minimum odd
part of a simple cycle length. Suppose $m>1$ and take a cycle $C$
of length $mM$, where $M=2^s$. When specified below choose a
**longest** cycle attaining $m$. This extra choice strengthens the
positive-length test. Neither choice requires regularity.

## Compatible detours

Take a family of nonempty proper arcs on $C$ with pairwise disjoint
edge sets. For each arc take a replacement simple path with the
same ends, no edge on $C$, and interior outside $C$. All replacement
interiors must be mutually disjoint. Endpoints of consecutive arcs
can coincide. Write $a_i$ for the number of arc edges and $b_i$
for the number of replacement edges. The signed increment is
$d_i=b_i-a_i$.

For **every** subset $I$ the resulting length
$$
                      mM+\sum_{i\in I}d_i                        \tag{1}
$$
is realized by a simple cycle, subject to the following convention.
If two complementary arcs both have a one-edge replacement, the
two replacements must not be the same edge, so this case is
excluded in a simple graph. Indeed one follows the old cyclic order
of the retained vertices and inserts the selected paths. Each new
interior is disjoint from all other parts of the traversal. No
vertex repeats before return, and the only possible collapse to
a two-edge walk was just excluded.

For nonzero $d$ write $w(d)=2^{v_2(|d|)}$. Zero increments can be
discarded throughout.

## A sharp subset-sum bound

For any power of two $M$ and any list of integers $d_i$ let
$J=\{i:2M\nmid d_i\}$. If
$$
                         \sum_{i\in J} w(d_i)\ge 2M-1,          \tag{2}
$$
there is a sublist of weight **less than** $2M$ whose sum is
congruent to $M$ modulo $2M$.

Here is a proof including the weight truncation. If the left side
is exactly $2M-1$, start with the full list indexed by $J$ and
put $u=1$. If it is at least $2M$, choose a sublist of total
weight exactly $2M$. This is possible by taking the powers of two
in decreasing order, since at each step the remaining capacity is
a multiple of the next weight. Remove one term of smallest weight
$u$ from this sublist. In either case the remaining integers are
all divisible by $u$, their total weight is $2M-u$, and $u\le M$.
Divide them by $u$ and put $N=2M/u$. The new list $e_i$ has total
weight $N-1$ and no term divisible by $N$.

In the ring $\mathbb F_2[X]/(X^N-1)$, replace each $e_i$ by its
positive representative below $N$. This preserves its weight.
Because $N$ is a power of two,
$$
               X^N-1=(X+1)^N.
$$
Each factor $1+X^{e_i}$ is $(X+1)^{w(e_i)}$ times a polynomial
whose value at $1$ is one. This follows by first factoring
$1+X^r$ for odd $r$ and then raising to the power $w(e_i)$.
Consequently
$$
  \prod_i(1+X^{e_i})=(X+1)^{N-1}=1+X+\cdots+X^{N-1}
                      \pmod{X^N-1}.
$$
The coefficient of $X^{N/2}$ shows that an odd number of subsets
have sum $N/2$ modulo $N$. Multiplying back by $u$ gives the
assertion. This proves (2) for arbitrary signs.

## Applying the bound to actual lengths

For any $C$ attaining $m$, a nonempty sum of negative increments
cannot be zero modulo $M$. Otherwise (1) is a positive multiple
of $M$ smaller than $mM$, with odd part less than $m$.
In particular
$$
                          \sum_{d_i<0}w(d_i)\le M-1.              \tag{3}
$$
Indeed no individual negative term can have weight at least $M$.
If the total were at least $M$, take weights summing to exactly
$M$ as above. The same polynomial product modulo $X^M-1$ now
vanishes, so the number of subsets of sum zero modulo $M$ is
even. The empty subset is one, forcing a nonempty one.

Next, a sum $S\equiv M\pmod{2M}$ must have $S\ge mM$.
Otherwise (1) is a positive multiple of $2M$ below $2mM$,
again with odd part less than $m$. For a **longest** $C$
attaining $m$ we have the stronger restriction
$$
                          S\ge(m+4)M.                             \tag{4}
$$
Indeed $2mM$ is excluded by longest choice. The next possibility
$2(m+1)M$ has odd part at most $(m+1)/2<m$.

It follows from (2) that
$$
                 \sum_{i\in J} w(d_i)\le 2M-2                    \tag{5}
$$
whenever the total positive increment is below $mM$, or below
$(m+4)M$ for a longest choice. For a longest choice there is
also a version **without any total-length restriction**. Keep
every negative detour and every positive detour of odd part at
most $(m+3)/2$, then use $J$ on this restricted list.
Inequality (5) still holds. Otherwise (2) supplies a subset of
weight less than $2M$, whose positive contribution is less than
$(m+3)M$, contrary to (4).

Both (3) and (5) are attained on actual graphs. For $m=3$ and
$M\ge2$, lay out $M-1$ two-edge arcs and $M-1$ one-edge arcs on
a $3M$-cycle, disjoint in edges. Replace the former by chords
and offer a new two-edge path for each of the latter, retaining
all old edges. The added paths have fresh interiors. The only
cycles are the local triangles and the cycles proceeding around
the ring by picking one branch at every choice. Indeed each
parallel pair of paths meets the rest only at its two ends, and
a cycle using both branches is exactly that local triangle.
The ring lengths lie in $[2M+1,4M-1]$. There is no dyadic cycle,
and $3M$ is the longest length of odd part three. There are
$M-1$ increments of each sign of unit magnitude.

## Sharp local exclusions when the least odd part is three

Take a longest $C$ attaining $m=3$. A particularly concrete family
uses **single edges** of $C$ replaced by the other sides of local
triangles or pentagons, with all compatibility conditions above.
Let $a$ be the number of triangles and $b$ the number of pentagons.

**Claim.** One has $a+b\le M$. Equality requires
$$
              M\equiv2\pmod3,\qquad a=1,\qquad b=M-1.             \tag{6}
$$
Thus if $M\equiv1\pmod3$ even $M$ such detours are impossible.

The increments are $1$ and $3$. We must have $b<M$, since $M$
increments of three give a longer length of odd part three.
If $a\ge2$, the intervals $[3i,3i+a]$, $0\le i\le b$,
cover every integer through $3b+a$. Hence $3b+a<M$, since
increment $M$ gives the dyadic length $4M$. The cases $a=0,1$
now give the bound. Equality requires $a=1,b=M-1$, and if
$M\equiv1\pmod3$ then $1+3((M-1)/3)=M$, a contradiction.

For $M\equiv2\pmod3$ the equality case is attained. Give one
edge of the $3M$-cycle a new two-edge path and $M-1$ other edges
new four-edge paths. The local cycles have lengths three or five.
All other cycles have length $3M+3i+j$ with $0\le i<M$ and
$j\in\{0,1\}$. These are below $6M$, and $4M$ is excluded by
its residue two modulo three. Again $3M$ is a longest cycle
attaining odd part three.

**A second exclusion allows longer attachments.** Suppose the
edges of $C$ alternate between disjoint short arcs of distinct
triangles or pentagons and individual connecting edges. More
precisely each short arc uses one edge of a triangle or one or
two edges of a pentagon, and each is followed by exactly one
connecting edge. Require that the complementary arcs give compatible
detours. Such a decomposition is impossible. Each piece with
its connecting edge contributes two or three edges to $3M$, so
there are at least $M$ pieces. The gains are still $1$ and $3$,
and the preceding counting argument only used their values.
Thus there must be exactly $M$ pieces with the counts in (6).
But equality forces every piece to contribute three edges,
so every short arc has two edges in a pentagon. All gains would
then be one, contrary to (6) for $M\ge2$. For $M=1$, (6)
already excludes equality.

The sharpness examples have degree-two vertices. They test the
local statements only. The missing implication is to force enough
compatible detours with the required gains in a minimum failure.
Independent gains cannot be inferred from overlapping paths.
