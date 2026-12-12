# Joint bounds from path lengths on opposite sides of a cut

This is a written argument for finite simple graphs. It gives upper
bounds on simultaneous witnesses, a restriction at small cuts, and
a [limitation of these methods](BARRIER.md). There is no classification
or Lean claim here.

Let $M$ be a matching cut between two sides $X$ and $Y$. Assume that
**no dyadic simple cycle crosses this cut**, where dyadic means a length
$2^k$ with $k\ge2$. This local assumption is weaker than forbidding
all dyadic cycles. We will indicate where global minimality is required.
A matching cut automatically avoids triangle edges by parity.

## Simple paths and their pairings

Fix a nonempty even subset $R\subseteq M$ of size $w$, to be the
exact set of crossing edges of a cycle. On each side the cycle gives
$w/2$ pairwise vertex-disjoint simple paths pairing the endpoints of
$R$ on that side. Label each endpoint by its crossing edge. Write
$\pi,\rho$ for the resulting pairings of $R$. Use only pairs of
pairings whose union is connected, retaining parallel pairing edges
when $w=2$.

Let $A$ be the set of possible **total lengths** of path systems on
$X$ with pairing $\pi$, and $B$ the analogous set on $Y$ with pairing
$\rho$. Systems may visit endpoints of untraversed edges of $M$.
Every system on one side can be combined with every system on the
other. Indeed each union with $R$ is 2-regular on the vertices used,
and connected by the pairing condition, hence a simple cycle. Thus
$$
 (A+B+w)\cap\{2^k:k\ge2\}=\varnothing. \tag{1}
$$
In particular one must never sum lengths of paths on the same side
without checking their disjointness.

When a subset $S\subseteq M$ is contracted, a positive-gap witness
of this type has $r=|R\cap S|>0$ and length $P+r$ with $P=2^k\ge4$
and $r<P$. Its two path totals satisfy
$$
 a+b=P+r-w,\qquad a\in A,\ b\in B . \tag{2}
$$
No edge in $S\setminus R$ may have both endpoints on the cycle, since
such an edge would be a selected chord. Forgetting this last check can
only enlarge the set of candidate records. In contrast (1) applies
to **all** combinations, even those with a chord.

## A bound for a fixed gap

For one power $P$ reflect the second set of totals into
$Z=P-w-B=\{P-w-b:b\in B\}$. Then (1) gives $A\cap Z=\varnothing$.
Equation (2) says $a=z+r$ with $z\in Z$. Thus all realized left
totals $a$ for this gap lie in $A\cap(Z+r)$. No two can differ by
$r$. A stronger exclusion is
$$
 a-a'\ne P+r-Q\qquad\text{for every power }Q\ge4
$$
for any two such totals in either order. Indeed replacing the left
system of total $a$ by the one of total $a'$ while retaining the right
one would give length $Q$. In particular a realized $a$ cannot have
$a-r\in A$, and the same applies to its partner $b$ in $B$.

For an explicit bound the possible left totals lie in the integer interval
$$
 I=[w/2,\ |X|-w/2] \cap [P+r-w-(|Y|-w/2),\ P+r-w-w/2].
$$
The endpoints follow by counting vertices in disjoint paths. Shorter
intervals may be used if known. If $n_j$ counts the members of $I$
in residue class $j$ modulo $r$, then the number of possible **distinct
pairs of totals** is at most
$$
 \sum_{j=0}^{r-1}\left\lceil n_j/2\right\rceil .
$$
Indeed successive members in each residue class conflict. For instance
with $r=2$ and 20 consecutive candidate values this leaves at most 10.
This does not bound the number of paths having the same length.

## A common upper bound for several gaps and selections

The exclusions can be imposed jointly, even with just outer estimates
$A^+\supseteq A$ and $B^+\supseteq B$. Keep $R,\pi,\rho,P$ fixed.
Let $D$ consist of the positive gaps below $P$ offered by the selections
under consideration. Put $Z^+=P-w-B^+$. On the integers of
$A^+\cup Z^+$ draw directed arcs
$$
 z\longrightarrow a \quad(z\in Z^+,\ a\in A^+,\ a-z\in D),
$$
giving the arc label $a-z$. Additional necessary tests may delete
arcs. For instance a choice $S$ realizing this label must satisfy
$P\le |V(G)|-|S|$.

The distinct pairs of totals in **all** these witnesses fit into a
single directed cut, with $Z$ on the source side and $A$ on the target
side. So their number is at most the maximum number of arcs in any
directed cut. The number of realized gaps is at most the maximum
number of **different labels** in such a cut. Using a different
partition for each gap could lose this restriction. For even gaps,
if $N_0,N_1$ count the even and odd vertices respectively, a quick
upper bound on the number of arcs crossing in the prescribed direction
is
$$
 \left\lfloor N_0^2/4\right\rfloor+
 \left\lfloor N_1^2/4\right\rfloor.
$$
Within each parity class it is at most the product of the numbers of
vertices on the two sides of the partition. One may keep additional
conflicts between arcs for different powers using (1).

Here is how to compare with the [layer lower bound](../../boundary006/global/README.md).
Suppose $M$ is partitioned into disjoint matching cuts $M_1,\dots,M_d$.
Use all unions of blocks of sizes in some
$J\subseteq\{1,\ldots,d\}$, where size means the number of selected
blocks. Take the maximum distinct-label bound above and sum it over
$R,\pi,\rho,P$. This upper-bounds the number of distinct witness rows
available on those layers, because a row has entries $|R\cap M_i|$
and target $r$, determined by $R$ and the arc label. Duplicate rows
only increase this upper bound. If the result is below $|J|$, a
single union on one of these layers escapes all positive-gap witnesses.
Indeed if each choice had a witness, the polynomial and Hall argument
would force at least $|J|$ rows. A globally minimum counterexample of
minimum degree at least three cannot have such a shortage, by the
[contraction theorem](../../../docs/CONTRACTION.md).

## Shortest crossing cycles at two- and three-edge cuts

Here is a consequence without any finite search. In a **globally
minimum-order counterexample** let $M$ have size two or three.
Each crossing cycle then uses exactly two cut edges. For each pair
$i,j$ of links, collect its possible crossing lengths $L_{ij}$.
Precisely
$$
 L_{ij}=2+A_{ij}+B_{ij},
$$
where $A_{ij},B_{ij}$ are the simple path lengths between the
corresponding two terminals on their respective sides.

Assume that every nonempty $L_{ij}$ is an integer interval. This
holds, for instance, if each nonempty terminal spectrum on either
side is an interval. Denote its minimum by $m_{ij}$, equal to two
plus the sum of the two ordinary distances on the two sides.
Then the following are necessary.

* Every link $i$ is in some pair with $m_{ij}=P+1$ for a dyadic $P$.
* Some pair has $m_{ij}\in\{Q+1,Q+2\}$ and $Q+2\in L_{ij}$ for
  a dyadic $Q$.

For the first assertion contract only $i$. Its witness must be a
crossing cycle of length $P+1$. If the interval started earlier, it
would contain the forbidden $P$. For the second contract all of
$M$. A witness now crosses twice and has length $Q+2$. The same
interval argument gives the stated alternatives.

Consequently a two-edge matching cut with interval spectra is excluded
whenever the two terminal distances have the **same parity**. More
precisely its shortest crossing cycle must have length $P+1$ and its
interval must also contain $P+2$ for that same $P$, since an interval
avoiding dyadic lengths cannot run across a power. For three links,
the two sides must disagree on the parity of the distance for at least
two terminal pairs. Indeed at least two pairs are needed to cover the
three links. Pairs with no path on a side cannot help. These are
exclusions for global minimum counterexamples. The interval assumption
does not follow from minimum degree alone.

There is also a direct sufficient condition for an actual cycle,
without minimality. For any pair of crossing edges suppose the two
sides each supply all simple terminal path lengths from $a$ through
$2a$ and $b$ through $2b$, respectively, for positive integers $a,b$.
Then every integer length from $m=a+b+2$ through $2m-2$ occurs.
For $m\ge4$ the least power of two at least $m$ is at most $2m-2$,
as is seen by considering the preceding power if $m$ is not itself
dyadic. The same proof works for step-two progressions with **even**
$a,b$, since their sums cover each even number in this interval.
No paths on the two sides can intersect.
