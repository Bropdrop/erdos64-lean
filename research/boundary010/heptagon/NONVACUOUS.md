# The local hypothesis holds for typical large cubic graphs

For even $n$ tending to infinity use $b,c,h,K,D,s$ from
[the extraction theorem](EXTRACTION.md) and put
$\varepsilon=1/(10^5 K)$. With probability tending to one, a
uniform labelled simple cubic graph on $n$ vertices satisfies
$$
 e(X)\le (1+\varepsilon)|X|+s
 \qquad\text{for every }|X|\le4D.
$$
Thus there are cubic graphs of every sufficiently large even order
meeting the hypotheses, including $n\ge h$ and zero degree deficit.
The verification uses no conclusion about dyadic cycles.

## Counting dense sets

Use the configuration model with three distinguishable half-edges
at each vertex and a uniform perfect pairing of all $3n$ half-edges.
For this calculation count loops and parallel edges with their
multiplicities. Fix a set $X$ of $x$ vertices, where $1\le x\le4D$,
and put $t=\lfloor(1+\varepsilon)x+s\rfloor+1$.
A violation requires at least $t$ pairs among the $3x$ half-edges.
If $2t>3x$ this is impossible. Otherwise there are
$$
 \binom{3x}{2t}\frac{(2t)!}{2^t t!}
 \le \left(\frac{9e x^2}{2t}\right)^t
 \le \left(\frac{9e x}{2}\right)^t
$$
choices of $t$ specified disjoint pairs. Each occurs with probability
$$
 \prod_{i=1}^t\frac1{3n-2i+1}\le(2n)^{-t},
$$
since $4D=o(n)$ and hence $2t\le3x\le n$ for large $n$.

Taking a union bound over the sets of size $x$, the probability of
a violation at that size is at most
$$
 \left(\frac{en}{x}\right)^x
 \left(\frac{7x}{n}\right)^t
 \le \left[7e\left(\frac{28D}{n}\right)^\varepsilon\right]^x
 =:\rho_n^x .
$$
Here $t\ge(1+\varepsilon)x$ and $28D/n<1$ for large $n$.
We have $K=O(\log\log n)$ and
$D=O((\log n)^3(\log\log n)^3)$.
Consequently $\varepsilon\log(n/(28D))\to\infty$, so
$\rho_n\to0$. Summing over all positive sizes up to $4D$ gives
a bound $\rho_n/(1-\rho_n)=o(1)$.

## Conditioning on simplicity

The simplicity probability in this model tends to $e^{-2}$.
Here is a direct verification. Count as forbidden events each
specified loop and each specified pair of parallel edges between
two distinct vertices. There are $3n$ possible loop events and
$18\binom n2$ possible parallel-pair events. Let $W$ count the
events occurring. Then $W=0$ exactly for simple graphs.

For fixed $j$, the expectation of the falling factorial
$(W)_j=W(W-1)\cdots(W-j+1)$ sums the probabilities of ordered
$j$-tuples of distinct events. For any fixed pattern of $a$ loop
events and $j-a$ parallel-pair events, the tuples on disjoint vertex
sets contribute
$$
 (1+o(1))\,
 (3n)^a(9n^2)^{j-a}(3n)^{-a-2(j-a)}
 =1+o(1).
$$
Indeed each choice excludes only boundedly many vertices from
subsequent choices, and the probability of specifying a bounded
number $q$ of disjoint pairs is $(1+o(1))(3n)^{-q}$.

In a compatible tuple the only possible overlap of distinct events
is between parallel-pair events on the same two vertices, since a
vertex has only three half-edges. Such an overlap specifies all
three parallel edges. Thus an overlapping compatible tuple on $v$
vertices specifies at least $v+1$ pairs. For fixed $j$ there are
$O_j(n^v)$ such tuples and their total contribution is $o(1)$.
It follows that $\mathbb E (W)_j\to 2^j$. The inclusion-exclusion
bounds truncated at consecutive even and odd orders now give
$\Pr[W=0]\to\sum_{j\ge0}(-2)^j/j!=e^{-2}$.

Conditioning on simplicity therefore still gives probability $o(1)$
for a violation. Every labelled simple cubic graph is represented
by exactly $(3!)^n$ pairings, giving the asserted uniform law.
