# When the changes reach a power

Fix **one** of the [compatible arrangements](RUN.md) on
$s$ components, in the original graph $B$ or the selected
graph $K$. If lifting to $B$, price the exterior tree
section first. Write $f$ for the total number of fixed edges.
For each of the $s$ independent passages let $A_i$ consist
of all possible simple path lengths at the specified ends
through that component. Put
$$
  l_i=\min A_i,\quad u_i=\max A_i,\quad w_i=u_i-l_i,\quad
  d_-=f+\sum_i l_i,\qquad d_+=f+\sum_i u_i .
$$
Let $h_i$ be the largest gap between consecutive members of
$A_i$. The sets are finite, contain both parities, and each
contains two numbers differing by one or two.

Here is a sufficient test which allows unbounded route lengths.
Select a nonempty set $I$ of passages. Put $b=\sum_{i\in I}w_i$.
Choose a distinguished $j\in I$ with two available lengths of
opposite parity differing by $p$. Start an allowance at
$$
                  W=2\lfloor(|I|-1)/2\rfloor-p+2 .
$$
Suppose $W\ge1$. Process the remaining indices in any order
such that $h_i\le W+1$ when $i$ is reached, increasing $W$
by $w_i$ after each step. If the process finishes, every integer
in
$$
                         [d_-+b,d_+-b]                         \tag{1}
$$
is a simple cycle length. In particular a dyadic-free graph
must satisfy
$$
             d_+-b < 2^{\lceil\log_2(\max(4,d_-+b))\rceil}.   \tag{2}
$$
If the process stops early, apply the same interval assertion
to the processed and selected passages, pricing every
unprocessed passage at **any** of its actual lengths as
part of the fixed cost.

Indeed the paired choices in $I-\{j\}$ give a step-two run
of width $E=2\lfloor(|I|-1)/2\rfloor$. Translate the
starting point to zero after adding the smaller choice for
$j$. The even lengths from zero to $E$ and odd lengths
from $p$ to $p+E$ together include every integer in
$[p-1,E+1]$, of width $W$, since $p\le E+1$.
All selected sums are between $\sum_{i\in I}l_i$ and
$\sum_{i\in I}u_i$. Translating an integer interval of width
$W$ by every member of $A_i$ leaves no holes whenever
$h_i\le W+1$. Its width increases by exactly $w_i$. The
initial losses at either end are at most $b$, proving (1).
All sums are realized on a common cyclic order by actual
paths with disjoint interiors.

For example, if $w_i\le q$ for every passage, take any
$2q-1$ of them when $s\ge2q-1$. Then $p\le q$, the initial
allowance is at least $q$, and $b\le q(2q-1)$. Thus the
entire range between the extreme cycle lengths is achieved
apart from at most $q(2q-1)$ positions at either end.
In particular
$$
                    d_+\ge 2d_- + 3q(2q-1)
$$
forces a dyadic cycle, since $d_-\ge3$. The same conclusion
holds with $3b$ as the error whenever the general test
finishes. Even with all these local choices, the test needs
the actual extent and location of the length range. No such
ratio for an arbitrary minimal counterexample is assumed.
