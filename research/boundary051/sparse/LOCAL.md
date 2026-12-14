# Test only the rings inside the region

Keep the factor cycles wholly in $U$ and merge **all** the others
to a single vertex $z$, if present. Keep all links between distinct
groups. Every cut of this quotient still lifts to $Q$ with the
same size. In particular every block has edge connectivity at least
four, or at least five if the factor meets every four-edge cut.

Use the [oriented tests](DEFECT.md) on this quotient, with these
changes.

* If $z$ is a junction set it aside. In either case charge
  **nothing** at $z$ and impose no quota or turn condition there.
* In every ordinary junction graph use one mark per component
  after deleting that junction, as before. One of the components
  may include $z$. Its underlying sites need not induce a
  connected subgraph in $Q$. All cut lower bounds still lift
  because grouping the sites requires no edges between them.
* Use $P_U$ for the resulting price, zero for fewer than two
  groups. Minimize over the set-aside junctions and the roots.

**Theorem.** Dyadic exclusion implies $m\le C(1+b+P_U)$ with
an absolute non-effective constant, uniformly in the factor.

Indeed for at least two groups we can meet every retained ring
in $Q[U]$ by at most
$$
                     1+2P_U+d_H(z)
$$
disjoint simple paths, putting $d_H(z)=0$ in its absence.
Carry out the circuit construction with unrestricted turns at
each appearance of $z$. The extra initial blocks if $z$ is a
junction cost at most $d_H(z)/4$. At the end open all visits
there, at cost at most $d_H(z)/2$, discarding empty pieces.
Open each remaining cycle once. Every retained ring has a
passage, including when both ends ran to $z$.

If the bound failed with $b+P_U=o(m)$ and $m\to\infty$, the
[local path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
shows that the sites inside $U$ of factor cycles leaving it
number $o(m)$. They are covered by at most $b$ disjoint paths.
Thus $d_H(z)=o(m)$, counting at most $b$ links to sites outside
and one per such site inside. There are linearly many whole
rings by the same bound. The new paths contradict it.

## A seven-link test in each oriented block

Here is a useful zero-price criterion extending
[packet 050](../../boundary050/joins/SEVEN.md). For any block
$B$ of edge connectivity at least five let $t$ be its entry of
degree $d$, with $t$ absent and $d=0$ in an initial block.
Assume the two-tree test. In this calculation ordinary vertices
exclude $z$ and **all** junctions. Set
$$
 A_B=\sum_{x\ \mathrm{ordinary}}(d_B(x)-7)_+,\qquad
 R_B=\max_S\left(e_B(S)+e_B(S,t)-|S|-2s_6\right),
$$
where $S$ ranges over subsets of ordinary vertices of degree
at least six, $s_6$ counts those of degree six in $S$, and
$e_B(S,t)$ counts links to the entry, zero when absent.
Then
$$
              q_B>0\quad\Longrightarrow\quad
              5q_B\le 2A_B+R_B+2d-10 .
$$

Take an attaining $S$ for the rank deficit. We may omit zero
quotas by monotonicity of rank. Write $s=|S|$, $D=\sum_{x\in S}d_B(x)$,
$e=e_B(S)$ and $r=e_B(S,t)$. In $J=B-t$, removing all links
touching $S$ isolates its vertices. The two-forest rank on the
rest is $2(|V(J)|-s-h)+p$ for a minimizing partition into $h$
parts with $p$ links between them. Allow $h=p=0$ for an empty
remainder. Thus dual rank on the removed links equals
$D-e-r-2s-2h+2+p$. Subtracting it from $D-5s$ gives
$$
                 q_B=e+r-3s+2h-p-2.
$$
Every part is proper since $S$ is nonempty. Their cuts give
$5h\le 2p+D-2e+d-2r$. Therefore
$$
 5q_B\le e+r-15s+2D+2d-10-p
       \le 2A_B+R_B+2d-10,
$$
using $D\le 7s-s_6+A_B$. This proves the claim.

In particular, use a factor hitting every four-edge cut. Suppose
the junction tests pass without setting aside any retained
junction, every entry has degree five and every ordinary
vertex has at most seven links. In each block on the ordinary
vertices with six or seven links, keep also their links to the
entry if present. Suppose every component avoiding the entry has
at most one cycle and the component of the entry, if present,
is a tree. All counts include parallel edges. Then for every $S$
we have $e+r\le s$ by restriction to $S$ and the optional entry.
Thus $A_B=R_B=0$ and every price is zero. Junctions may have
arbitrarily many incident blocks under the recursive test.
Their total link counts do not enter the seven-link restriction.
This yields the local bound $m\le C(1+b)$. When $U=V(Q)$ it
also produces one simple cycle through the whole family of rings.
