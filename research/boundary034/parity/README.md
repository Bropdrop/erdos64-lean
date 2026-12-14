# A four-linear obstruction at the next orientation threshold

Use a finite simple bipartite graph with columns $U$ and rows $V$.
Write $u=|U|$, $v=|V|$ and $m$ for the number of incidences.
Suppose each column has degree at least three, each row has degree
two or three, there is no four-cycle and
$$
                         2u+v-m=4 .
$$
Assume there is no doubled nonempty simple graph $Q$ with
$D(Q)=\sum_z(3-\deg_Q z)_+\le2$ using columns as branch vertices
and distinct rows as middle vertices. These exclusions hold in
every such bipartite subgraph of the
[two-deficit minimum](../../boundary012/parity/MINIMUM.md).
No upper bound on column degree is needed.

For a column $i$ set $d_i=\deg(i)$ and $h_i=\lfloor d_i/2\rfloor-1$.

**Theorem.** At any column $i$ outside all six-cycles,
$$
                         h_i\le\sum_{j\ne i} h_j .            \tag{1}
$$
In particular, a unique column of degree at least four must lie
on a six-cycle. More generally, for each row $r$ incident to $i$
choose a column $j_r\ne i$ in that row. If $b$ of the chosen
columns have pairwise disjoint row neighborhoods then
$$
             \lfloor b/2\rfloor-1\le\sum_{j\ne i} h_j .      \tag{2}
$$
In the absence of eight-cycles the graph joining chosen columns
that share a row is a disjoint union of cliques of size at most
three. Thus $b$ can always be taken at least $\lceil d_i/3\rceil$,
and a unique column of degree at least four has degree at most nine.

With eight-cycles excluded, the [binary-label check](unique.md)
then eliminates both the unique high column and the all-cubic
column case. At least two columns must have degree at least four.

The [peeling extension](peel.md) removes both degree lower bounds
and gives odd-cycle consequences for deletion of two vertices.

The proof extends the [orientation count](../../boundary012/parity/TWO_DEFICITS.md).
At this threshold its counts form one alternating four-linear form.
The common form is important because restrictions on different
pairs of free columns have to hold simultaneously.

## Two free columns

An orientation here assigns each incidence to one of its endpoints.
Start with quotas two at every column and one at every row. For
distinct columns $a,c$ reduce their quotas to zero. The resulting
quotas sum to $m$. Write $M_{ac}$ for the parity of the number of
assignments realizing the quotas. We claim
$$
                  M_{ac}=[N(a)\cap N(c)=\varnothing].
$$
A shared row would have to accept two incidences, which is impossible.

For disjoint neighborhoods work over $\mathbb F_2$ with one bit per
incidence. At any vertex $z$ write $L_z$ for the sum of incident
bits and $P_z$ for the sum of products over unordered pairs of
distinct incident bits. Consider
$$
        \prod_{j\in U\setminus\{a,c\}}(1+L_j+P_j)
        \prod_{r\in V}(1+L_r).
$$
At a nonzero assignment where this product is one, selected bits
give degrees zero or two at rows and zero or at least three at
every column other than $a,c$. Each used row therefore represents
a pair of columns, and all pairs are distinct by four-cycle exclusion.
There must be an active ordinary column since $a,c$ share no row.

Discard each free column of degree one together with its pair.
The other end is always ordinary and loses at most one unit per
discard. Even two losses at the same ordinary column leave it active.
A free column of degree two costs one unit directly. This gives the
excluded nonempty doubled graph with deficit at most two.

Thus the product is one only at zero. Its sum over the binary cube is
one. Every monomial missing a variable sums to zero and the total
degree bound is $m$. Only the full squarefree monomial contributes.
Its coefficient counts exactly the assignments to endpoints with
the displayed quotas, proving the claim.

## The alternating form

Use the vector space $\mathbb F_2^V$ with basis $e_r$ indexed by rows.
Define $T(e_r,e_s,e_t,e_z)$ to be zero for repeated indices. Otherwise
it is the parity of the orientation count with all columns at quota
two and the four indicated rows at quota zero, other rows at one.
Extend multilinearly. The form is symmetric and alternating, since in
characteristic two terms with two distinct basis indices in two
equal arguments cancel in pairs.

For distinct $r,s\in N(i)$ the alternating bilinear form
$$
                   B_i=T(e_r,e_s,\,\cdot\,,\,\cdot\,)
$$
is independent of this choice. Indeed $B_i(e_t,e_z)$ for $t\ne z$
counts orientations with column $i$ at zero and rows $t,z$ at zero,
all other quotas unchanged. If $t,z$ avoid $r,s$, move the two
incidences at $i$ in rows $r,s$ from $i$ to their rows. They were
forced at $i$ by the zero row quotas, and the reverse move is forced
because column $i$ now has quota zero. If $t$ or $z$ is $r$ or $s$,
both counts vanish. In particular $B_i$ kills every $e_r$ with
$r\in N(i)$. Applying the same move at a second column $j$ gives
$$
 B_i(e_t,e_z)=M_{ij}\qquad(t,z\in N(j),\ t\ne z,\ j\ne i).
$$

For every odd-degree column $j$, its incidence vector
$w_j=\sum_{r\in N(j)}e_r$ lies in the radical of $T$.
Fix three distinct row indices $s,t,z$. Count orientations with
these three row quotas zero and the column quota at $j$ reduced
to one. For each orientation move one more incidence from its row
to $j$. There are $d_j-1$ choices and the row used is outside
$\{s,t,z\}$. For any fixed choice of the fourth row the move
reverses uniquely. Thus the sum giving $T(w_j,e_s,e_t,e_z)$
is even. Repeated indices already give zero.

## Two rank bounds

The radical of $B_i$ contains all $d_i$ basis vectors on $N(i)$
and all $w_j$ for odd-degree $j\ne i$. These vectors are independent.
In fact, given a dependence, select all incidences at each column
whose $w_j$ appears and the indicated individual incidences at $i$.
Every row has even degree, so pairs are again available. At least
one column other than $i$ is active, as the basis vectors alone are
independent. Only $i$ can have a deficit, at most two. This is
impossible by the doubled graph exclusion.

Writing $o$ for the number of odd-degree columns and using
$v=\sum_j d_j-2u+4$ gives
$$
   \operatorname{rank} B_i\le v-d_i-o+[d_i\text{ odd}]
                 = 2+2\sum_{j\ne i}h_j .                   \tag{3}
$$

Now take the representatives $j_r$. They are distinct by four-cycle
exclusion. For each choose $y_r\in N(j_r)\setminus\{r\}$. For $r\ne s$,
$$
 B_i(e_{y_r},e_{y_s})
    =T(e_r,e_s,e_{y_r},e_{y_s})
    =M_{j_rj_s}.
$$
On the $b$ representatives with pairwise disjoint neighborhoods
this gives the matrix with zero diagonal and all other entries one.
Its kernel consists of vectors each of whose coordinates equals the
sum of all coordinates. Its rank is $2\lfloor b/2\rfloor$.
Combining with (3) proves (2). If any two representatives shared a
row, that row together with $r,s$ and the three columns would give
a six-cycle through $i$. This proves (1).

Finally, if three distinct representatives form a two-edge path in
their meeting graph, the two meetings must use the same row when
eight-cycles are absent. Two different meeting rows together with
the two outer representatives' rows at $i$ would give an eight-cycle.
The meeting rows cannot be incident to $i$ by four-cycle exclusion.
Consequently each connected component with at least three members
is a clique in one row, of size at most three. Choosing one member
per component gives the last assertion.

These are necessary restrictions on a bipartite subgraph at the
specified threshold. They do not force such a subgraph to occur,
nor do they exclude every degree sequence at equality.
