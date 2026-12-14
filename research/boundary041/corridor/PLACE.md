# Two copies and three closing positions

Continue with [the block construction](SWITCH.md).
Fix $L$ and $k$. All constants below are finite at these
parameters. At the end this specifies the function $M(k)$
in [the rail lemma](TUBE.md).

## Making a physical increase of two

Let an integer $H$ bound the costs of all four linkages in an individual
block. Such a bound was proved uniformly in the length of the
geodesic. Group $(H+1)^4+1$ consecutive blocks into a section.
Between blocks stay on rails 1 and 2. Two blocks have identical
ordered quadruples $(c_1,c_2,c_3,c_4)$. In the first use
linkage 3, in the second use linkage 4. Changing to linkage
1 in the first and linkage 2 in the second increases the
total by **exactly two**, by (1) in that proof. All other
choices can stay fixed. This turns a signed identity into
two genuine choices using disjoint blocks.

Use many such sections, with one extra operation reserved
at each division, including the very first and very last
division. Centers remain spaced by $S=10(20R+k+1)$ as before. Each extra
operation supplies a cap, a simple path joining rail 1 to
rail 2 with its interior off these two rails. Indeed join
their positions at the central height via the corresponding
$x_h$, erase loops and trim to a subpath from one rail to
the other without intermediate visits to either. It is
allowed to use rail 3 there. The cap has length at most $2R$.
In passing an unused division just keep rails 1 and 2,
ignoring the cap.

Number the divisions from $0$ to $m$. At division $i$
take the two cap ends as the two positions on rails 1 and
2 and denote the cap length by $r_i$. Following the two
rails between successive divisions and using the lower-cost
choice of each intervening section gives a linkage. Write
$b_i$ for the total between division $i$ and division $i+1$.
Since spacing and section size are bounded and the rails
have bounded height multiplicity and backtracking, there
is an integer $B\ge2$ depending only on $L,k$ such that
$$
                 1\le b_i\le B,\qquad 1\le r_i\le B.
$$
For detail, the rail vertices between two divisions lie in
the interval between the center heights enlarged by $20R+k$
at either end, and the number of operations between
successive divisions is fixed. The extra off-rail paths
per operation have the uniform bounds in the switch proof.

Put $z_0=0$ and $z_{i+1}=z_i+b_i$. For **every** $i<j$
there are actual cycles of lengths
$$
              z_j-z_i+r_i+r_j+2t,\qquad 0\le t\le j-i.        \tag{1}
$$
Indeed use the two caps and the linkage between them,
choosing the higher option in any $t$ sections. Linkages
in consecutive sections share only the prescribed pair
of ends. Their concatenation consists of two disjoint
simple paths from the left pair to the right pair, regardless
of the permutations in the individual linkages. The two
caps have disjoint interiors missing both paths. A cap
can use other vertices of rail 3 only in its reserved
operation. Traversing one path, the right cap, the other
path backwards and the left cap gives one simple cycle.
This also explains why trying to prescribe the permutation
through each block is unnecessary.

## A triple covering the parity issue

Choose a power $P\ge 64B^2$ and set $d=P-4B$. It suffices
to take $m\ge 2P$. Starting with $i_0=0$, for $a=1,2$
choose the first $i_a$ with $z_{i_a}\ge ad$.
They exist and the overshoots are at most $B$, since
$z_m\ge m$ and the increments are at most $B$.
Two of the three indices have the same color
$z_i+r_i\bmod 2$.

Write these indices $i=i_a<j=i_b$ and $u=b-a$, either
one or two. The unadjusted length $D=z_j-z_i+r_i+r_j$
is even. Moreover
$$
       ud-B\le z_j-z_i\le ud+B,\qquad
       0<uP-D\le 4uB+B\le9B.
$$
For the strict lower bound use $r_i+r_j\le2B$.
We have $j-i\ge(d-B)/B\ge9B$, so
$t=(uP-D)/2$ is an allowed integer in (1).
Thus a simple cycle has length $uP$, a power of two in
either case. Both potential scales were covered before
the parity pair was chosen.

For every fixed $k$, use the least such $P$ and $m=2P$.
All operation counts, section lengths and margins are now
bounded in terms of $k,L$ alone. For example, with
$T=m(5((H+1)^4+1)+1)+1$ operations, we may set
$M(k)=(T+2)S$. The rail lemma allows exactly this order
of choices. This proves [the theorem](README.md).
