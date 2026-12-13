# Combining different passage lengths in a prescribed order

Here is a variant of the [chain construction](CHAIN.md) for alternatives
whose lengths need not differ by one or two. Only a collective gcd
condition is required. The passage hypotheses below are explicit.

Let $G$ be a finite simple graph of sufficiently large order $n$, and set
$$
  D=\exp(10^{-6}\sqrt{\log n}),\quad W=\lceil D^{30}\rceil,
  \quad h=\lceil D^{35}\rceil,\quad t=\lceil n^{1/10}\rceil.
$$
Suppose $G$ has vertex expansion $\xi(G)\ge1/D$ as defined in the
[expansion theorem](README.md). In particular $\log n\le D$ and
$D^b=n^{o(1)}$ for every fixed $b$.

A unit consists of two disjoint trees of order $t$ and diameter at
most $D^5$, one landing vertex in each, and two simple paths between
the landings. Each path meets the trees just at the landings.
Their respective lengths are $a$ and $a+w$, with $1\le w\le D^{30}$.
Their union apart from the two landings is a connected core of order
at most $D^{30}$. The two paths may intersect each other arbitrarily.

**Theorem.** For each odd prime $p\le W$ and for $p=4$, suppose we have
$\lfloor n^{1/20}\rfloor$ units with $p\nmid w$. All the units in
these families are mutually vertex-disjoint, including their trees.
Then $G$ contains a simple cycle of length $2^j$ for some $j\ge2$.
In particular it suffices to provide these families for every
integer between $3$ and $W+1$.

## Scheduling the choices

Index the required moduli in any order, with $r\le W$ of them.
In each family keep a most frequent value of $w$ and all the units
with that value. Each supply has size at least
$\lfloor n^{1/20}\rfloor/W$. Write $w_1,\ldots,w_r$ for the
selected values. Their gcd $g$ is one or two. Indeed an odd prime
divisor would be at most $W$ and excluded by its own family, and
the family for four excludes a factor of four.

Use
$$
                         m=\lfloor n^{1/40}\rfloor
$$
members, taking the families in this order repeated periodically.
Choose the first member arbitrarily in its family and orient its
trees as entry and exit. To construct the connections, forbid
the first entry landing, all retained cores including unused ones,
and all vertices of the connections made so far. As in the
[short connection proof](CHAIN.md#a-series-of-short-choices),
each connection includes the portions inside the two trees from
the landing vertices. It costs fewer than $D^7$ vertices. The
inductive bound on the forbidden count is thus
$$
           1+r\lfloor n^{1/20}\rfloor W + mD^7 = o(t/D).
$$
The current exit tree is intact, as are both trees of every
still eligible unit.

In the graph avoiding the forbidden vertices, take a shortest
path from the current exit tree to the union of both trees of
every eligible member of the **next prescribed family**. The
path has length at most $D^4$. Indeed balls starting at either
set contain at least $t$ vertices and grow by a factor at least
$1+1/(2D)$ up to half the graph order, so two such balls meet
within $O(D\log n)$ steps. By shortestness the path has no
internal vertex in the starting or target sets. Use the reached
member next, with its reached tree as entry. Append the two
tree portions at the ends, costing at most $2D^5$ additional
edges. This proves the inductive bound and leaves the new exit
tree intact.

Discard any other unused member whose trees were touched by this
connection. The total number discarded or selected is at most
$m(D^7+1)$, smaller than the supply of **each** family. Thus
each target set is available when required. Reservations from
earlier steps prevent using any connection vertex twice.
The initial reserved landing and the untouched final exit tree
protect the two ends. All passage choices now concatenate simply,
since the cores and the landings in separate units are disjoint,
and the connections avoid every core.

## Even closures with variable interiors

Let $Z$ consist of the two paths of every selected unit together
with all the connections. In order, group the two paths of each
member, **including both landings**, with the interior of its
following connection if there is one. Ignore all other edges.
Each group is connected, has at most $h$ vertices, and meets
the next by just one edge in this construction. This convention
also permits a shorter passage consisting of one edge.
In particular $m\le |Z|\le mh$. On the base path using the
shorter passages let $z_i$ be the distance from the first
entry landing to the entry landing of member $i$. The $z_i$
increase strictly with successive differences at most $h$.

In each group extend its part of the base path to a spanning
tree of that group, possible by connectedness. The successive
joining edges make one tree on $Z$ containing the base path.
[Pruning at $Z$](README.md#pruning-while-retaining-contacts)
costs $o(n)$ since $mhD=o(n)$. It leaves an induced graph $R$
of expansion at least $1/(8D)$, with at least $m/(D+1)$ vertices
of $Z$ adjacent to it. Take a breadth-first spanning tree of
$R$, of diameter at most $D^5$ by the
[diameter bound](README.md#deletion-and-regrowth).

Choose one edge into $R$ from each group with such an edge.
Keep a larger parity class of the sums of the two endpoint
depths in the respective trees. As in the
[chain argument](CHAIN.md#actual-simple-cycles-over-many-different-spans),
the retained marks $X$ among the $z_i$ satisfy
$$
               |X|\ge m/(2h(D+1))\ge m/D^{38}.               \tag{1}
$$
Take any two retained marks $z_i<z_j$ and put $d=z_j-z_i$.
The two tree paths between the respective endpoints and the
two chosen edges form an even simple cycle, also if the tree
path in $R$ has length zero. Its length $B$ satisfies
$$
                         |B-d|\le5h.                        \tag{2}
$$
The path in the tree on $Z$ differs in length from the base
segment by at most $2h$, the cost of reaching the two contacts
inside their groups. The rest costs at most $D^5+2$ edges.
Every **strictly intervening** group is traversed along its
base path from entry through exit. Switching any subset of
these passages retains simplicity, including at the end groups
and the return through $R$.

## An interval of attainable increases

Put $K=8W^2$. For these same two marks, every even increase in
$$
                           [K,d/h-K]                         \tag{3}
$$
is attainable. To prove this let $N=j-i-1\ge d/h-1$. When
(3) is nonempty we have $N\ge2K-1$. The $N$ available
weights are consecutive in the periodic order. Divide them by
$g$ and let $A=\max_s w_s/g$. The normalized period has gcd
one and all its entries lie in $[1,A]$.

Reserve $2A$ consecutive complete periods, allowing a cyclic
shift. This takes $2Ar\le2W^2$ entries. The normalized
values generate all residues modulo $A$ by nonnegative sums,
since the gcd is one and inverses in this finite group are
positive multiples. Each residue has a representation with
at most $A-1$ terms, by removing any repetition among the
successive partial residues, including the initial zero.
The first $A$ periods suffice for such a representation,
using at most one term per period, with total at most
$A(A-1)$. Thus any integer from $A^2$ to $A^2+A-1$ can
be reached by choosing its residue this way and then adding
at most $A$ copies of $A$ from the other $A$ periods.
This also covers $A=1$.

The resulting interval of $A$ consecutive integers extends
by the full amount of each remaining normalized weight, by
optionally adding it. The upper endpoint is at least
$A^2+A-1+N-2Ar$. Restoring the factor $g$ therefore gives
every multiple of $g$ from $gA^2\le K$ through at least
$N-2Ar\ge d/h-K$. Since $g$ divides two, this proves (3).
In particular no choice outside these two marks is used.

## Placing a power

Let $q$ be the least power of two at least $128h$. Apply the
[paired-bin argument](CHAIN.md#a-simultaneous-choice-of-span-and-length)
to each half-open interval of dyadic integer length
$V\ge T=16q(K+h)$ with integer endpoints. In its $q$ equal
bins pair $i$ with $i+q/2-2$ for $2\le i<q/2$, numbering
from zero. Occupied bins in one pair give retained marks with
$$
                    V/2-3V/q<d<V/2-V/q.
$$
Then (2) gives
$$
             K<V/q-5h<V/2-B<4V/q\le V/(32h)<d/h-K .
$$
For the last inequality use $d>V/3$ and $V\ge16qK$.
The target increase $V/2-B$ is even, so (3) gives a simple
cycle of length $V/2$.

Suppose there is no such cycle. At most $q/2+2\le3q/4$ bins
can be occupied in each subdivision. Start at $[0,V_0)$ for
the least power of two $V_0>mh$ and recurse down to lengths
below $T$. Counting the integer positions remaining, with
$\theta=\log(4/3)/\log q$, gives
$$
                        |X|\le V_0(T/V_0)^\theta .
$$
Indeed the number of subdivisions along each retained branch
is at least $\log(V_0/T)/\log q$, each costing a factor
$3/4$ of the available length. By (1) and $V_0\le2mh$,
$\log(V_0/|X|)\le75\log D$ for sufficiently large $n$.
But $\log q\le36\log D$ and $\log(V_0/T)\ge(\log n)/50$
since $T=n^{o(1)}$. Together these force
$$
          75(\log D)^2\ge\frac{\log(4/3)}{36\cdot50}\log n ,
$$
contradicting $(\log D)^2=10^{-12}\log n$. This proves the
theorem. The hypothesis supplying the disjoint units remains
separate from this placement argument.
