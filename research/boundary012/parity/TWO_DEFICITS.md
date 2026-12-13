# Using two deficits to choose an entire column freely

Let $D(Q)=\sum_v(3-\deg_Q v)_+$. A **doubled graph** here is
a subdivision of a nonempty finite simple graph $Q$, with every
edge replaced by a path of length two. All middle vertices must be
different and outside the branch set. The following selection
theorem allows unbounded degrees on both sides.

**Theorem.** Suppose a finite simple bipartite graph $G$ has a
cycle and $D(G)\le7$. At least one of these holds.

1. There is a simple cycle of length four or eight.
2. The graph contains a doubled graph with $D(Q)\le2$.
3. After all leaves and isolated vertices are peeled, the remainder
   is a six-cycle or consists of three internally disjoint paths of
   length three between the same two ends.

In case 3 the remainder has deficit six, so at most one vertex
was peeled. Both exceptional cores have only six-cycles. The
two-unit assumption on $Q$ matters. The [one-unit result](../../boundary011/POLYNOMIAL.md)
has a smaller threshold in the general case and is suitable for
a different minimum. Here we apply the theorem to the
[minimum with two allowed deficits](MINIMUM.md).

## The orientation test

Fix nonempty columns $U$ and rows $V$ with at most three
incidences in each row. Denote their counts by $u,v$ and the
number of incidences by $m$. We claim that a four-cycle or
conclusion 2 with branch vertices among the columns follows in
either of these situations.

* $u\ge2$ and $m\ge2u+v-2$.
* Two distinct columns have no common row, and $m\ge2u+v-3$.

Use one bit $x_e$ per incidence. For any vertex $z$ let $L_z$
be the sum of its incident bits over $\mathbb F_2$, and let $B_z$
be the sum of their products over all unordered pairs of distinct
incidences there. As in the [one-unit count](../../boundary011/POLYNOMIAL.md),
start with a product using factors
$$
                 p_a=1+L_a+B_a\quad(a\in U),\qquad
                 q_b=1+L_b\quad(b\in V).
$$
Degree in the selected incidences is the number of bits set
to one at that vertex. For the product to equal one every row
must have degree zero or two and every column degree zero or
at least three. These implications suffice.

Fix distinct columns $a,c$. In the second situation choose them
with no common row. Make one of the following permanent changes
at $a$.

* In the first situation use $1+L_a$.
* In the second situation **omit the entire factor** $p_a$.

In addition, make any one change indexed by $z$ from the following
list.

* For $z=c$, use $1+L_c$ instead of $p_c$.
* For $z$ a row adjacent to $c$, omit $q_z$.

### What a nonzero assignment gives

Suppose a changed product is one on a nonzero assignment.
If there is an odd row, remove one selected incidence in it.
This applies only when $z$ is a row and affects a column
that had degree at least two. In the second situation the row
does not touch $a$, so the affected column had degree at least
three. The row now has degree zero or two.

In the first situation every active column started at degree
at least three except possibly $a$ and, when $z=c$, also $c$,
which have positive even degree if active. Thus total deficit
on the active columns is at most two after any removal. No
active column was lost.

In the second situation, suppose $a$ has degree one. Its unique
incidence is now paired in its row with an incidence of another
column $b$. Remove this pair and discard $a$. The column $b$
cannot be $c$ and started with degree at least three, so it
still has degree at least one even if affected twice. The
loss at $b$ costs at most one unit in addition to the cost of
the change at $z$. If $a$ has degree two it already costs
only one, and if it has degree zero it is ignored. All other
active columns except possibly $c$ started at degree at least
three. Consequently the active columns still have total deficit
at most two. In particular a nonempty set of active columns
remains, even if the free column is discarded.

Each active row now joins two distinct active columns. Repetition
of a pair gives a simple four-cycle. Otherwise taking these pairs
as edges gives a nonempty simple $Q$ of the desired deficit, with
distinct rows representing the middle vertices.

### Why some changed product works

If no such conclusion holds, every changed product is one
only on the zero assignment. Its sum over the whole binary
cube is then one. The individual degree bounds on the factors
sum to $2u+v-2$ or $2u+v-3$, respectively. If the sum of the
bounds is less than $m$, summing a monomial over one of its
missing bits cancels it. Thus only equality remains.

When the bounds sum to $m$, the sum of a product over the
cube is exactly the coefficient of $\prod_e x_e$. This counts
modulo two the assignments of each incidence to one of its endpoints
that meet the following exact quotas. Start with two at each column
and one at each row. Reduce the quota at $a$ by one in the first
situation and by two in the second. Also reduce it by one at $z$.
Indeed each factor must make its full degree contribution, and
its top terms select precisely the indicated number of incidences.
Write $N_z$ for this count over the integers, keeping the quota at
$a$ fixed. We have just proved that $N_c$ and every $N_z$ for
$z\sim c$ are odd.

In an assignment counted by $N_c$, exactly one incidence at $c$
is assigned to $c$. Move any one of the other $\deg(c)-1$
incidences from its row to $c$. This gives an assignment in which
that row has quota zero. Conversely each such assignment is
reversed uniquely by returning the incidence from $c$ to that row.
Hence
$$
                (\deg(c)-1)N_c=\sum_{z\sim c}N_z.
$$
The two sides have opposite parity. This proves both orientation
tests.

## The exception to finding two separated columns

Suppose $u\ge3$, every row has degree two or three, and
every pair of columns has a common row. Exclude four-cycles,
so these rows are unique. Regard the rows as pairs or triples
on $U$. Any four columns containing no triple give an eight-cycle.
Indeed order the four cyclically, and use the four unique rows
for consecutive pairs. No row covers three of these columns, so
the four rows are different.

Such a set of four always exists for $u\ge5$. With $b$ triples,
the number of four-sets containing a triple is at most $b(u-3)$.
For $u\ge7$, use $3b\le\binom u2$ to get
$b(u-3)<\binom u4$. At $u=6$, each column is in at most two
triples, so $b\le4$ and the same strict bound holds. At $u=5$,
three triples would use nine pairs, leaving exactly one pair.
After deleting all pairs used by triples, each column has even
remaining degree, ruling this out. Thus $b\le2$ and the strict
bound holds again. The argument finding an eight-cycle for
$u\ge5$ works even with extra rows of degree zero or one.

At $u=4$ avoiding an eight-cycle requires a triple. There can
only be one, and the remaining rows are the three pairs joining
the fourth column to it. This is precisely the three paths
of length three. At $u=3$, the pair design is either a single
triple or the three pairs of a six-cycle.

## Applying the tests

After peeling, the remaining graph has minimum degree two and
still contains a cycle. Assume it contains no four- or eight-cycle.
The two parts each have size at least three since a cycle has
length at least six. For the chosen orientation write $T_V$
for the contribution of the rows to the deficit of this graph.
At each row retain exactly $\min(3,\deg b)$ incidences. Then
$m=3v-T_V$, and
$$
              2u+v-m=2(u-v)+T_V .
$$
This expression and its counterpart for the other orientation
sum to the total deficit, at most seven. Orient so the displayed
expression is at most three.

If conclusion 2 is impossible, every pair of columns must share
a row **for every choice of retained incidences**. This implies
that no row was trimmed. Indeed, at a row of higher degree we
could omit one member of a pair of its neighbors. No other row
contains the pair, by exclusion of four-cycles. The pair-design
classification now applies, and the one-triple case is impossible
by minimum degree two. This proves the theorem.
