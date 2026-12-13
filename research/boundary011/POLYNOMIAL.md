# Selecting a uniform subdivision by parity and an incidence count

Write $D(Q)=\sum_{u\in V(Q)}(3-\deg_Q u)_+$. A **double subdivision**
here means replacing every edge of a nonempty simple graph $Q$ by
a path of length **two**, with a different middle vertex for each
edge, all outside the branch set. The selected subgraph need not be
induced. We require $D(Q)\le1$.

**Selection theorem.** Let a finite simple bipartite graph have
parts $U,V$ with $U$ nonempty. Call $U$ the columns and $V$ the
rows. Suppose the row degrees are at most three and the edge count
$m$ satisfies
$$
                     m\ge 2|U|+|V|-1.                         \tag{1}
$$
Then there is a simple four-cycle or a double subdivision as above
with all branch vertices in $U$ and all middle vertices in $V$.
There is no degree bound on the columns. The rows may have degree
zero, although removing isolated rows first can improve the test.

The proof uses the elementary polynomial summation argument behind
Chevalley–Warning. The tight case in (1) needs an additional
double count. This is a written proof. The Lean theorem
`Erdos64.parity_selection` in
[ParitySelection.lean](../../Erdos64/ParitySelection.lean)
proves a separate [cubic-column parity criterion](PARITY.md).
The argument below allows arbitrary column degrees.

## Local choices and the resulting graph

Use one bit $x_e$ on each edge, and work over $\mathbb F_2$.
A bit equal to one selects that incidence. At a column $u$ and
a row $v$ use the polynomials
$$
 p_u=1+\sum_{e\ni u}x_e+
           \sum_{\{e,f\}\subseteq E(u),\ e\ne f}x_e x_f,
 \qquad q_v=1+\sum_{e\ni v}x_e,
$$
where the quadratic sum uses each unordered pair once. At selected
degree $d$, the column value is $1+d+\binom d2$ modulo two.
It is one at zero and vanishes at degrees one and two. We only
need the implication that a column with value one has selected
degree zero or at least three. A row of value one has selected
degree zero or two by the degree bound.

Start with the product of all column and row factors. Consider
either of these single changes, one at a time.

* Omit a row factor $q_v$.
* Replace a column factor $p_u$ by $1+\sum_{e\ni u}x_e$,
  requiring even selected degree at $u$.

**Any nonzero assignment with changed product equal to one suffices.**
In the first case, if the exceptional row is odd, deselect just one
edge there. The column losing it had at least three selected edges.
Consequently the remaining active columns still form a nonempty set,
and at most one has selected degree two while all others have at
least three. In the second case a nonzero exceptional column already
has even degree at least two and every row has even degree.

Now take the active columns as branch vertices. Each used row has
exactly two selected edges, joining it to distinct branch vertices.
Join these two vertices by an edge of $Q$ with that row as its
middle vertex. Two rows giving the same pair would form a simple
four-cycle. Otherwise $Q$ is simple, the branch degrees are just
their retained selected degrees, and $D(Q)\le1$. Distinct rows
are distinct middle vertices and the two parts are disjoint. This
gives the asserted subdivision.

In particular the order $q$ of the graph thereby obtained satisfies
$2(|U|+|V|)\ge 2q+2|E(Q)|\ge 5q-1$. This bounds the order needed
in the smaller-graph hypothesis even when $H$ is spanning.

## Summing the polynomials

For any polynomial of degree at most $m$ in the $m$ edge variables,
its sum over all binary assignments equals the coefficient of
$\prod_e x_e$ modulo two. Indeed a monomial missing even one
variable cancels by summing over that bit. A monomial using every
variable must use each exactly once, by the degree bound, and
contributes one.

Suppose the selection theorem fails. For **each** of the changed
products above, the only assignment with value one must then be
the zero assignment, which does have value one. Hence its sum is
one. But each changed product has degree at most
$2|U|+|V|-1$. If (1) is strict the sum must vanish, a contradiction.
This already proves the theorem with one unit to spare.

## The exact boundary

Let $m=2|U|+|V|-1$. Assign each edge to one of its two endpoints.
The usual demands are two assigned edges at each column and one
at each row. For a vertex $z$ write $N_z$ for the number of assignments
meeting these demands exactly except that $z$ receives one fewer.

In the changed product for $z$, to obtain $\prod_e x_e$ we must
take a term of degree equal to its demand from each factor. Indeed
the sum of all these individual degree bounds is $m$. For an omitted
row use the constant one, of degree zero. Each such choice contributing
the required monomial assigns each edge to the endpoint whose term
uses its variable, and conversely each counted assignment gives one
such choice. Thus the coefficient equals $N_z$ modulo two. The
summation argument forces
$$
                              N_z\equiv1\pmod2
                      \qquad\text{for every }z\in U\cup V.      \tag{2}
$$

Fix any column $u$. In an assignment counted by $N_u$ exactly one
incident edge is assigned to $u$. Choose any of the other
$\deg(u)-1$ edges $uv$, assigned to its row $v$, and reassign it to
$u$. Now the short vertex is $v$. Conversely in every assignment
counted by $N_v$, row $v$ receives zero edges, so the edge $uv$
is assigned to $u$ and can be moved back in just one way. This is
a bijection, hence an **integer** identity
$$
               (\deg(u)-1)N_u=\sum_{v\in N(u)}N_v .
$$
In particular $\deg(u)\ge1$ since (2) gives $N_u>0$.
Reducing the identity modulo two gives $\deg(u)-1\equiv\deg(u)$,
impossible. This proves (1) including equality.

## Both orientations in an arbitrary bipartite graph

**Corollary.** Every nonempty finite simple bipartite graph $H$
with $D(H)\le3$ contains a simple four-cycle or a double subdivision
of a graph with deficit at most one, provided $H$ has at least
two vertices.

Use parts $U,V$ and write $T_U,T_V$ for the contributions to
$D(H)$ on the two sides. Both parts are nonempty since an edgeless
graph of order at least two has deficit at least six. With $V$ as
rows, retain independently at each row exactly
$\min(3,\deg_H v)$ incident edges, leaving $3|V|-T_V$ edges.
Trimming at the rows imposes no condition on the column degrees.
If the selection bound fails in this orientation then
$$
                        2(|V|-|U|)\le T_V-2 .
$$
Starting afresh with $U$ as rows gives the reverse test.
Failure in both directions would imply $D(H)\ge4$. Thus at
least one orientation works. More generally this proof applies
to any selected bipartite subgraph of an ambient graph. Extra
edges within the parts or elsewhere do not affect the construction.

At $D(H)=4$ failure of both tests requires equality in both
bounds. In particular $T_U,T_V$ must be even, and
$2(|V|-|U|)=T_V-2$. This is a restriction on the cases still open
to the test. It does not say that a subdivision is impossible at
equality.

## Consequences for minimality

Use the [order minimum with one allowed deficit](../../docs/TERMINAL_SELECTION.md).
Suppose a dyadic-free minimum $B$ contains any bipartite subgraph
$H$ of order at least two with $D(H)\le3$, **even a spanning one**.
A four-cycle is impossible. The resulting $Q$ has order at most
that of one side of $H$, strictly less than $|V(B)|$, and
$D(Q)\le1$. By minimum order $Q$ contains a simple dyadic cycle.
Expanding its edges through their assigned middle vertices gives
a simple cycle in $B$ with twice the length, also dyadic. The
branch vertices occur once before return and the middle vertices
are disjoint from them and from each other. This contradicts the
minimum.

In particular **no single edge deletion can make this minimum
bipartite**. Such a deletion costs at most two additional units of
deficit. This excludes the entire
[one-edge case](../boundary010/switch/README.md), including
irregular degrees. It also implies that every bipartite subgraph
on at least two vertices with deficit four must satisfy the rigid
two-orientation equalities above. The argument does not force
every hypothetical minimum to admit a bipartizing edge or supply
a general solution of Erdős 64.

## Excluding deficit four in the subcubic case

**Theorem.** In the same one-exception minimum $B$, every bipartite
subgraph $H$ on at least three vertices of maximum degree at most
three satisfies $D(H)\ge5$. In particular, **a cubic minimum cannot
be made bipartite by deleting two edges**. The ambient minimum in
the first assertion may have unbounded degree.

Suppose $D(H)\le4$. A forest on $h\ge3$ vertices has deficit at
least $3h-2(h-1)=h+2>4$, so $H$ has a cycle. If there is an isolated
vertex or a leaf, deleting it reduces the deficit by at least one
and preserves a cycle. This contradicts the preceding deficit-three
result. We can therefore assume that $H$ has exactly four degree-two
vertices, called terminals, and all other degrees are three.

Write $U,V$ for its parts. Equality of the degree sums gives
$3(|U|-|V|)=T_U-T_V$. The difference on the right belongs to
$\{-4,-2,0,2,4\}$ and must be divisible by three. Thus each side
has two terminals and $|U|=|V|=n$. Since $H$ has a cycle and
no four-cycle, $n\ge3$.

### A coloring forced by failure of the first subdivision

Take the incidence vectors in $\mathbb F_2^V$ of the neighborhoods
of the $n-2$ cubic vertices in $U$. They are linearly independent
and their span $L$ contains no unit vector. Indeed a dependence or
a unit vector in the span would give a nonempty selection of those
cubic vertices with at most one odd row in $V$. Select all edges of
the chosen columns and discard one edge in the odd row if necessary.
As before this gives a double subdivision with deficit at most one,
impossible by minimum order.

The quotient $\mathbb F_2^V/L$ has dimension two. Color each
$v\in V$ by the class of its unit vector. All colors are nonzero,
so there are just three possibilities. Each cubic vertex of $U$
sees all three colors since its neighbors' colors sum to zero, and
two equal ones would force the third to vanish. Each terminal in
$U$ sees two different colors. Otherwise its two neighbors' unit
vectors sum to an element of $L$. Select the two edges of that
terminal and all edges of a set of cubic columns representing this
element. All rows then have even selected degree. The selected
terminal is the only deficient branch vertex, again a contradiction.

### Pairing colors gives a smaller bipartite graph

Choose any two of the three colors. Use **all vertices of $V$ of
those colors** as branch vertices. For each $u\in U$ seeing both
colors, join its unique two corresponding neighbors by one edge,
represented by the two-edge path through $u$. The resulting graph
$Q$ is bipartite between the two colors and has at least two
vertices, since a cubic column exists. It is simple by absence
of four-cycles in $H$. Every simple dyadic cycle in $Q$ would
expand through different middle vertices to a simple dyadic cycle
in $H$.

The deficit of $Q$ is the number of terminals of $V$ in the two
chosen colors, plus the number of terminals of $U$ whose **missing**
color was chosen. Indeed each chosen branch vertex retains one
incidence for each neighboring cubic column. A terminal column
seeing both colors also retains both incidences. If its missing
color was chosen, it sees exactly one of the two chosen colors and
costs one incidence there. All losses add exactly since $H$ is
subcubic and no edges are duplicated.

Over the three possible pairs of colors, each of the four terminals
contributes twice. The sum of deficits is eight, so for some pair
$D(Q)\le2$. Apply the bipartite deficit-three corollary **to $Q$**.
A four-cycle in $Q$ already gives an eight-cycle in $H$. Otherwise
$Q$ contains a double subdivision of a nonempty graph $Q'$ with
$D(Q')\le1$. Its order is at most $|V(Q)|\le n<|V(B)|$, so
minimum order gives a simple dyadic cycle in $Q'$. Its two successive
expansions are simple and multiply its length by four. This final
contradiction proves the theorem.

If $B$ is cubic, deleting two edges leaves maximum degree at most
three and costs four units of deficit, even when they share an
endpoint. The resulting spanning graph cannot be bipartite.
The argument uses the subcubic assumption on $H$ in constructing
the coloring and counting the losses. An irregular bipartite
subgraph with deficit four is a separate case.

## Finite checks of the proof

[This script](orientations.py) checks two explicit families. For
one through four labeled columns and zero through five rows, generate
all multisets of subsets of at most three columns. This identifies
only permutations of the rows, which preserve the tests. For five
or six labeled columns take distinct two-element rows in every
combination of size at least $2|U|-1$, exactly the qualifying sizes
for such rows. In both families keep only matrices satisfying (1).

For each survivor check for a repeated pair in different rows, then
if necessary try all choices of zero or one pair per row. Verify
the active column degrees directly. At equality also count every
assignment to endpoints by choosing each row's edge or skipping
the one deficient row, then checking the column demands. Test the
integer identity at every column and the failure of simultaneous
oddness. Of 4,209 qualifying matrices, 2,257 have squares and
1,952 give subdivisions by the second test. There are 2,678 tight
cases. These finite checks are additional controls on the argument.
