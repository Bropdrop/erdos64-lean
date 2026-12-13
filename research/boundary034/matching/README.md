# Constraints on an irregular bipartite subgraph at deficit four

Use the [order minimum with one permitted deficit](../../../docs/TERMINAL_SELECTION.md)
in either case R or C. Write $B$ for the whole minimum, before
deleting the root. Let $H$ be **any** simple bipartite subgraph
of $B$ on at least three vertices, possibly spanning, with
$$
D(H)=\sum_x (3-\deg_H(x))_+\le4 .
$$
This is the first open irregular case of the
[one-unit incidence calculation](../../boundary011/POLYNOMIAL.md).
The following restrictions are written proofs, without a degree cap
or any computational assumption.

The earlier result gives $D(H)=4$. Removing an isolated vertex or
a leaf would reduce the deficit and leave at least two vertices,
so all degrees are at least two. Drop edges joining vertices of
degree at least four until there are none. This preserves the
deficit and the lower degree bound. From now on all degrees refer
to this reduced $H$, and **high** means degree at least four.

**Theorem.** Write $U,V$ for its two parts, and let
$h_i=\lfloor d_i/2\rfloor-1$ for degree $d_i$. Thus only high
vertices have positive weight.

1. Every high vertex has only cubic neighbors. Distinct high
   vertices have distance at least three.
2. Each part has at least one high vertex. For every high
   $w\in V$ and high $i\in U$,
   $$
      h_i+\lfloor(d_w-3)/2\rfloor\le\sum_{j\in U}h_j .
   $$
   The same bound holds with the parts interchanged. In
   particular, if one part has exactly one high vertex,
   then **all** high vertices in the other part have degree four.
3. A part with just one high vertex imposes the complete-graph
   labeling below, for every choice of trimming on the other side.

The proof works by comparing **all** three-neighbor choices at a
high row. Their separate orientation counts constrain a common
alternating bilinear form. The remaining possibilities include
high vertices of degree four on both sides. These restrictions do
not by themselves eliminate deficit four.

## The free column

Call $U$ the columns and $V$ the rows, of sizes $u,v$ respectively.
Each part has at least two vertices. At each row of degree above
three keep any three incidences, independently. The resulting
number of incidences $m$ is $2u+v-2$. Indeed, writing $T_V$ for
the original deficit on $V$, failure of the
[incidence test](../../boundary011/POLYNOMIAL.md#both-orientations-in-an-arbitrary-bipartite-graph)
requires $3v-T_V\le2u+v-2$. The same inequality holds with
$U,V$ exchanged in the other orientation.
Adding them gives equality since $T_U+T_V=4$. In particular
$T_V=2(v-u)+2$ and $|u-v|\le1$. With
$E_U=\sum_{i\in U}(d_i-3)_+$ and similarly for $E_V$, the two
degree sums before trimming give $E_U-E_V=u-v$.

No selection of incidences can have every row of selected degree
zero or two and all active columns of degree at least three except
possibly **one arbitrary column** $i$, unless the selection is
empty. Indeed, each active row represents a pair of columns, with
no repeated pair since $B$ has no four-cycle. A column of selected
degree two costs just one unit of deficit. If $i$ has degree one,
discard it and its single pair. Its partner still has degree at
least two and costs at most one unit. In every nonempty selection
some other column was active and stays active. The resulting
smaller nonempty simple graph has a dyadic cycle by minimality.
Expanding its edges through their distinct rows gives a simple
cycle of twice that length in $B$, a contradiction.

An orientation assigns each incidence to one of its endpoints.
For every column $i$, the number of orientations giving two
incidences to every column except $i$, none to $i$, and one to
each row is **odd**. To see this, use one binary variable for
each incidence. Over $\mathbb F_2$ take the product of
$1+L_x+P_x$ at all columns other than $i$ and $1+L_y$ at every
row, where $L$ sums incident variables and $P$ sums the products
over pairs of distinct incident variables. A nonzero assignment
giving product one would give exactly the forbidden type of
selection above. The product is therefore one only at zero.
Its sum over all assignments equals one. Its degree is at most
$2(u-1)+v=m$, so this sum is the coefficient of the full squarefree
monomial, which counts precisely those orientations modulo two.

In particular every column has degree at least two after **every**
trim, by omitting a different column. Each vertex thus has at least
two neighbors of degree at most three. Applying this in both
directions and using the removal of high-high edges proves part 1.
If one side has no high vertex then $E_U+E_V\le1$. Removing at
most one edge makes the graph subcubic with deficit at most five.
The original graph has a cycle by the forest bound $D\ge|H|+2$,
so $|H|\ge6$ by bipartiteness and absence of squares. The new
graph still has a cycle by the same forest bound. This contradicts
the [subcubic deficit-five result](../../boundary011/POLYNOMIAL.md#subcubic-graphs-through-deficit-five-and-an-unbalanced-sixth-case).

## One form for every triple

Fix a high row $w$. Trim all other rows first and remove $w$
entirely to form an array $J$ with row set $V'=V\setminus\{w\}$.
It has $m-3=2u+|V'|-4$ incidences. Its columns have degrees
$d'_j\ge2$, with unchanged degrees at the high columns. Each
$a\in N_H(w)$ now has degree two. Its two rows are distinct from
those of every other such $a$, by square exclusion. Write $s_a$
for the sum of their two basis vectors in $\mathbb F_2^{V'}$.

Fix a high column $i$. Define an alternating bilinear form $A_i$
on this space. For distinct rows $p,q$ take $A_i(e_p,e_q)$ to
be the parity of orientations of $J$ in which the usual quotas
(two per column, one per row) are changed to zero at column $i$
and rows $p,q$. Set diagonal entries zero. This is symmetric
and alternating. It is the same type of orientation form as in
[the four-linear calculation](../parity/README.md), with the
free-column argument here using only one permitted deficit.

For distinct $a,b\in N_H(w)$, the value $A_i(s_a,s_b)$ counts
modulo two orientations of $J$ with quotas zero at $i$ and one
at each of $a,b$, usual elsewhere. Indeed, for the summand with
zero row quotas at $p\sim a$, $q\sim b$, move the two incidences
$ap,bq$ from their columns to their rows. Conversely $a,b$ each
have exactly one incidence assigned away from themselves. These
determine $p,q$ uniquely.

Restore $w$ at any three neighbors $a,b,c$. In the odd count with
column $i$ free, exactly one of the three incidences is assigned
to row $w$. The other two consume one unit each at their columns.
Splitting the count into these three cases gives
$$
 A_i(s_a,s_b)+A_i(s_a,s_c)+A_i(s_b,s_c)=1.
$$
Thus, fixing $a$, the $d_w-1$ vectors $s_b+s_a$ for $b\ne a$
have Gram matrix with zero diagonal and all other entries one.
Its kernel consists of the vectors with all coordinates equal to
the sum of their coordinates. In particular
$$
 \operatorname{rank} A_i\ge 2\lfloor(d_w-1)/2\rfloor .
$$

Every basis vector in the neighborhood of $i$ lies in the
radical, since both endpoints of an incidence cannot have quota
zero. So does the sum $n_j$ of the row vectors at each odd-degree
column $j\ne i$ in $J$. Indeed, fix a row $q$ and count orientations
with quotas zero at $i,q$ and quota one at $j$. Moving another
incidence from its row to $j$ can be done in $d'_j-1$ ways.
Conversely the new row of quota zero specifies the move uniquely
for the corresponding summand of $A_i(n_j,e_q)$. The count is
even.

These radical vectors are independent. A dependence would select
all incidences of some odd-degree columns and an arbitrary subset
at $i$, with every row even. The odd degrees are at least three,
and at least one such column is used by independence of the basis
vectors alone. This contradicts the free-column argument. Therefore
$$
\begin{aligned}
 \operatorname{rank} A_i
 &\le |V'|-d'_i-\#\{j\ne i:d'_j\text{ odd}\}\\
 &=2+2\sum_{j\ne i}(\lfloor d'_j/2\rfloor-1)
 =2+2\sum_{j\in U\setminus\{i\}} h_j.
\end{aligned}
$$
Here $|V'|=4+\sum_j(d'_j-2)$ and only cubic columns can lose
incidences. Combining the bounds proves part 2.

## Labels when one side has a unique high vertex

Suppose $i$ is the only high column, and put $d=d_i$. Trim
all high rows to any triples. Label every row by an edge of
$K_{d+1}$ on $\{0,1,\ldots,d\}$, permitting repetitions. The
labeling can be chosen so that

* the rows adjacent to $i$ have the $d$ different labels $0j$,
* the three rows of each cubic column have labels forming a
  triangle, and
* the two rows of each degree-two column have distinct labels
  sharing a vertex.

Indeed, quotient $\mathbb F_2^V$ by the span of the neighborhoods
of the cubic columns in the trimmed array. Their vectors are
independent by the free-column argument. There are $v-d$ such
columns, since $m-2u=v-2$ and only column $i$ is high. The
$d$ row vectors adjacent to $i$ form a basis of the quotient,
also by the free-column argument.

Every row basis vector has a nonzero class. A zero class would
select whole cubic columns with just this row odd. Discard one
incidence there to give a doubled graph of deficit at most one.
In the quotient basis every class of a row vector has weight at
most two. A representation of weight at least three, using
incidences at $i$ and whole cubic columns, would again leave
just that row odd, so the same deletion would work.

Furthermore the sum of the classes of the two rows at a
degree-two column has weight one or two. Otherwise choose this
column in full together with the representing incidences at
$i$ and whole cubic columns. All rows are even and only the
degree-two column costs a deficit. This is impossible.

Encode weight one at $j$ by $0j$ and weight two at $j,k$
by $jk$. In other words use edge boundary vectors over
$\mathbb F_2$ with coordinate zero suppressed. A triple of
nonzero edge vectors summing to zero is a triangle, and two
whose sum is a nonzero edge vector are distinct and intersect.
This gives all three requirements.

There is a simultaneous constraint across the four ways of
trimming any one high row $w$ while fixing all other choices.
For $a\sim w$ define $s_a$ on the two other rows as before.
Modulo the span of $N(i)$'s basis vectors and all cubic-column
vectors of $J$, the four $s_a$ give **each element of a
two-dimensional space exactly once**. Indeed $J$ has
$|V'|-d-2$ cubic columns. The stated space has dimension two by
the independence proof above. The rank lower bound on the three
differences shows that the four images are distinct, since any
equal pair would give zero for the sum on a triple containing it.
In particular exactly one of the four two-row sums has a
representation using only whole cubic columns of $J$ and
incidences at $i$.

The [simultaneous pairing inequality](SWITCHES.md) is a separate
application of the same one-deficit minimum in both terminal cases.
