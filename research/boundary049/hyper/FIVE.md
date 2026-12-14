# A trail through five-edge-connected terminals

**Theorem.** Let $G$ be a finite loopless multigraph with a set
$D$ of at least two marked vertices. Suppose every cut separating
marks has size at least five, and all unmarked vertices have
degree at most three. Then $G$ has a connected even subgraph
containing every mark.

Moreover, at a mark $t$ of degree five one can prescribe **any**
two or four incidences to use, with **any** perfect matching
of those incidences. The even subgraph stays connected after
splitting $t$ according to that matching, into one or two
vertices of degree two. In particular an Euler circuit can
respect the prescribed turns at $t$. There is no bound on
the degrees of other marks or the number of unmarked vertices.

We prove the prescribed assertion. For the plain assertion add
a fresh mark $t$ with five parallel edges to one original mark.
After the prescribed result for a pair, delete $t$ and its two
used edges. The remaining graph still connects all original marks
and is even.

## Reduction to a hypergraph

With two marks use five edge-disjoint paths between them by
Menger. They are internally disjoint by the degree bound, and
we retain the paths for the prescribed incidences.

With more marks, induct on the order, then on the number of
edges. Delete unmarked vertices of degree at most one and
suppress those of degree two, discarding resulting loops.
This retains the cut bound since the removed vertex can be
placed on a majority side of its neighbors in any cut. None
of the five incidences at $t$ can disappear without replacement
since its cut must still cost five. The suppressions lift by
subdivision.

Split on any cut of size five having at least two vertices
on each side and marks on both sides. In each resulting graph
contract the opposite side to a new mark of degree five,
discarding loops. The cut bound persists by lifting. First
solve on the side of $t$ with its prescription. The new mark
is visited once or twice in an Euler tour respecting that
prescription. Cutting the tour there gives an outside matching
on its used incidences. Solve the other side at its new mark
for exactly those incidences with this matching. Hence the
outside segments are joined into one circuit through all marks.
A segment may reverse, preserving the turns at $t$. Each used
cut edge is identified with its opposite copy just once.
Both induction calls have smaller order.

Now an edge between unmarked vertices may be deleted. It
cannot be on a cut of size five separating marks since both
sides would have at least two vertices. Thus in the remaining
case unmarked vertices are independent and cubic. Replace
three distinct neighbors by a triple on the marks. For just
two distinct neighbors retain a single ordinary edge between
them, realizable via the unmarked vertex. Ignore vertices
with a single neighbor. Keep direct edges as ordinary edges.
The resulting hypergraph $H$ still has every cut of size at
least five by majority placement. Its mark $t$ has degree
exactly five with its original incidences represented, since
no loss is possible there. Every hypergraph cut separating
at least two marks from at least two others has size at least
six by our split reduction.

## Prescribing the incidences

For each unwanted incidence at $t$ delete its ordinary edge
or shorten its triple to the pair of other ends. For a
prescribed pair this loses at most six from the sum of part
boundaries in any partition into $q\ge2$ parts, at most two
per incidence. The sum remains at least $5q-6$, sufficient
by [(1) of the parity lemma](PARITY.md). Take empty odd set.
The resulting subgraph must use both remaining edges at $t$.

For four prescribed incidences, after dropping the fifth,
split $t$ into $t_1,t_2$ according to the specified matching.
Write $K$ for the resulting hypergraph. Its two split marks
have degree two. We seek a connected even subgraph spanning
the marks of $K$, using centers in pairs as in the parity lemma.
This suffices since both split marks must use both incidences.

Every cut of $K$ has size at least two. Only cuts separating
$t_1,t_2$ need checking. A singleton split mark costs two.
Otherwise take the original cut of the other marks on one side,
excluding its split mark. Its cost was at least five, deletion
lost at most one, and including the split mark costs at most
two more in losses.

Apply the skeletal partition argument of [PARITY](PARITY.md)
to $K$. A connected anticonnected tree suffices as there.
Otherwise take its partition into $q\ge2$ parts. For $q=2$
the sum of boundaries is at least four, sufficient by (1)
for this partition. Thus $q\ge3$. If the split marks occur
in the same part the sum is at least $5q-2$. Otherwise merge
their parts and use the cut bound on $H$. Splitting parts
cannot decrease the sum, so
$$
  5q-7\ \le\ \sum_A d_K(A)
    \ \le\ 4q-6+u_3-v_3\ \le\ 5q-7 .
$$
Here $u_i,v_i$ count used and unused projected edges as in
the parity proof. Thus $u_3=q-1$, $u_2=v_3=0$, $v_2=q-2$.
Every merged partition cut had size five in $H$. The two
parts containing the split marks together have boundary at
most five, since their sum is unchanged on merging in $K$.

For $q=3$ both triples hit all three parts. There is just one
unused projected pair. Thus the part without a split mark
would have degree at most three, impossible
since it had at least five and lost at most one. For $q\ge4$
all parts of the merged partition are singletons in $H$.
Indeed a larger part and its complement each have at least
two marks, contradicting the split reduction. Thus our
partition in $K$ is also into singletons. Equality requires
a loss of two on the merged singleton partition, so the
unwanted incidence came from an ordinary edge. Shortening
a triple would lose just one.

We now have on the actual marks of $K$ a tree $T$ represented
by all $q-1$ triples and a forest $L$ of $q-2$ ordinary edges
with two components $X,Y$. Each vertex has degree at most
five in $K$, and $t_1,t_2$ have degree two.

## Resolving equality

There is a triple $E$ crossing $X,Y$ since $T$ is connected.
If any crossing triple has its chosen pair on one side, the
tree is anticonnected. Indeed only the partition $X,Y$ can
lack a crossing edge of $L$, and that triple witnesses this
partition. So assume each such triple has its chosen pair
crossing. Write $E=\{x,x',y\}$ with $x,x'$ in $X$, $y$ in $Y$
after interchanging names if needed. Say $xy$ represents $E$.

We seek a tree of chosen pairs **avoiding** $E$ whose unused
hyperedges connect all vertices. We will use $E$ in the unused
edges, counting it as two connections there. On the remaining
$2q-4$ edges consider two forest matroids

* choose one pair per hyperedge to form a forest,
* do the same after identifying the three members of $E$,
  disallowing loops.

These are indeed matroids. Use a column per hyperedge equal to
the formal linear combination of the oriented incidence columns
of its possible pairs, with independent variables as coefficients
over a rational function field. A nonzero minor is equivalent by
multilinearity to a nonzero minor for some choice of pairs, since
different choices give different monomials. Ordinary incidence
columns are independent exactly on forests. This also covers
the contracted version.

By the matroid union theorem of Edmonds it is enough that for
every subset $S$ of the remaining edges
$$
                         |S|\le r_1(S)+r_2(S)
$$
where the ranks refer to these two matroids. Indeed their
capacities are $q-1,q-3$ respectively, adding to $2q-4$.
A partition gives a spanning tree in the first and a connected
complement after including $E$ in the second. This is an
anticonnected tree as required.

Here is a short proof of the needed union criterion. For each
edge offer a choice of its column in the first representation
or its column in the second, in the direct sum of the two
spaces over a common rational function field. The rank sum is
the dimension spanned by all offers for $S$. Independent
representatives exist whenever every family of offers spans
at least its own cardinality. Induct on the number of offers,
with zero or one immediate. A nonempty proper subfamily
attaining equality can first be solved by induction. Quotient
by its span and solve the remainder by induction, since applying
the condition to a union with the tight subfamily proves the
condition in the quotient. If all nonempty proper subfamilies
have strict inequality, choose a nonzero representative for
any one offer. Quotienting by that line loses at most one in
each remaining dimension, so induction applies again. Lifting
the choices gives the required independent representatives,
which partition the edges according to their chosen space.

Suppose the inequality fails. Write $A$ for the triples of $S$
and $B$ for its ordinary edges. We have $r_1(S)\ge|A|$ by the
chosen tree and $r_2(S)\ge |B|-1$ by $B\subseteq L$, since
only identifying $x,x'$ can cost rank and $y$ was in the
other component. Failure forces both to be equalities.
In particular $B$ contains the entire $x,x'$ path of $L$.
Let $U$ be their component in $B$, and $W$ the component
of $y$ in $B$.

The edges of $A$ with their original chosen pairs form a forest
$F\subseteq T-E$. By the first equality every edge of $B$
has both ends in a component of $F$, or it could augment $F$.
By the second equality every triple of $A$ lies within one
component of $B$ after the identification of $E$. Otherwise
some pair of this triple could augment a spanning forest of
the identified $B$. Thus $U,W$ each lie in a component of
$F$, and a triple meeting $U$ in $A$ is contained in $U\cup W$.
The two components of $F$ containing $U,W$ are distinct, since
$x,y$ are separated by removing their tree edge. No triple of
$A$ can meet both $U$ and $W$, since it would have its chosen
pair crossing $X,Y$. Therefore $U$ supports $|U|-1$ internal
triples as well as $|U|-1$ internal ordinary edges.

Counting degrees on $U$ and remembering that the additional
triple $E$ has **two** ends there, we obtain
$$
 d_K(U)\le5|U|-3|U\cap\{t_1,t_2\}|-5(|U|-1)-1 .
$$
If $U$ contains either split mark this is at most one,
contrary to the cut bound of two. Otherwise the same count
works in $H$ using its degree five on every mark. All the internal
edges persist, and $E$ still crosses with two ends in $U$.
The bound in $H$ is at most four, again impossible. This proves
the rank inequality, completes the equality case and proves
the theorem.
