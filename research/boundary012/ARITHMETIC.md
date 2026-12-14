# Subset sums weighted by powers of two

Let $I$ be finite, let $N=2^n$, and assign each index a weight
$u_i=2^{w_i}$. A selection means a subset of indices, so repeated
values are allowed. Write $W(J)=\sum_{i\in J}u_i$.

## Finding a nonempty zero sum

[**Lean**](../../Erdos64/DyadicSubset.lean) proves
`Erdos64.dyadic_subset`. Suppose $d_i$ are natural numbers,
$u_i\mid d_i$, and $W(I)\ge N$. Some nonempty selection has sum
of the $d_i$ divisible by $N$.

Induct on the number of indices. If the least weight $u$ is at
least $N$, any singleton works. Otherwise $N$ is divisible by $2u$.
If only one index has weight $u$, omit it. The remaining weight is
a multiple of $2u$ at least $N-u$, hence at least $N$. Otherwise
take two indices of weight $u$. Select one if its value is divisible
by $2u$, or both if neither is. In the latter case the two quotients
by $u$ are odd, so their sum is even. Replace the pair by one entry
with this selected sum and weight $2u$. The total weight is unchanged.
Use induction and expand the merged entry if selected. Expansion
preserves the sum and nonemptiness.

## Exact weight and all residues

[**Lean**](../../Erdos64/HalfResidue.lean) proves
`Erdos64.full_residues`. Now let $d_i$ be **signed** integers of
exact weight $u_i$, meaning $d_i=u_i(2a_i+1)$ for some integer
$a_i$. If $W(I)=N-1$, every residue modulo $N$ occurs as a subset
sum. The empty selection is permitted.

Again induct on the number of indices. Modulo one the claim holds.
Otherwise the total weight is odd, so at least one $d_i$ is odd.

* If there is only one odd entry, include it precisely when the
  target is odd. Subtract its contribution from the target. Divide
  the remaining entries, weights, target and modulus by two. The
  new total weight is $N/2-1$, and induction applies.
* For two odd entries $x,y$, exactly one of $x+y,x-y$ is twice an
  odd number. In the first case use the alternatives $A=\{x,y\}$
  and $B=\varnothing$, in the second $A=\{x\}$ and $B=\{y\}$,
  with entries distinguished by index. Replace both entries by
  $d(A)-d(B)$ of weight two, where $d(J)$ denotes the signed sum.
  The weight stays $N-1$. Apply induction with target reduced by
  $d(B)$. If the merged entry is chosen, use $A$, otherwise use $B$.
  This adds back precisely $d(B)$ to the achieved sum.

The second case explains why merging odd increments is legitimate
even when their sum has too high a power of two as divisor.

## Reaching half the modulus with a weight bound

In the same file `Erdos64.half_residue` uses $N=2^{s+1}$,
$u_i<N$, and $W(I)\ge N-1$. There is a selection $T$ with
$$
                    W(T)<N,\qquad d(T)\equiv N/2\pmod N.
$$

If the total is $N-1$, use the preceding result. Otherwise discard
least weights as long as the total stays at least $N-1$. If the
final total exceeds $N-1$, remove one more least weight $u$. The
remainder is below $N$ and at least $N-u$. Since all remaining
weights and $N$ are divisible by $u$, its weight is exactly $N-u$.
Divide the remaining entries, weights and modulus by $u$. The
exact-weight theorem now gives every residue modulo $N/u$. Scaling
back gives every multiple of $u$ modulo $N$, including $N/2$ since
$u<N$ is a power of two. All these selections have weight below $N$.

This gives an elementary alternative to the polynomial proof in
[packet 011](../boundary011/DETOURS.md). In a cycle application,
simultaneous simplicity of the replacements must still be proved.

## Finer scales and a guarantee for arbitrary odd quotients

The following consequence is a written argument. The weights
guarantee all residues modulo $N$ **for every choice** of signed
odd quotients if and only if
$$
             \sum_{i:\,u_i<2^r}u_i\ \ge\ 2^r-1
                  \qquad (1\le r\le n).
$$
For necessity take $d_i=u_i$. If a bound fails, even the residue
$2^r-1$ modulo $2^r$ cannot occur. For sufficiency ignore weights
at least $N$ and process the rest in increasing order. Before a
weight $2^j$ the processed weights total at least $2^j-1$, by
the bound at $j$ for $j>0$ and automatically for $j=0$. Thus
the attainable **weight** sums continue to fill the interval
from zero through their total. Indeed adjoining the next weight
adds a translated interval adjacent to or overlapping the old one.
The last bound gives a sublist of total weight exactly $N-1$.
Use `full_residues` on this single sublist. When $N=1$ use the empty
sublist. A fixed choice of quotients can do better, as $1,3,5,7$
realize all residues modulo eight despite having total weight four.
