# Girth at every fixed maximum degree

Let $G$ be a nonempty finite simple graph on $n$ vertices of total
degree deficit from three at most one and maximum degree at most
$\Delta$, with $\Delta\ge3$. Write $g$ for its girth. Remove a
shortest remaining cycle repeatedly, breaking ties arbitrarily.
Let $F(L)$ count the **vertices** covered by the cycles of length
at most $L$. Put
$$
              Q=3\Delta-5,\qquad a=\log_2 Q.
$$

**Theorem.** If $G$ has no simple cycle of length $2^k$, $k\ge2$,
then for $L\ge g\ge e^{160}$,
$$
             \frac{F(L)}n <
        \frac{10^4 Q^2}{g}\left(\frac{\ln L}{\ln g}\right)^a .       \tag{1}
$$
In particular for every fixed $\Delta$ a dyadic-free graph in this
class satisfies
$$
          g=O_\Delta\!\left(
                 \left(\frac{\log\log\log n}
                            {\log\log\log\log n}\right)^a\right).
                                                                    \tag{2}
$$
The exponent specializes to two at $\Delta=3$. The constants and
girth threshold in the finite version are large. This argument does
not need minimality, a partition into cycles or an external
large-girth theorem.

The proof uses [the length-sensitive turn rule](../scales/WEIGHTED.md)
and [transit through high-degree corners](../forest/TRANSIT.md).
The new step is to discard a small mass of routes following
prescribed segments. This lets us use route length proportional to
the lower scale in each band, even though the
[direct shortcut estimate](../forest/WIDE.md) controls only
shorter paths.

## A band test

Take integers $j\ge1$, $m\le H$ and $p\ge1$ satisfying
$$
       3\le m,\qquad
       p\le m/(1000j^2),\qquad
       m\ge10^{12}j^6\sqrt{H\log_2 H}.
$$
Set
$$
       \lambda=1/3+1/(60j^2),\qquad
       \gamma=1/3-1/(20j^2).
$$
Delete a set $D$ leaving girth at least $m$, with $b$ edges from
$D$ to its complement. Suppose $G-D$ contains disjoint cycles,
called blocks, of lengths in $[m,H]$ with $W>0$ vertices in total.
We claim that
$$
                       b+1+2|E(G)|/p\le\gamma W                 \tag{3}
$$
suffices to force a dyadic cycle.

Put $l=\lceil\log_2 H\rceil$, $r=20l$ and $T=3r$. An exterior path here avoids all block edges but can
visit block vertices. Call a corner bad if it can reach another
corner of its own block by an exterior path in $G-D$ of length
at most $T$.

### Counting bad corners

Each block of length $M$ has fewer than $M/(240j^2)$ bad corners.
Indeed otherwise its union with one witness per bad corner has
at most $TM$ vertices and at least $M/(480j^2)$ more edges than
vertices. Every vertex has degree at least two there and each bad
corner degree at least three. Thus the edge density is greater than
$1+1/(500j^2T)$ edges per vertex. As in the
[chain and ball calculation](../forest/WIDE.md#few-corners-admit-a-short-shortcut),
a minimal induced subgraph exceeding this density has chains of
at most $500j^2T$ edges, and expanding a short cycle after suppression
gives a cycle of length at most
$$
       500j^2 T(2\lceil\log_2(4H^2)\rceil+1)<m .
$$
Indeed $l\ge 40$, $T=60l\le H$, and $l^3\le\sqrt H$ for
$l\ge40$ by induction using $H>2^{l-1}$. The displayed bound is
at most $500\cdot60\cdot7 j^2 l^2$, below $m$. This contradicts
the girth of $G-D$.

### Discarding routes that follow long prescribed segments

Launch the reversible terminal walks of
[TRANSIT](../forest/TRANSIT.md#a-reversible-walk-that-can-cross-the-proposed-blocks).
There is one new pendant terminal at each corner having an unused
incidence. After erasing the block edges, start one unit from each
terminal. Choose uniformly at each step among nonreverse edges.
Stop at the next terminal or at $D$. As before, the mass reaching
terminals in at most $p$ original steps is at least
$W-1-b-2|E(G)|/p$. Do not yet truncate at intermediate blocks.
Each surviving original path is simple by girth. Reversal preserves
its weight, including the transition probabilities at its ends.

Any two distinct corners $x,y$ on the same block have **at most one**
simple exterior path of length at most $3p$ between them in $G-D$,
since two would give a cycle of length at most $6p<m$. Use these
paths as a fixed list in both orientations. Delete every surviving
terminal path that follows any $r$ consecutive edges of a listed path,
in the listed direction. This deletion is symmetric since both
orientations are listed.

There are at most $WH$ ordered pairs of corners to test and at most
$3p$ segments per listed path. Fix a directed segment of $r$ edges.
The first directed edge carries at most one unit of mass **in total
over all times**, by the [directed-edge induction](../scales/FLOW.md#symmetric-weights).
For each history traversing it, every next prescribed transition
has conditional probability at most $1/2$, with at most one exception.
Indeed the original degree-two vertex can occur at most once on a
simple segment. At a block corner of original degree three, the only
forward choice after an original edge is the terminal, so such a
corner cannot be internal on the segment. At every corner of original
degree at least four there are at least two choices, including the
terminal. This bounds the mass traversing the prescribed segment by
$2^{-(r-2)}$, without conditioning on survival. Thus the directed
loss from these deletions is at most
$$
       12pWH\,2^{-r}<W/(120j^2),
$$
using $2^{-r}\le H^{-20}$, $p\le H$, $j^2\le H$ and $l\ge40$.

Also remove full paths with a bad endpoint. This loses at most
$W/(120j^2)$ in both directions together, since each corner sends
at most one unit and the weights are symmetric. By (3) the remaining
directed weight is at least
$$
                (1-\gamma-1/(60j^2))W=2\lambda W .
$$

### Why the surviving departures work

A full surviving route cannot return to its own block. Otherwise
it is a listed path, hence either starts at a bad corner or contains
a forbidden segment. Peel by full endpoints as in
[the wide-band proof](../forest/WIDE.md#directed-departures-after-peeling),
deleting blocks of incident weight less than $\lambda M$.
The undirected weight is at least $\lambda W$, so a nonempty family
remains. Take one outgoing path per surviving departure corner
and stop at the first subsequent retained block. It is a different
block, since an initial return to the same block would again be a
listed path and contain a forbidden segment unless the
starting corner is bad. Every
remaining block has at least $\lambda M$ such departures.

Routes from two distinct departure corners $x,y$ of one block
cannot meet internally. At a first meeting giving disjoint initial
segments, their union would be a listed path. Each initial segment
would have length below $r$ by the segment deletion, making $x$ bad.

Suppose now that routes from $x,y$ both meet the interior of one
specified route internally. Take each up to its first such hit.
Their initial segments and the intervening part of the specified
route form a **simple** listed path. Indeed the segments are
mutually disjoint by the preceding paragraph, and avoid the
intervening part up to their hits. Each of these three parts has length below $r$ since
it lies along a surviving route, and both orientations were tested.
Thus the listed path has fewer than $3r=T$ edges, contradicting goodness.

Finally for two blocks of lengths $M,N$ the
[diamond estimate](../forest/WIDE.md#applying-the-return-argument)
bounds the number of starting corners on the first leading to the
second by $8MN/m^2$. This only needs disjoint interiors, block
avoidance and girth at least $m$. All three requirements of the
[length-sensitive theorem](../scales/WEIGHTED.md) hold, proving
the band test.

## Iteration and the forced mass

Take the consecutive bands of [the cubic recurrence](WEIGHTED.md#consecutive-bands)
with $m_0=g$, $j=i+1$ and
$$
 x_i=\ln m_i,\qquad
 H_i=\left\lfloor\frac{m_i^2}{10^{25}j^{12}x_i}\right\rfloor,
 \qquad m_{i+1}=H_i+1,\qquad
 p_i=\left\lfloor\frac{m_i}{1000j^2}\right\rfloor .
$$
The estimates there give $p_i\ge g/2000$,
$m_i\ge10^{12}j^6\sqrt{H_i\log_2 H_i}$ and
$2^{i-1}\ln g\le x_i\le 2^i\ln g$. They use only the parameters,
so apply unchanged.

Write $A_i=F(m_i-1)$. Delete exactly the $A_i$ earlier vertices
to obtain girth at least $m_i$. Each of them has two neighbors
on its own deleted cycle, so $b\le(\Delta-2)A_i$. Also
$2|E(G)|\le\Delta n$. If there is no dyadic cycle, the failure
of (3) therefore implies
$$
 A_{i+1}<q_j A_i+(q_j-1)D_0,\qquad
 q_j=1+\frac{\Delta-2}{1/3-1/(20j^2)},\qquad
 D_0=\frac{1+2000\Delta n/g}{\Delta-2}.
$$
This strict inequality holds even for an empty band.
Since $D_0\le6001n/g$ and $q_j\le Q\exp(1/(5j^2))$,
iteration from $A_0=0$ gives
$$
       A_t<D_0\prod_{j=1}^t q_j
         \le 6001 e^{2/5} Q^t n/g < 10^4 Q^t n/g .
$$
Here $\sum_{j\ge1}1/j^2\le2$. For the least $t$ with $m_t>L$,
$2^{t-2}\ln g\le\ln L$. Thus
$Q^t\le Q^2(\ln L/\ln g)^a$. This gives (1).

For $n\ge2^{17}$ the
[uniform density conclusion](../DENSITY.md#uniform-consequences-for-every-choice-of-anchors)
gives a cutoff $L_0=O((\log\log n)^2)$ and, on the complement
of those $F(L_0)$ vertices, deficit greater than $2^{-16}$ times
the remaining order if nonempty. This deficit is at most
$1+(\Delta-2)F(L_0)$. It follows that
$F(L_0)\ge2^{-17} n/\Delta$. Substitution into (1) implies
$g(\ln g)^a\le 10^4 Q^2 2^{17}\Delta(\ln L_0)^a$ when $g$ is
above the stated threshold. For $z=\ln\ln\ln n$ and $y=g^{1/a}$
we have $y\ln y=O_\Delta(z)$. Either $y\le\sqrt z$ or
$\ln y>\tfrac12\ln z$, giving $y=O_\Delta(z/\ln z)$.
Bounded girths are absorbed by the constant. This proves (2).
