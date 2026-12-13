# Charging each repeated turn at its center

Let $S$ be any selection of distinct ten-cycles in a finite simple
cubic graph $G$ of girth ten on $n$ vertices. Write $m_e$ for the
number of selected faces on edge $e$ and put
$$
 U=\#\{e:m_e=0\},\qquad E=\sum_e (m_e-2)_+ .
$$
Here $x_+=\max(0,x)$. If there is no simple dyadic cycle then
$$
           \boxed{n\le190U+152E}.
$$
In fact one can use different costs for different local multiplicities.

## A single selection for all turns

At $v$ let $a,b,c$ count the faces using each of its three
turns, in increasing order. Let $R_v=(a-1)_++(b-1)_++(c-1)_+$
and $R=\sum_v R_v$. Write $U_v,E_v$ for the gap and excess
counts on the three incident edges. Their multiplicities are
$a+b,b+c,c+a$. Then $R_v\le U_v+E_v$.

* For three positive counts $E_v=2R_v$.
* For two positive counts the edge of count $b+c$ alone
  contributes $R_v$ to the excess.
* With just $c>0$ there is one gap and $R_v=c-1\le1+2(c-2)_+$.
  With no faces the claim is immediate.

Thus $R\le2(U+E)$. While a turn repeats, delete one of the
faces using it. Two such faces share a path of at least three
edges. Indeed by the [intersection argument](multi/README.md#the-exchange)
they share one path and exactly two edges would give a 16-cycle.
The deletion removes at least one unit of excess at **each**
of two or more distinct interior vertices of that path. No
other turn excess increases. The procedure terminates with one
subfamily $T$ without any repeated turn. The number of deletions
$D$ satisfies $2D\le R$ and each costs at most seven edges. Hence
$$
                     U(T)\le U+7D\le8U+7E .
$$
So far only the exclusion of length 16 was needed beyond girth.

## Count vertices before turning this into an edge bound

Let $s_v$ be the initial number of distinct turns in use at $v$
and $d_v$ the number of deleted faces passing through it.
There were $s_v+R_v$ faces there initially. Exactly
$s_v-(d_v-R_v)$ remain, so $d_v-R_v\ge0$. Whenever at most
one face remains, $U_v+d_v-R_v\ge1$. Indeed either $s_v\le1$,
giving an original gap, or a distinct turn has disappeared.

With $O,Z$ counting vertices on zero and one remaining face,
respectively, we obtain the simultaneous bound
$$
             O+Z\le 2U+10D-R\le2U+4R .
$$
The [integer certificate for hubs](weights/README.md) gives
$n\le O+19 Z$. Substitution gives
$$
 n\le19(2U+10D-R)\le38U+76R\le190U+152E.
$$
The separate alternatives $n\le38U$ for unique turns and
$n\le152E$ for full coverage follow immediately. The estimates
use no cap on face multiplicities. They also apply to a selection
chosen by optimizing a global objective.

The [Lean theorem](../../Erdos64/FaceSelection.lean) works for
more general edge sets of size at most ten, without a girth
or cycle exclusion hypothesis. It proves the weaker pruning
bound $U(T)\le17(U+9E)$ and the resulting conditional implication
using the earlier estimate $n\le148U(T)$. The sharper inequalities
here use the intersection proof and external checks.
