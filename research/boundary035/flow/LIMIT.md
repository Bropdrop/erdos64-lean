# A limit of the spacing input

Hypothesis (4) of the [channel argument](CHANNELS.md) alone
cannot give $g=O(H^{2/5})$, which would imply
$f=\Omega(n^{3/8})$ by that route. There are integer sets in
$[0,2^{N+17}]$ of size $\Omega(2^{\sigma N})$ avoiding
**every** dyadic difference interval $[2R/3,R]$, where
$$
           6\cdot2^{-7\sigma}+3\cdot2^{-11\sigma}=1 .
$$
Here $\sigma>2/5$ since the left side is decreasing and at
$2/5$ exceeds $6/(4\cdot1.744)+3/(16\cdot1.321)>1$,
using $2^{1/5}<1.149$ by fifth powers.

Use two interval types of lengths $1.249$ and $1.323$.
In a type 1 interval place three type 2 children scaled
by $1/16$. In type 2 place three type 1 children scaled
by $1/8,1/128,1/8$. Align them respectively to the left
endpoint, center and right endpoint of their parent.
All scales are relative to the parent's scale. Subtracting
endpoints gives the ranges of positive differences between
children in an unscaled parent.

| Parent | Adjacent children | Outer children |
|---|---|---|
| 1 | $[0.50046875,0.66584375]$ | $[1.083625,1.249]$ |
| 2 | $[0.50049609375,0.66637890625]$ | $[1.01075,1.323]$ |

These lie in $(1/2,2/3)$ and $(1,4/3)$ with margin at least
$2^{-12}$. Begin at 0 with integer budget $N$. A child scaled
by $2^{-j}$ receives the parent's budget minus $j$. Stop at
budget below seven, retaining just the left endpoint. Any two
points separate in a parent of dyadic scale at least $2^{-N}$.
Multiply by $2^{N+16}$ and round to the nearest integers.
The differences retain margin at least 16 before rounding,
so all points stay distinct with the required avoidance.

The numbers $a_N,b_N$ of points beginning at types 1 and 2
satisfy $a_N=3b_{N-4}$ and $b_N=2a_{N-3}+a_{N-7}$ for
$N\ge7$. Hence $a_N=6a_{N-7}+3a_{N-11}$ for $N\ge11$,
giving the lower bound by induction. This is a construction
of integer sets only. No realization by paths is asserted.
