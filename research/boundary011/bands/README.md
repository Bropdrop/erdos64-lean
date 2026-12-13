# Finding a common scale in a shortest-first packing

The [weighted argument](WEIGHTED.md) strengthens this first bound
to exponent two. Here we use the simpler fixed schedules.

Let $G$ be a finite nonempty simple graph of order $n$, cubic except
possibly for one vertex of degree two. Write $g$ for its girth.
Remove a shortest remaining cycle until no cycle remains. Ties are
arbitrary. For a real cutoff $L$ let $F(L)$ count the **vertices**
in the removed cycles of length at most $L$.

**Packing bound.** Suppose $G$ has no simple cycle of power-of-two
length at least four. For $L\ge g\ge e^{120}$ we have
$$
 \frac{F(L)}n
 < \frac{6001q}{g}
       \left(\frac{2\ln L}{\ln g}\right)^a,
 \qquad q=\frac{13}3,\qquad a=\frac{\ln q}{\ln(4/3)}.             \tag{1}
$$
The girth threshold in this convenient finite version is very large.
The proof gives a separate finite test at smaller girths as well.

**Consequence for high girth.** Suppose $F(L)\ge\delta n$ for a
fixed $\delta>0$ and $L=O((\log\log n)^2)$. Then a dyadic-free
graph in this degree class satisfies
$$
 g=O\!\left(\left(\frac{\log\log\log n}
                            {\log\log\log\log n}\right)^a\right).     \tag{2}
$$
The [uniform packing bound](../DENSITY.md#uniform-consequences-for-every-choice-of-anchors)
provides this hypothesis for every such graph when $n\ge2^{17}$,
with $\delta=2^{-18}$.
This is a written proof. The packing hypothesis and the girth
calculation are separate, so a better cutoff or larger guaranteed
packing can be substituted directly.

## The finite test

In a band of integer lengths $[m,H]$, write $A=F(m-1)$,
$W=F(H)-A$, and $R=n-A-W$. Take
$$
 1\le p\le m/1000,\quad B=\lceil H/m\rceil,\quad
 J=\lceil300\log_2 H\rceil,\quad P=1400B+1,\quad K=1000BJP.
$$
Suppose $m\ge10^8KB$. For $W>0$ the following is sufficient to
force a dyadic cycle.
$$
             A+1+(W+A+3R)/p\le 0.30W.                              \tag{3}
$$

Indeed the [nonbacktracking flow](../scales/FLOW.md) supplies symmetric
routes with total directed weight at least $0.70W$, each corner carrying
at most one. Keep the undirected weights, of total at least $0.35W$.
Repeatedly delete any block of length $M$ having incident weight
strictly less than $0.35M$, removing its incident routes. If all blocks
were removed, each weight would be charged once and the total charge
would be strictly below $0.35W$. Thus a nonempty family survives, with
at least $0.35M$ distinct active corners in each retained block.
All the geometric and intersection bounds of the flow argument
continue to hold. The [turn rule](../scales/RANGES.md) and
[return argument](../scales/RETURNS.md) now apply. This uses the
active-corner bound without a lower bound in each alternating class.

In particular if there is no dyadic cycle, **every** such band obeys
$$
 F(H)<qF(m-1)+(q-1)(1+3n/p).                                  \tag{4}
$$
Indeed (3) must fail, also when $W=0$, and $W+A+3R\le3n$.
One can use (4) successively at any eligible integer endpoints with
no asymptotic estimates.

## Keeping the full exponent

To iterate (4) begin at $m_0=g$. For $x_i=\ln m_i$ use
$$
 H_i=\left\lfloor\frac{m_i^{4/3}}{(10^{18}x_i)^{1/3}}\right\rfloor,
 \qquad m_{i+1}=H_i+1,\qquad p_i=\lfloor m_i/1000\rfloor.
$$
For $x_i\ge120$ we have $H_i\ge m_i$ and $m_{i+1}\le m_i^{4/3}$.
With $m=m_i,H=H_i$ one has $B\le2H/m$, $J\le600x_i$,
$P\le1401B$. Hence
$$
 10^8KB\le10^{11}\cdot600\cdot1401\cdot8\,x_i H^3/m^3\le m.
$$
Thus all bands are eligible. The use of adjacent bands matters
because the earlier mass at the next step is exactly $F(H_i)$.

Writing $A_i=F(m_i-1)$, we have $A_0=0$ and $p_i\ge g/2000$.
Induction in (4) gives for each $s\ge1$
$$
 A_s<(q^s-1)(1+6000n/g)\le6001q^s n/g.                         \tag{5}
$$

The logarithmic correction in $H_i$ need not reduce the growth
factor $4/3$ in the exponent. Set $f(x)=x-\ln x-50$.
For $x\ge120$ we have $x/2\le f(x)\le x$. By the floor and the
additional one at the start of the next band,
$$
 \tfrac43 x_i-\tfrac13(\ln x_i+\ln10^{18})\le x_{i+1}\le\tfrac43 x_i .
$$
Inserting the lower bound in the linear term of $f$ and the upper
bound in its logarithm gives
$$
 f(x_{i+1})\ge \tfrac43 f(x_i)+
     (50-\ln10^{18})/3-\ln(4/3)\ge \tfrac43 f(x_i).
$$
For the least $s$ with $m_s>L$ we therefore have
$$
 (4/3)^{s-1}\tfrac12\ln g\le f(x_{s-1})\le\ln L.
$$
As $F(L)\le A_s$, (5) proves (1).

Finally $F(L)\ge\delta n$ in (1) implies
$g^{1/a}\ln g=O_\delta(\ln L)$. For $y=g^{1/a}$ and
$z=\ln L$ this reads $y\ln y=O_\delta(z)$. Either $y\le\sqrt z$
or $\ln y>\tfrac12\ln z$, both giving $y=O_\delta(z/\ln z)$
for large $z$. With the indicated polylogarithmic cutoff this
proves (2), absorbing bounded girths into the constant.

The argument does not ensure a useful band for bounded girth.
Inequality (4) still allows a small initial mass to grow over many
successive bands, each too thin compared with its predecessors.
