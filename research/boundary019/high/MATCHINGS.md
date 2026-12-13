# Simultaneous contractions can include edges on triangles

This is a written extension of the
[matching obstruction](../../../docs/CONTRACTION.md). Work first
in any finite simple graph $G$ with no four-cycle. Let $M$ be
**any matching**, allowing edges on triangles. Contract the
matched pairs and retain a simple graph $Q$. Its vertices are
classes $C$ of size one or two.

For each original vertex $v$ let $b_M(v)$ count the matched
edges whose two ends are both neighbors of $v$. For a pair
class put $t(C)=1$ if its edge lies on a triangle, and put
$t(C)=0$ in all other cases, including singletons. Then
$$
 d_Q(C)=\sum_{v\in C}\bigl(d_G(v)-b_M(v)\bigr)
            -2[|C|=2]-t(C).                                    \tag{1}
$$
Indeed the sum of original degrees counts the internal edge twice
at each pair. Between two classes, any two edges must have a
common endpoint. Otherwise the two class edges would complete a
four-cycle. Hence there are at most two edges between classes,
and a double incidence has one common endpoint $v$ on one side
and uses both vertices of a pair on the other side. On the
former side the loss of one degree is counted by $b_M(v)$,
and on the latter by $t(C)$. The latter count is exact since
a matched pair has at most one common neighbor by square
exclusion.

## What a single simultaneous choice has to defeat

Now assume $G$ is a minimum by order for total deficit at most
one and no dyadic cycle. For any nonempty $M$ for which (1)
gives $D(Q)=\sum_C(3-d_Q(C))_+\le1$, there is a simple cycle
$Z$ of $G$ with the following properties for a power $P\ge4$.

* Its length is $P+j$, where $j=|M\cap E(Z)|$ and $0<j<P$.
* No edge of $M$ is a chord of $Z$.
* For each triangle containing a matched edge, $Z$ uses at
  most one of the three edges of the triangle.

In fact any simple $P$-cycle in $Q$ lifts with these properties.
For each incidence of a quotient edge consider the set of
endpoints available in its class. The available choices at the
two ends are independent. For a single original edge both ends
are fixed, and in a double incidence one end is fixed while the
other can be either vertex of its pair.

At each visited class, use just one vertex whenever the two
incidence sets have a common member. Otherwise the class is a
matched pair, and the two different forced endpoints are joined
by the matched edge. The independent choices give a simple
cycle since classes are visited once and all are disjoint.
In particular a matched pair with both members visited uses
its matched edge. When a common neighbor of a pair supplies
an incidence from its triangle, both members of that pair
are available for this incidence. Thus the matched edge is
never used in this case. Using both other sides of the triangle
would visit both members without the matched edge, also
impossible.

The length is $P+j$ with $0\le j\le P$. Both extremes are
forbidden dyadic lengths. This proves the assertion using
minimality for the smaller graph $Q$. Conversely any cycle with
the three properties contracts to a simple $P$-cycle. Indeed
every class visited twice consists of the two ends of a
traversed matched edge, in consecutive positions.

## Two ways to meet the degree test

Choose the minimum also with fewest edges. High vertices
(those of degree at least four) are independent and the
neighbors of the possible degree-two vertex are cubic.

1. For every triangle with a high corner $h$, take the edge
   opposite $h$. All these edges together are a matching since
   their ends are cubic and no two triangles can share an edge.
   For each degree-four vertex on two triangles keep at most
   one of its two choices. **Every nonempty subset** of the
   resulting matching satisfies the test. Each pair has degree
   three in $Q$. A high vertex of degree $d$ loses at most
   $\lfloor d/2\rfloor$ and at most one when $d=4$. All
   remaining degrees stay unchanged.
2. On a triangle $abc$ of cubic corners, let $z$ be the exterior
   neighbor of $c$, of degree at least three. Select **both**
   $ab$ and $cz$. The edge $cz$ is outside triangles since $c$
   is cubic and $z$ cannot touch $a$ or $b$. The pair $ab$ has
   degree three in $Q$, and the pair $cz$ has degree $d_G(z)$
   after accounting for the double incidence to $ab$. Other
   degrees do not change. This works simultaneously on any
   family where the four-vertex sets $\{a,b,c,z\}$ are disjoint.

In the second construction a single opposite edge of a cubic
triangle can cost an additional deficit at the remaining corner.
Pairing that corner with its exterior neighbor prevents this
loss. In both constructions one still needs a **single**
selection blocking all possible witness cycles to contradict
minimality.
