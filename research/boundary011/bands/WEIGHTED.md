# A quadratic bound on the girth in the third iterated logarithm

Let $G$ be a nonempty finite simple graph of order $n$, cubic except
possibly for one vertex of degree two. Write $g$ for the girth. Run
the greedy packing that always takes a shortest remaining cycle.
Use $F(L)$ for its number of covered **vertices** through length $L$.

**Theorem.** If $G$ has no simple cycle of power-of-two length at least
four, then for $L\ge g\ge e^{160}$,
$$
 \frac{F(L)}n < \frac{120000}{g}
                  \left(\frac{\ln L}{\ln g}\right)^2 .              \tag{1}
$$
Consequently, as $n$ grows, every such graph has
$$
       g=O\!\left(\left(\frac{\log\log\log n}
                                {\log\log\log\log n}\right)^2\right).
                                                                    \tag{2}
$$

This written proof uses the [weighted turn and return argument](../scales/WEIGHTED.md)
in place of the fixed-length schedules in the [first recurrence](README.md).
Wider bands reduce the number of times we pay for earlier collisions.
Varying the required fraction of active corners keeps the cumulative
loss within a constant factor of four per band.

## Finite criterion with a variable density

Let $j\ge1$ be an integer and take integers $m,H,p$ with
$$
   m\le H,\qquad 1\le p\le\frac{m}{1000j^2},
   \qquad m\ge10^{12}j^6\sqrt{H\log_2 H}.
$$
As before set $A=F(m-1)$, $W=F(H)-A$, $R=n-A-W$. Put
$$
 \lambda_j=\frac13+\frac{1}{60j^2},\qquad
 q_j=1+\frac{1}{1-2\lambda_j}=4+\frac{3}{10j^2-1}.
$$
A dyadic-free graph satisfies
$$
              F(H)<q_j F(m-1)+(q_j-1)(1+3n/p).                   \tag{3}
$$
Indeed otherwise $W>0$ and
$A+1+(W+A+3R)/p\le (1-2\lambda_j)W$.
The [flow lower bound (2)](../scales/FLOW.md#symmetric-weights) supplies
at least $2\lambda_j W$ of directed weight between distinct blocks
of this band. Symmetry and the upper bound of one per corner are
unchanged. Delete blocks of length $M$ with incident undirected
weight strictly below $\lambda_j M$ until stable. Each deleted
weight is charged only once, so the initial undirected weight
$\ge\lambda_j W$ prevents complete deletion. The remaining blocks
have the required active fractions. Their routes retain the
pairwise spacing and intersection bounds from the flow argument.
The weighted theorem then forces a dyadic cycle, a contradiction.

## Consecutive bands

Start at $m_0=g$. At stage $i\ge0$ use $j=i+1$, $x_i=\ln m_i$,
and take
$$
 H_i=\left\lfloor\frac{m_i^2}{10^{25}j^{12}x_i}\right\rfloor,
 \qquad m_{i+1}=H_i+1,\qquad
 p_i=\left\lfloor\frac{m_i}{1000j^2}\right\rfloor .
$$
We verify for all $i$ that
$$
    2^{i-1}x_0\le x_i\le 2^i x_0,\qquad m_{i+1}\ge4m_i .       \tag{4}
$$
For the induction set $C=25\ln 10+\ln x_0$. Given the bounds on
$x_i$ (true initially), the log of the denominator in $H_i$ is at
most $C+13i\ln 2$ because $i+1\le2^i$. This is at most
$2^{i-1}x_0-\ln 4$ for $x_0\ge160$, first at $i=0$ and then
by comparing successive differences. Hence $m_{i+1}\ge4m_i$.
The denominator is also at least two, so
$$
        2x_i-C-13i\ln 2\le x_{i+1}\le 2x_i.
$$
Divide each such lower bound through the present step by $2^{i+1}$
at its respective index and sum. Since
$\sum_{k\ge0}2^{-k-1}=\sum_{k\ge0}k2^{-k-1}=1$, we get
$$
     x_{i+1}/2^{i+1}\ge x_0-C-13\ln 2\ge x_0/2.
$$
This proves (4). In particular $m_i\ge4^i g\ge j^2g$, so
$p_i\ge g/2000$. Also $\log_2 H_i\le2x_i/\ln 2$ and hence
$10^{24}j^{12}H_i\log_2 H_i\le m_i^2$. All bands qualify for (3).

Write $A_i=F(m_i-1)$ and $D=1+6000n/g$. Equation (3) gives
$A_{i+1}+D<q_{i+1}(A_i+D)$. Since $A_0=0$ and
$q_j\le4\exp(1/(12j^2))$, for $s\ge1$ we obtain
$$
 A_s < D \prod_{j=1}^s q_j
       \le e^{1/6}4^sD < 7500\cdot4^s n/g,
$$
where $\sum_{j\ge1}j^{-2}\le2$ follows by integral comparison.
Take the least $s$ with $m_s>L$. By (4),
$2^{s-2}\ln g\le x_{s-1}\le\ln L$.
Since $F(L)\le A_s$, this proves (1).

## Substitution of the forced packing

In the [uniform density theorem](../DENSITY.md#uniform-consequences-for-every-choice-of-anchors)
the shortest-first packing through $L_0=O((\log\log n)^2)$
has $F(L_0)\ge2^{-18}n$ for $n\ge2^{17}$. In particular $g\le L_0$.
Thus (1) gives $\sqrt g\ln g=O(\ln\ln\ln n)$, absorbing the bounded
girth case. Put $z=\ln\ln\ln n$ and $y=\sqrt g$. Either
$y\le\sqrt z$ or $\ln y>\tfrac12\ln z$. In both cases
$y=O(z/\ln z)$, proving (2).

This forces a useful band at sufficiently high girth without assuming
that most vertices already lie on cycles at a common scale. For
smaller girth (3) still permits the earlier mass to dominate a band.
The proof has no conclusion for arbitrarily large degrees.
