# Cross links must meet a positive fraction of the degree sum

Use the general hypotheses on $B$ in the [stationary theorem](README.md).
Now choose a **maximum** collection of disjoint cycles shorter
than $M$, minimizing total length among ties. Let $W$ be its
vertices. A cross link is a simple path between **different**
cycles in this collection, with all interior vertices outside $W$.

**Theorem.** There are absolute constants $M_1$, a power of two
$P_1$ and $\epsilon>0$ such that for $M\ge M_1$ the following
holds. Every set $S$ meeting all cross links of lengths
$1,2,4,\ldots,P_1$ satisfies
$$
                       \sum_{x\in S}\deg_B x\ge\epsilon n .
$$
In particular, there is at least one such cross link even with
arbitrary degrees. In maximum degree $\Delta$, any maximal family
of disjoint such links has at least
$\epsilon n/((P_1+1)\Delta)$ members. Thus in bounded degree
there are linearly many disjoint cross links of a common bounded
power-of-two length. The estimate does not preclude concentration
on high vertices when degrees are unbounded.

## A core with frequent branch visits

If the theorem fails take a sequence with $M\to\infty$, caps
$2^j\to\infty$, and hitting sets $S$ of total degree $o(n)$.
First $n\to\infty$. Otherwise on a bounded subsequence the set
$S$ is eventually empty and $M>n$. No block admits a chord,
since a shorter replacement would be possible. No outside vertex
can touch a block twice. Indeed the length-two link and shorter
arc would force the block length $b$ to satisfy $b\le b/2+2$.
A four-cycle is forbidden and on a triangle use the longer arc
to give a four-cycle. These exchanges also hold whenever $M>4$,
since a shorter cycle always respects the cutoff. Now with $S$
empty no outside vertex touches two blocks either. A nonempty
outside forest has either an isolate or two leaves, violating
the degree bound. With empty exterior there are just the cycle
edges, again impossible.

Put $U=B-(W\cup S)$. Mark a vertex in $U$ if it has a
neighbor in $W\setminus S$. This neighbor is unique by the
preceding exchange and the exclusion of cross links missing $S$.
The [local bound](../../boundary015/LOCAL.md) gives
$|W|\ge n/9001$, as in [section 1](README.md#1-sparse-exceptions).
Apart from $o(n)$ exceptions, each vertex of $W$ lies outside $S$,
has degree at least three, and has no neighbor in $S$. There are
no chords or direct cross links avoiding $S$. Consequently
$|U|\ge |W|-o(n)$, by uniqueness of the contacts. In $U$ all
but $o(n)$ vertices have degree at least two and every degree-two
vertex except $o(n)$ of them is marked. The exceptions can only
touch $S$ or be the one degree-two vertex of $B$.

**Short runs.** There is no simple path of 120 marked vertices
in $U$ for large $j$. Contacts two steps apart on such a path
are distinct by square exclusion and lie on a common block by
the exclusion of length-four cross links. The block has length
$b\le8$, since otherwise the shorter arc and the length-four
path would give a shorter replacement. Thus the contacts at
indices $0,2,4,\ldots,118$ lie on the same block. Use the pairs
at indices $4i,4i+2$ for $0\le i<30$. There are at most 28
unordered pairs on that block. A repeated pair gives a simple
eight-cycle since the interiors of the links are disjoint.

Only $o(n)$ vertices are peeled in forming the 2-core $K$ of
$U$. To see this, the deleted trees have at most one attachment
each to $K$. Each contains a vertex of original degree below two
in $U$, so there are $o(n)$ trees. The sum of original degrees in
one tree is at most twice its order. Thus the total positive
excess above degree two on deleted vertices is $o(n)$, bounded
by the total deficit below two. Remove from those trees all
vertices of original degree different from two, all attachment
vertices and all unmarked degree-two vertices. These removed
vertices number $o(n)$ and have total original degree $o(n)$.
What remains consists of $o(n)$ paths, each of order below 120
by the short-run bound. This proves the peeling assertion. In
particular all but $o(n)$ degree-two vertices of $K$ are marked:
at most $o(n)$ vertices lost an incident edge in peeling.

## Distinguishing contacts on a single block

Choose a cyclic numbering from 1 on each block. Associate to
each marked vertex the number of its contact. We use a countable
list of colors, one for each positive integer, and one further
color for numbers escaping to infinity. This lets us apply
the stationary argument with no uniform bound on block lengths.

Use the uniform directed-edge law on $K$, which has denominator
$2|E(K)|$ between a positive multiple of $n$ and $4n$.
Take a subsequence on which the probability of each fixed
contact number $i$ tends to $p_i$. Along a further subsequence
choose integers $h_j\to\infty$ slowly enough that
$$
  \sum_{i=1}^{h_j}|\Pr(\text{contact number }i)-p_i|\to0 .
$$
This follows by diagonal selection on each finite initial sum.
Keep individual colors up to $h_j$ and assign the remaining
numbers the single color $*$. This rule is applied only at
marked vertices. In the limiting law all marked positions
have a color almost surely. Indeed the probability of an
individual number greater than $k$ and at most $h_j$ is
bounded in total by $\sum_{i>k}p_i+o(1)$, tending to zero as
$k\to\infty$. Equivalently include the mark flag and the
countably many color indicators in the compact product of labels.

For every fixed dyadic $P\ge4$, on sufficiently late graphs no
two positions with one common color in $K$ are joined by a
simple path in $K$ of length $P-2$. Extending to the contacts
would give a dyadic cycle for coincident ends or a forbidden
cross link avoiding $S$. Distinct ends on the same block are
impossible for an individual number. For color $*$ a same-block
link would force $b\le2P$ by the shorter arc exchange, whereas
$b>h_j$. Only fixed $P$ is needed here.

## Stationary contradiction

Take the stationary walk on $K$ as in
[sections 3–5](README.md#3-the-stationary-walk-and-its-branch-times).
The first subsequential limit now tracks the colors, mark
flag, branch flag, and bounded walk coordinates for every
color indicator. **Every** run of 120 consecutive positions
in the limit has a branch almost surely. Indeed the walks
of this fixed length are simple for sufficiently large $M$
by girth, unmarked degree-two vertices have total stationary
probability $o(1)$, and no marked run of this length exists.
The same conclusion holds simultaneously at all integer times.
Hence the gcd $d$ of the differences of branch times exists
and belongs to $\{1,\ldots,120\}$. Future visits determine it
and the common residue, exactly as in section 3.

For a fixed color use its indicator as $f$ and $r=1$ in
sections 4 and 5. The only ingredients of the argument there
are the stationary transition law, girth tending to infinity,
the absence of paths between equal colors of each fixed length
$2^a-2$ on sufficiently late graphs, and recurrence of the branch
times. Thus for any $d_0\le120$ and any residue $q$ occurring
infinitely often among $2^a-1$ modulo $d_0$,
$$
             \mathbb E[f(X_0)1_{H(d_0,q)}]=0 .
$$
Indeed choose those exponents for the second limit, taking
$t=2^a-1$ in equation (4) there. The common residue of branch
times after shifting the origin back by $t$ is $q$ when it
was zero. This argument uses the same first limit for every
color. Summing over colors shows that position zero cannot
be marked on $H(d_0,q)$, up to a null set. By stationarity
the exclusion holds at every position relative to that position's
origin.

For $d_0>1$ some such $q$ is nonzero. If $2^a\equiv1$ eventually
then subtracting consecutive powers would give $1\equiv0$.
On any trajectory with $d=d_0$, shift the origin by one of
$0,\ldots,d_0-1$ to make the branch residue $q$. This is a
degree-two position, hence marked almost surely, a contradiction.
For $d=1$ the exclusion of residue zero forbids **every** mark.
But this too is impossible: at least $|W|-o(n)$ distinct marked
vertices survive in $K$, each with at least two incident edges.
They have a positive fraction of stationary mass. This completes
the proof.
