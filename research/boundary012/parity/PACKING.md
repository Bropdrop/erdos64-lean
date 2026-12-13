# A logarithmic obstruction using both orientations

Let $G$ be a finite simple bipartite graph with nonempty parts $U,V$,
without isolated vertices. Assume it contains neither a four-cycle
nor a doubled graph with $D(Q)\le2$, where $D$ is total degree
deficit from three and doubling replaces every edge by two edges
with fresh disjoint interiors. For instance, every bipartite
subgraph without isolates of the [two-deficit minimum](MINIMUM.md)
satisfies these assumptions.

Write $u=|U|$, $v=|V|$, $d_z=\deg_G z$,
$h=|\{z:d_z\ge4\}|$ and $t_U,t_V$ for the counts of degree-two
vertices in the respective parts. **Then**
$$
 D(G)+h\ \ge\ \log_2\big((1+v+t_U)(1+u+t_V)\big).             \tag{1}
$$
There is no upper bound on degree. The proof gives a more precise
test in each orientation.

## Cubic columns and a Hamming bound

First suppose the maximum degree is three and the minimum degree
is two. Work over $\mathbb F_2$ with coordinates indexed by $V$.
The incidence vectors of the cubic vertices in $U$ are linearly
independent, and no nonempty sum has Hamming weight below three.

Indeed select all edges at the columns in such a sum. At each
odd row discard one selected edge. Two odd rows can cost at most
two units of deficit in total, even if the same column loses both
edges. The nonempty set of selected columns remains active.
Every used row now pairs two columns, and different rows give
different edges by absence of four-cycles. This is a forbidden
doubled graph.

In the quotient by the span of the cubic columns, the classes
of the $v$ unit vectors are therefore nonzero and distinct.
Also include the incidence vector of each terminal (degree-two
column). Its class cannot vanish or agree with any of the
previously used classes. An equality with zero or a unit vector
would allow that terminal and a choice of cubic columns with at
most one odd row, for a total cost at most two. Equality between
two terminal classes would allow both terminals and a choice of
cubic columns with no odd row. These give the same contradiction.

Counting the classes, including zero, gives the integer inequality
$$
        v-u+t_U\ \ge\ \lceil\log_2(1+v+t_U)\rceil .            \tag{2}
$$
The test in the opposite orientation gives (1) with both
logarithms rounded up separately and $h=0$. This is a Hamming
packing argument with extra classes for deficient columns.

## Higher degrees

For a positive integer $d$ set
$$
 r(d)=\lceil\log_2(d+1)\rceil,\qquad
 a(d)=\begin{cases}4&d=3,\\d&d\ne3,\end{cases}
 \qquad
 \eta(d)=2^{r(d)}-1-d.
$$
At each row put $\rho(d)=1$ for $d\le3$, and for $d\ge4$ put
$\rho(d)=(1+\binom d2)/d$. The following orientation bound also
permits degree one.
$$
 \log_2\Big(1+\sum_{z\in V}\rho(d_z)+\sum_{z\in U}\eta(d_z)\Big)
      \le \sum_{z\in U}r(d_z)-\sum_{z\in V}\log_2 a(d_z).      \tag{3}
$$

Use the binary coordinates on the incident edges at every vertex.
We choose two nested sets of local vectors, the ordinary set and
a larger set used at just one vertex.

* At each column of degree $d$, take the kernel of a binary matrix
  with $r(d)$ rows and $d$ distinct nonzero columns, including a
  basis of the $r(d)$-dimensional space. The kernel has size
  $2^{d-r(d)}$ and any two different members differ in at least
  three positions. Enlarge by adjoining the $\eta(d)$ cosets with
  nonzero images omitted by the matrix columns. Each new member
  differs from every ordinary member in at least two positions,
  since no single coordinate maps to such an image.
* At a row of degree three take all four even vectors. Enlarge
  to all eight vectors. At every other row of degree $d$, take
  the $d$ unit vectors and enlarge by adjoining zero and all
  $\binom d2$ vectors with exactly two ones. Thus the ordinary
  set has size $a(d)$ and the added set has size $a(d)\rho(d)$.
  Two distinct ordinary members differ in exactly two positions.
  Each new member differs from any ordinary member in at most
  three positions, and two added members differ in at most four.

Take the product over the vertices, using ordinary choices
everywhere except that **at most one** vertex may use one of
its newly added vectors. Map such a tuple to the binary vector
on edges given at each edge by adding the bits at its two ends.

This map is injective. If two tuples had the same image, the
edges on which the column vectors differ would be exactly those
on which the row vectors differ. Distinct tuples give a nonempty
set of such edges. At every vertex where both choices were
ordinary the degree is either zero or at least three at columns,
and zero or two at rows.

* If the two tuples never use a newly added vector at the same
  vertex, then at most two vertices are exceptional. An active
  exceptional column has degree at least two. An exceptional
  row has degree at most three. Delete one incidence in every
  odd row. A column of degree two could lose at most one such
  incidence since its own enlargement was necessary. A column
  of degree at least three could lose at most two. All active
  columns survive with total deficit at most two.
* If both tuples use an added vector at the same column then
  every other vertex has ordinary choices. Even a single
  selected incidence at that column would cost only two units
  of deficit. Every row already has degree zero or two.
* If both use an added vector at the same row then its degree
  can be as large as four. Delete at most two incidences there
  to obtain degree zero or two. All active columns had degree
  at least three and survive with total deficit at most two.

Pairing the incidences in each remaining active row gives the
forbidden doubled graph as before.

There are $2^{|E(G)|}$ possible images. Counting the tuples yields
$$
 \Big(1+\sum_{z\in V}\rho(d_z)+\sum_{z\in U}\eta(d_z)\Big)
 \prod_{z\in U}2^{d_z-r(d_z)}
 \prod_{z\in V}a(d_z)
       \le 2^{|E(G)|}.
$$
Taking logarithms and cancelling the size gives (3).

Sum the two orientation tests. A degree-one vertex contributes
one on the right, a degree-two vertex one, a cubic vertex zero.
For every $d\ge4$ the contribution is
$r(d)-\log_2 d\le1$, since $r(d)=1+\lfloor\log_2 d\rfloor$.
Since $\rho(d)\ge1$ and $\eta(2)=1$, this proves (1).

## Edges needed to reach a bipartite graph

Let $H$ have minimum degree at least two, order $n$ and $h_H$
vertices of degree at least four. Assume the exclusions at the
start of this note for every bipartite subgraph without isolates.
Write $k$ for the fewest edges whose deletion makes $H$ bipartite.
Take a bipartition maximizing the number of crossing edges and
let $G$ consist of all crossing edges. There are no isolated
vertices in $G$, since switching the side of any one vertex
cannot increase the crossing count. In fact at least half of
the edges at each vertex cross. We have
$D(G)\le D(H)+2k$, and $h\le h_H$.

Suppose $D(H)\le2$ and $n\ge5$. Write $u\le v$. Every vertex
of degree at least three in $H$ has crossing degree at least
two, so $u\ge2$ and the contribution $T_V$ from the $v$ rows
to $D(G)$ satisfies $T_V\le v+2$. Trim at rows of degree above
three. The first [orientation test](TWO_DEFICITS.md#the-orientation-test)
applies if $2(u-v)+T_V\le2$, so $2(v-u)\le T_V-3\le v-1$.
This gives $v\le2u-1$ and $u\ge n/3$.

For the two-deficit minimum this gives the explicit bound
$$
               2+2k+h_H\ \ge\ 2\log_2(1+n/3).
$$
For a subcubic $H$, the left side lacks $h_H$. Thus at least
a logarithmic number of edge deletions is needed even when the
two terminals are allowed. The bound with the $h_H$ term is
weaker when many vertices have high degree. The previous
[one-vertex exclusion](MINIMUM.md) remains useful there.
