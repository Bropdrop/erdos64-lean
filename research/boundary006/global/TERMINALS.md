# A small-cut obstruction and a finite test for rings of arbitrary size

This is a written argument for finite simple graphs. It neither assumes
the conjecture nor produces a counterexample. Its construction requires
a graph with the stated degree and cycle conditions. An arbitrary list
of integers is not evidence for such a graph.

## A two-terminal piece

Let $H$ be a connected simple graph of order $h$ with distinct vertices
$x,y$ of degree at least two. All other degrees must be at least three.
Suppose $H$ contains no simple cycle of power-of-two length. Let $S$ be
the nonempty set of lengths of **simple** paths in $H$ from $x$ to $y$.
Write $tS$ for the sumset of $t$ independently chosen members of $S$,
allowing repetitions.

Take $t$ disjoint copies of $H$ in cyclic order. At $c$ interfaces join
$y_i$ and $x_{i+1}$ by an edge. At the remaining $t-c$ interfaces identify
these vertices. Allow $t\ge3$ and $0\le c\le t$, or $t=2$ and $1\le c\le2$.
The case $(2,0)$ is omitted to avoid possible duplicated terminal edges.
The resulting graph is simple. Each terminal belongs to one interface,
no copy has two of its own vertices identified, and any two copies
share at most one vertex. The degree at a junction is at least four
for an identification and at least three at either end of a joining
edge. All other vertices retain degree at least three. Its order is
$t(h-1)+c$.

**Exactly the lengths $tS+c$ arise on cycles using edges of more than one copy
or a joining edge.** Orient such a cycle and start where it passes
between copies. Once inside a copy it must go to the other terminal
to leave it. Returning to the same terminal would repeat a vertex,
except on a cycle confined to that one copy. It must therefore traverse
the ring once, using a simple path per copy. Conversely any such choices
give a simple cycle since the copies have disjoint interiors and all
junctions are distinct. The same argument works for two copies with
one joining edge and one identification.

Hence a ring is a counterexample precisely when $tS+c$ contains no
$2^k$ with $k\ge2$.

## Consequence for a minimum counterexample

Suppose a counterexample has globally minimum order $n$. Whenever
$2h\le n$, the two-copy ring with one joining edge has $2h-1<n$
vertices. Consequently some $p,q\in S$ obey
$$
 p+q=2^k-1,\quad k\ge2 .
$$
In particular $H$ has terminal paths of **both parities** and cannot
be bipartite. This applies to any piece satisfying the hypotheses,
without requiring that the two chosen paths be disjoint in $H$.

For example, the smaller component of any two-edge cut with distinct
endpoints on that side satisfies the hypotheses. A minimum counterexample
is connected, and has no bridge. For a bridge, take the smaller side
and identify the deficient endpoint across two disjoint copies of it.
This gives a smaller graph of minimum degree at least three, and all
simple cycles lie in a single copy. Thus deleting the two cut edges
leaves exactly two components. With distinct attachment points the
degree conditions on the smaller component follow immediately.

In fact if both cut edges end at a single vertex $v$ on the smaller
side, this case is impossible. Its internal degree there is at least
one. If at least two, identify $v$ in two copies as in the bridge case.
If exactly one, delete the leaf $v$ from that component and identify its
neighbor in two copies of the remainder. This neighbor has residual
degree at least two since it was incident with neither cut edge.
Both constructions contradict minimality. Thus for **every** two-edge
cut, each side of size at most $n/2$ has two distinct attachments
joined by two simple paths whose lengths sum to one less than a power
of two. This also holds for both sides of a balanced two-edge cut.

## Bipartite obstruction on either side, under ordinary minimality

The argument above gives opposite-parity terminal paths on the smaller
side. A different argument rules out bipartiteness on the larger side
too. It uses the **ordinary** minimum $n$ over graphs of minimum degree
three, with no exceptional vertex. The [rooted argument](../rooted/README.md)
allows an exceptional vertex in the minimization and obtains a stronger
deficiency bound for the resulting, possibly different graph.

**Proposition.** Every nonempty bipartite graph $J$ of order **strictly
below** $n$ with no dyadic cycle has
$$
 D(J)=\sum_{v\in V(J)}\max(0,3-d_J(v))\ge3 .
$$
This applies in particular to every smaller bipartite subgraph of a
minimum counterexample. Both sides of every two-edge cut in that
counterexample must therefore contain odd cycles, since each side has
deficiency at most two.

Suppose $D(J)\le2$. A nonempty forest has deficiency at least
$3|V|-2(|V|-1)\ge3$, so $J$ has a cycle. Peel away leaves and isolated
vertices. This cannot destroy all cycles and only decreases deficiency.
The remaining graph has minimum degree at least two, with at most two
degree-two vertices.

* If none remain, minimality is contradicted.
* For one degree-two vertex, remove it and join its two neighbors. They
  lie in the same part, so the edge is new and every new cycle is odd.
  This smaller graph has minimum degree at least three.
* For two degree-two vertices in the same part, add an edge between
  them. Again all new cycles are odd and minimum degree is at least
  three. This step is why the strict order bound matters.
* For two degree-two vertices in opposite parts that are nonadjacent,
  identify them. They have no common neighbor, so the merged vertex
  has degree four and no other degree changes. A simple cycle through
  this vertex either already existed or opens to a simple path of
  the same length between opposite parts. In the latter case it is odd.
* For two adjacent degree-two vertices, delete both. Their remaining
  neighbors are distinct, in opposite parts and nonadjacent, since an
  edge between them would have given a 4-cycle. Each now has degree
  at least two. Identify these neighbors by the same argument, obtaining
  merged degree at least four.

All cases give smaller counterexamples, a contradiction. This deduction
compares orders in the full minimum-degree class. In
particular it need not hold with the minimum taken only over cubic graphs.

## An unrestricted number of copies

For a fixed $H$ the following gives a finite procedure to decide whether
**any** of the rings above is a counterexample. This includes the
borderline case where the shifted maximum equals twice the shifted
minimum. It is a criterion on the exact path spectrum, independent of
graph size bounds.

Put $a=\min S$, $b=\max S$, $D=b-a$, $B=a+1$.
First consider the greatest common divisor $g$ of $s-a$ for $s\in S$,
using zero for a singleton spectrum.

* If $g$ is even, the mixed two-copy ring has all crossing lengths odd.
* If $g>1$ is odd, use $t=g$, $c=0$. Every crossing length is divisible
  by $g$.
* If $D<B$, choose a sufficiently large power $P$ such that
  $P(2B-b-1)>B(b+1)$. Set $t=\lfloor P/B\rfloor+1\ge3$ and $c=t$.
  Then $P<tB\le t(b+1)<2P$, excluding every power.

Each of these cases would give a counterexample. Thus unless there is
one, $g=1$ and $b\ge2a+1$. These are conditional restrictions on
two-terminal graphs and do not follow just from the degree conditions.

### Central interval of a sumset

Assume $g=1$ and $D\ge B$. Put $K=D^2$ and
$A=\{s-a:s\in S\}$. The set $tA$ contains every integer between
$K$ and $tD-K$ for every positive $t$. Indeed additions of members
of $A$ reach every residue modulo $D$ since the gcd is 1 and in this
finite group inverses are obtained by repeated addition. A shortest
sequence reaching a residue therefore has at most $D-1$ terms, since
a repeated residue would allow a deletion. Its sum $z$ is at most
$D(D-1)$. For a target $w$ in the specified interval choose such a
sequence for its residue. Complete it with $(w-z)/D$ more terms equal
to $D$, a nonnegative number at most $t-D$, and pad with zeros.
Consequently
$$
 [ta+c+K,\ tb+c-K]\cap\mathbb Z\ \subseteq\ tS+c.
$$

If $D>B$, then for $t(D-B)\ge3K$ the right endpoint is at least twice
the left endpoint, even for $c=t$. This interval contains a power
of two of size at least four. It suffices to test the finitely many
smaller $t$ and every allowed $c$ directly.

### Borderline case $D=B$

Test $2\le t<6K$ directly. For $t\ge6K$, write $u=t-c$ and
$$
 L=tB-u,\qquad R=2tB-u .
$$
All crossing lengths lie in $[L,R]$, and all integers in
$[L+K,R-K]$ occur. If $u\ge3K$ this inner interval already contains
a power. If there is no power in it, take $2P$ to be the smallest
power at least $L+K$. We have $2P>R-K$ and $P<L+K$. Thus for
$j=P-tB$,
$$
 0\le u<3K,\qquad -(u+K)/2<j<K-u .
$$
In particular $|j|<2K$. Only $P$ and $2P$ can be candidates in $[L,R]$,
since $P/2<L$ and $4P>R$ by $t\ge6K$ and $B\ge2$.

For each integer pair $(u,j)$ in these finite ranges, it suffices
to consider $j$ congruent modulo $B$ to some $2^k$ with
$k\ge v_2(B)$, the exponent of 2 dividing $B$. Indeed all relevant
powers $P$ exceed $B$, and these residues repeat indefinitely. To
see this, write $B=2^e b_0$ for odd $b_0$. For $k\ge e$ the residue
modulo $2^e$ vanishes and multiplication by two permutes residues
modulo $b_0$. Thus for any retained pair one may choose $P$ arbitrarily
large in its residue class and set $t=(P-j)/B$, $c=t-u$.

For such a pair examine two defects:
$$
 P-L=j+u,\qquad R-2P=-2j-u .
$$
Both are strictly less than $K$. The first must lie in the additive
monoid generated by $A$ for $P$ to occur. The second must lie in the
one generated by $\{b-s:s\in S\}$ for $2P$ to occur. These are also
sufficient tests, since every nonnegative defect below $K$ needs
fewer than $K$ positive summands if it is representable, and zeros
pad to $t$ terms. Negative defects fail. If both tests fail for one
retained pair, the resulting ring contains no power-of-two cycle.
Otherwise all large $t$ are covered. The finite test is complete.

This argument handles cycles traversing a ring. There is no assertion
that minimal counterexamples have two-edge cuts, or that a graph with
a branching pattern of attachments can be described by one sumset.

## Reproduction

The optional Python 3 function `avoiding_ring(S)` in [ring.py](ring.py)
implements the criterion. It returns a pair $(t,c)$ avoiding powers,
or `None` if all allowed rings have a power in the crossing spectrum.
Use `python3 research/boundary006/global/ring.py` from the repository
root for arithmetic checks on all 255 nonempty subsets of
$\{1,\ldots,8\}$. The checks use separate plain-set addition to test
the returned witnesses, sample the asserted nonexistence cases through
40 copies, and exercise the large-$t$ borderline test. These are
synthetic spectra. No graph search or graph classification is asserted.
