# An exact edge cost for all seven regions

The two eight-vertex regions have different pairs of endpoints
allowing three vertices. We can still price their turns exactly
by signed **incidence** values, including one negative value.
This extends the parity correction to the
[seven-region reduction](../obstruction/README.md).

Let $H=Q-v$ as there and $F$ the expansion. Write $n=|V(H)|$
and $m=|E(H)|$. At each site assign the following values $s$
to the incidences, ignoring the incidence toward $v$ when
summing over edges. The first entry at 7 or 15 is for the
singleton port. At $B$ use the port numbering in the reduction.
All high sites have value zero at each incidence.

| Site | Incidence values |
|---|---|
| 1 or 3 | $0,0,0$ |
| 7 | $4,0,0$ |
| 15 | $12,4,4$ |
| $K$ | $2,2,2$ |
| $A$ | $3,3,3$ |
| $B$ | $-1,3,3$ |

Set $c_e=2-s_{u,e}-s_{w,e}$ at $e=uw$, $W_e=|c_e|$,
$N=\{e:c_e<0\}$ and $S=\sum_{u,e\ni u}s_{u,e}$ counting
incidences in $H$. Let $T$ be the odd vertices of $N$.
At each degree-two vertex of $H$ in $T$ take the unique
incident edge outside $N$. Write $L$ for the sum of their
weights with multiplicity. Thus $0\le L\le12$.

**Finite theorem.** If $F$ has no simple dyadic cycle and
$N\ne\varnothing$, then
$$
                        S+W(N)\le 2m+L-12.                     \tag{1}
$$
The graph can have arbitrary degrees. Also the edges with
$c_e\le0$ induce no cycle, meaning the graph on this edge
set is a forest.

For any turn with interval $[a,b]$ the pair of entries used
satisfies $2-s_i-s_j=2(2a-b)$. This follows directly from the
[seven path spectra](../obstruction/README.md#seven-exact-regions).
For example at $B$ the pair $2,3$ has cost $-4$ and both
other turns cost zero. Hence every cycle in $H$ has signed
cost twice the earlier expression, and must cost at least
six. This proves the forest claim.

Use the [same fractional correction](README.md#a-fractional-parity-correction)
at $T$, which depends only on the cut structure of $H$.
A random $T$-join $J$ has each edge probability at most
one third plus a third per request in the definition of $L$.
The symmetric difference $C=N\mathbin{\triangle}J$ is even.
If it is decomposed into $k(C)$ simple cycles, then
$$
 6\mathbb E k(C)\le\mathbb E c(C)
 \le\frac{W(E(H))+L}3-W(N)
 =\frac{2m-S-W(N)+L}3 .
$$
Every edge of $N$ belongs to $C$ with probability at least
two thirds. This proves (1). Zero-weight edges cause no
problem. The [polynomial matching test](README.md#finding-an-actual-cycle-in-polynomial-time)
with threshold four instead of two finds a cycle violating
the cost bound whenever (1) fails with $N$ nonempty.
Indeed cost is even on each cycle, and the decomposition
of any nonempty even set of cost at most four must contain
a cycle of cost at most four. Its lift hits a power.

## A uniform improvement

Assume the expansion $F$ has 3-connected completion by a
center at the three ports, as in the reduction. Under each
of the [uniform gap hypotheses](IRREGULAR.md#parity-correction-with-arbitrary-degrees)
on $F$ or $Q$, there are $\eta>0,n_0$ such that dyadic
avoidance with $n\ge n_0$ implies
$$
                        S+W(N)\le2m-\eta n.                    \tag{2}
$$
The hypotheses are planarity of $F$, a fixed maximum degree
bound on $Q$, or the stated deleted-set property together
with the proper induced deficit condition. The constants
may depend on the degree bound in the second option.

Here are the changes needed in the [proof for arbitrary
degrees](IRREGULAR.md). Each site is still connected with
at most 15 vertices, each internal maximum degree at most
four, with three distinct degree-two ports at every
nonsingleton site. The 3-connected completion is assumed.
Thus all the hyperfiniteness and path exclusions used there
continue to apply. In particular the upper degree bound
on the expansion is at most the larger of four and the
core bound in the bounded-degree argument.

Suppose instead $S+W(N)\ge 2m-o(n)$ along a growing
dyadic-free sequence. To see that $|N|=\Omega(n)$ even
though some weights vanish, use the forest assertion.
At least $m-n+1\ge(n-1)/2$ edges have positive cost.
Hence
$$
 (n-1)/2\le W(E(H))=2m-S+2W(N)\le 3W(N)+o(n).
$$
Each weight is at most 22. We again get $\mathbb E|C|=\Omega(n)$
and $\mathbb E c(C)=o(n)$. The
[rank and path argument](IRREGULAR.md#losing-little-rank-despite-potential-hubs)
now applies. On a path joining high-degree singleton endpoints
with interval $[a,b]$ in edges the new cost is $2(2a-b)$,
since both endpoint incidences have value zero. Use threshold
four for cheap paths and six as the lower bound for all
others. The same contradiction proves (2).

For clarity, the proper induced condition in the third
option holds by item 3 of the seven-region theorem, and the
[deleted-set argument](IRREGULAR.md#why-the-second-hypothesis-applies-in-a-global-minimum)
works when starting there from a global minimum at deficit
two. The alternative [selection using only genuine cuts](../obstruction/EXTERIOR.md#a-choice-with-genuine-cuts-at-every-substituted-site)
does not automatically have that proper induced condition.
