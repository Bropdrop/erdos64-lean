# An explicit exponent for the odd part

This auxiliary calculation quantifies the original iterated-band proof
in [the odd-part argument](../ODD_PART.md). The main result does not
depend on it. All logarithms here are natural
unless a base is indicated. Write $\ln^{(i)}$ for the $i$-fold iterate,
with $\ln^{(0)}x=x$, and $\ln^*x$ for the least $i$ such that
$\ln^{(i)}x\le1$.

**Corollary.** Every sufficiently large finite simple graph $G$ of
order $n$ and minimum degree at least three contains a simple cycle
of length
$$
                 2^s u,\qquad s\ge0,\qquad
      u\text{ odd},\qquad 1\le u\le(\ln\ln n)^{1600/2^{\ln^*n}}.
$$
The threshold is extremely large. The bound on $u$ grows without
bound and does not force $u=1$.

## The uniform minimum

If $G$ has a dyadic cycle we are done. Otherwise use the same
uniform minimum $B$ as in [the main proof](../ODD_PART.md).
Among finite nonempty simple graphs of minimum degree three whose
uniform subdivision of length $2^a$ occurs in $G$ for some $a\ge0$,
minimize the order and then the number of edges. Write $N=|B|$
and $g$ for the girth of $B$. The desired bound follows from the
same bound on $g$, since the image of a shortest cycle is a simple
cycle of length $2^a g$.

We use the [high-vertex estimate (6)](../HUBS.md#enlarge-the-set-of-high-vertices)
with order $N$. To recall why it applies, high vertices are independent
by edge minimization, and every nonempty proper subgraph has a vertex of degree
at most two by minimality. In particular $2|E(B)|\le4N$, by peeling
after first deleting a cubic vertex. The auxiliary graphs of
equal-length paths in the high-vertex proof have no nonempty subgraph
of minimum degree three. Such a subgraph would have a uniform dyadic
subdivision in $B$. Composing with the given subdivision in $G$ would
contradict order minimality.
All other steps of that estimate use only these properties, the
degree conditions and the absence of dyadic cycles in $B$.

## A uniform bound on small sets

Fix a real parameter $e^{100}\le v\le g$. For any set $U$ with
$|U|/N\le e^{-v}$ we have
$$
             \frac1N\sum_{x\in U} d_B(x)
                   \le 2\cdot10^{12}\frac{\ln v}{v}.             \tag{1}
$$
To check the constants, put $K=10^8$ and
$\alpha=10^{12}\ln(v)/v$. Then $0<\alpha\le1$ and
$g\ge8K/\alpha$. If the high vertices of $U$ have total degree
at least $\alpha N$, (6) there gives
$$
      v<\ln(48KP/\alpha^2)+b\ln(1+4P)
$$
where $P$ is the least power of two at least $4K/\alpha$ and
$b=\lceil 8K/\alpha\rceil$. But $P\le v$,
$b\le v/(1000\ln v)$ and $\alpha\ge1/v$. Thus the right side
is at most $4\ln v+v/500<v$. Adding the contribution at most
$3e^{-v}N$ of the other vertices proves (1).

## One logarithm per band

Use a shortest-first packing in $B$. Set $m_0=g$ and, for $i\ge0$,
$$
 H_i=\left\lfloor\frac{m_i^2}{10^{25}\ln m_i}\right\rfloor,
 \qquad m_{i+1}=H_i+1,\qquad
 p_i=\left\lfloor\frac{m_i}{10^4\log_2 H_i}\right\rfloor .
$$
It suffices in this section to consider $\ln^* g\ge6$.
The band estimates are
$$
 H_i\ge m_i,\qquad m_i\ge10^{12}\sqrt{H_i\log_2 H_i},\qquad
 p_i\ge\frac{m_i}{60000\ln m_i},\qquad
 \ln m_i\ge2^{i-1}\ln g.                                         \tag{2}
$$
Indeed with $x_i=\ln m_i$, the denominator in $H_i$ is at least
two and at most $m_i/4$ for $x_i\ge160$. Thus
$2x_i-25\ln10-\ln x_i\le x_{i+1}\le2x_i$.
Since $\ln x_i\le\ln x_0+i\ln2$, dividing the lower estimates by
$2^{i+1}$ and summing yields
$x_i/2^i\ge x_0-25\ln10-\ln x_0-\ln2\ge x_0/2$.
The other estimates follow from $\log_2 H_i\le2x_i/\ln2$ and
rounding down by at most a factor of two in $p_i$.

Let $U_i$ be the packed vertices on cycles shorter than $m_i$,
and $a_i=|U_i|/N$. If $a_i\le e^{-v}$ with $e^{100}\le v\le g$,
then
$$
                       a_{i+1}\le10^{13}\frac{\ln v}{v}.           \tag{3}
$$
Indeed $B-U_i$ has girth at least $m_i$, interpreting a forest as
having infinite girth. Apply the [wide-band test](../forest/WIDE.md)
to $D=U_i$ and the blocks in the next band. With $b_i$ edges across
this cut, the absence of a dyadic cycle gives
$$
            0.28(a_{i+1}-a_i)\le b_i/N+1/N+4/p_i,
$$
also when the band is empty. Use (1), (2), $N\ge g\ge v$ and
the decrease of $\ln x/x$ on $[v,\infty)$ to get (3).

Put $k=\ln^*g$, $s=k-5$ and $z_i=\ln^{(i)}g$ for $0\le i\le s$.
All $z_i>2e^{100}$ since $\ln^*(2e^{100})=4$. We claim
$$
                         a_i\le e^{-z_i/2}\quad(0\le i\le s).
$$
This holds initially since $a_0=0$. For the step take $v=z_i/2$
in (3). For $x\ge2e^{100}$ we have $2\cdot10^{13}\ln x\le\sqrt{x}$
by checking the left endpoint and monotonicity of $\sqrt{x}/\ln x$.
Hence $a_{i+1}\le z_i^{-1/2}=e^{-z_{i+1}/2}$, as claimed.

## Comparing with the forced packing

For the cutoff $L_0(N)$ of [the density theorem](../DENSITY.md#uniform-consequences-for-every-choice-of-anchors),
we must have $m_s\le L_0(N)$. Otherwise $U_s$ contains the entire
shortest-first packing through $L_0(N)$. Its nonempty complement
therefore has deficit greater than $2^{-16}(N-|U_s|)$.
Since the minimum degree of $B$ is at least three, the deficit
is at most the cut size. Yet (1) with $v=e^{100}$ bounds the cut
by $2\cdot10^{14}e^{-100}N$, a contradiction. By (2) we have proved
$$
                  \ln g\le \frac{64\ln L_0(N)}{2^{\ln^*g}}.       \tag{4}
$$

Finally put $y=\ln\ln\ln n$ and take $n$ sufficiently large.
As $N\le n$ and $L_0(N)=O((\ln\ln N)^2)$ we have
$\ln L_0(N)\le3y$, allowing also bounded $N$. If $g\ge y$
then $\ln^*g\ge\ln^* y=\ln^* n-3$ and eventually $\ln^*g\ge6$.
Equation (4) gives $\ln g\le1536y/2^{\ln^* n}$.

If $g<y$, use $\ln^* y\le\log_4 y+3$ for $y\ge16$. Indeed
$\ln x\le x/4$ for $x\ge16$ and $\ln^*16=3$. Thus
$2^{\ln^* n}\le64\sqrt y$, so $\ln g<\ln y\le64y/2^{\ln^* n}$.
These bounds give the asserted exponent, including when the
minimum $B$ stays bounded.
