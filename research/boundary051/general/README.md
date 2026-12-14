# Few high vertices, arbitrarily many incident edges

Let $G$ be simple on $n$ vertices. Write $D$ for the sum of the
positive deficits from degree three. Suppose adding $e$ edges
on these vertices gives a 3-connected graph. Take any set $Y$
containing all vertices of $G$ of degree at least four. Write
$R=G-Y$ and $T=N_G(Y)\setminus Y$. Count the boundary $b(C)$
of a set in $R$ **in $R$**, so edges to $Y$ are free. In particular
nothing requires $R$ to be connected, bridgeless or cubic.

A reduction on a connected set $C$ in $R$ uses a nonempty subgraph
of $G[C]$, optionally adding one fresh vertex adjacent to a
subset of the retained vertices in $T$. We count only reductions
which are dyadic-free and have $D\le2$. Here and below dyadic
cycles are simple and have length a power of two at least four.

**Theorem.** Fix $a\ge4$ and $\epsilon>0$. There exist
$N,M,\delta,\rho>0$ such that if $n\ge N$ and $e+|Y|\le\delta n$,
at least one of the following holds.

1. There is a dyadic cycle in $G$.
2. At least $\rho n$ pairwise disjoint connected sets in $R$
   of order at most $M$ admit reductions as above, of order
   at most $M+1<n$.
3. With at most $\epsilon n$ exceptions, every vertex of $R$
   belongs to a connected set $C$ of order in $[a,M]$ with
   $b(C)\le4$. Moreover with at most $\epsilon n$ exceptions,
   every **contact** in $T$ lies in such a $C$ satisfying
   all the following stronger requirements.
   * $R[C]$ is 2-connected and contains at least $a$ contacts.
   * $b(C)$ is **three or four**. Every contact in $C$ has
     degree two in $R[C]$ and exactly one neighbor in $Y$.
     All exits in $R$ have distinct ends in $C$, each a
     noncontact.
   * Join a single fresh vertex to **all** contacts in $C$.
     The result is dyadic-free, of deficit exactly $b(C)$,
     and every nonempty subgraph has deficit at least three.
     Its only high vertex is the new vertex. In particular no
     two contacts have a simple path of length $2^k-2$ in
     $R[C]$, for any $k\ge2$.
   * Adjoining one further vertex to the inner ends of the
     $b(C)$ exits gives a **3-connected** simple graph. The
     two added vertices are nonadjacent with disjoint
     neighborhoods. All other vertices are cubic.

The coverings in 3 allow overlaps. Thus on a sequence with
$|T|=\Omega(n)$ and $e+|Y|=o(n)$ avoiding 1 and 2 at every
fixed scale, the last outcome forces pieces with arbitrarily
many contacts and only three or four other exits. At **each**
fixed contact threshold there are linearly many pairwise disjoint
such pieces, by bounded order and maximum degree three in $R$.
The high vertex in each piece can represent many different
original vertices. The repeated contacts need not use repeated
pairs of them.

For example the theorem applies with $e=0$ to 3-connected
graphs of minimum degree three with a sparse set of high
vertices. For the [open minimum](../../boundary048/local/REDUCTION.md#uniformity-and-applications)
one takes $e=1$, and least order over **all** graphs of
deficit at most two rules out outcome 2. For the actual
[seven-region reduction](../../boundary046/obstruction/README.md)
one may use the physical graph before the three ports are
closed. It becomes 3-connected on adding edges between the
ports, by projecting paths through the missing vertex.
The sparseness test then counts high vertices *also* inside
the pieces. A smaller reduction of deficit one or two need
not be a counterexample to the original conjecture.

In particular, to rule out a positive density of contacts
in the sparse case, apart from the smaller reductions, it
would suffice to prove a uniform bound on $d(z)$ in the
following **two-vertex formulation**. Take a 3-connected
simple graph $J$ with two nonadjacent vertices $z,t$ having
disjoint neighborhoods, all other vertices cubic,
$d(t)\in\{3,4\}$, and $J-\{z,t\}$ 2-connected.
Require $J-t$ to be dyadic-free and every nonempty subgraph
of $J-t$ to have deficit at least three. This is a single
large-degree vertex problem. Such a bound would imply that
$o(n)$ high vertices also account for only $o(n)$ edges
in the regime above. Indeed $|T|=o(n)$ would follow on
choosing $a$ above the bound. Edges meeting $Y$ then lie in
the dyadic-free graph induced on $Y\cup T$, of uniformly
bounded average degree. No such degree bound is assumed
in the proof.

## When the reductions use only actual vertices

Suppose every nonempty vertex-proper subgraph of $G$ has
deficit at least three, as in the physical region of packet
046. Then **each** support in outcome 2 sees at least two
distinct members of $Y$. Otherwise the fresh vertex could
be represented by the one actual neighbor, giving a smaller
subgraph of $G$ itself. If the fresh vertex has no retained
edge, just omit it.

Thus outcome 2 supplies a family of at least $\rho n$ paths
between distinct members of $Y$, with disjoint nonempty
interiors in $R$ and at most $M+1$ edges per path. In
particular 3 holds unconditionally for these dyadic-free
inputs when there is at most one high vertex and we take
exactly the high vertices for $Y$. It also holds if the
members of $Y$ have pairwise distances greater than $M+1$.

Another sufficient condition, after decreasing $\delta$
depending on $s$, is exclusion of the minor $K_{2,s}$ in
$G$, for fixed $s\ge2$. Indeed fewer than $s$ paths of
the family can use the same pair, or their disjoint
interiors give this minor. The simple graph on $Y$ of
distinct pairs is itself a minor, by contracting along
one path per pair. It excludes $K_{s+2}$ as a minor, so
has $O_s(|Y|)$ edges. For completeness, a nonempty simple
graph with at least $2^{r-2}$ edges per vertex has a $K_r$
minor for $r\ge2$. This is immediate for $r=2$. Otherwise
take a least-order nonempty minor still meeting the density.
Contracting any edge must lose more than $2^{r-2}$ edges,
so every edge has at least $2^{r-2}$ common neighbors.
The neighbors of a nonisolated vertex induce a graph of
minimum degree at least $2^{r-2}$. Induction gives a
$K_{r-1}$ minor there, which the vertex extends. The
resulting linear bound on the family of paths is
incompatible with $\rho n$ paths for sufficiently small
$\delta$. These conclusions require no comparison with a
least-order graph among all graphs of deficit at most two.

## Deleting the high vertices

Argue along a sequence of dyadic-free graphs with $n\to\infty$,
$|Y|+e=o(n)$ and only $o(n)$ disjoint sets admitting reductions
at every fixed order bound. We work in $R$, retaining the
marks $T$. At any fixed radius the neighborhood in $R$ of
$o(n)$ vertices has size $o(n)$.

The following statements hold away from $o(n)$ exceptional
vertices at each fixed size bound $L$.

* Vertices of $R$ have their original completed degrees in
  $G$, and have at most one neighbor in $Y$. Indeed the
  endpoints of added edges are negligible. A vertex seeing
  two different members of $Y$ supplies a two-edge path
  between them. There are $O(|Y|)$ such vertices by the
  [fixed-length count](../../boundary041/recursive/UNIVERSAL.md#two-counting-facts).
  Thus away from exceptions $d_R=2$ on $T$ and $d_R=3$ elsewhere.
* On **every** connected set $C$ of order at most $L$ avoiding
  the exceptions, joining a fresh vertex to $T\cap C$ gives
  a dyadic-free graph, all of whose nonempty subgraphs have
  deficit at least three. To see dyadic exclusion, take any
  disjoint family of violating sets. Open the cycle at the
  fresh vertex and use the original contacts into $Y$.
  Equal external ends are impossible. For a fixed cycle
  length $P$ this gives internally disjoint $P$-edge paths
  between distinct members of $Y$. Repeated pairs give a
  $2P$-cycle. A dyadic cycle on distinct pairs lifts with
  lengths multiplied by $P$. The average degree bound of
  Liu and Montgomery therefore gives $O(|Y|)$ paths for
  each $P\le L+1$. A violation of the deficit assertion
  after dyadic exclusion gives a reduction, except possibly
  for the isolated fresh vertex alone, which has deficit
  three. A maximal disjoint family of all violations thus
  has size $o(n)$. Its radius-$L$ neighborhood covers all
  violating sets.
* In particular, if $|T\cap C|\ge3$, then $b(C)\ge3$,
  since the completed contact vertex costs zero deficit
  and the original vertices cost exactly $b(C)$ in total.

Also, for every fixed $L$, only $o(n)$ vertices belong to
connected sets of size at most $L$ having at most one external
neighbor in $R$. This follows from the
[bounded reduction argument](../../boundary048/local/REDUCTION.md#bounded-reductions-when-condition-2-fails),
which uses exactly the fresh vertex and possibly includes the
one external neighbor in a connected support. That argument
works with this prescribed $Y$, since $R$ has uniformly
bounded degree. It follows in particular that $R$ has $o(n)$
components, by first bounding the number of components above
order $L$ by $n/L$.

Now the [local splitting and path theorem](../../boundary048/local/README.md)
applies to $G$ with this choice of $Y$. Thus $R$ is uniformly
hyperfinite, and any $o(n)$ vertex-disjoint simple paths in $R$
cover $o(n)$ vertices. We use both conclusions.

## The packing step without a lower bound on connectivity

For **any** family of 2-connected witnesses in $R$ let $p_d$
be the maximum number of disjoint connected sets each containing
a witness and having boundary at most $d$ in $R$. We claim
$$
             p_4=o(n)\quad\Longrightarrow\quad
             p_d=o(n)\quad\text{for each fixed }d.
$$
Here is the adaptation of the
[packing proof](../../boundary049/packing/README.md#reducing-an-arbitrary-fixed-boundary-to-five).
Take the least $d>4$ failing the claim along a subsequence.
There are linearly many disjoint qualifying sets of boundary
at most $d$, still linearly many with order bounded by some
fixed constant. In each take an inclusion-minimal such subset.
Discard those containing any qualifying set of boundary below
$d$, at cost $o(n)$. Discard those containing a connected set
with at most one external neighbor, again at cost $o(n)$ by
the fixed order bound.

Each remaining piece has boundary $d$ and no bridge. Indeed
in a bridge split one side still contains the entire witness,
and the other side has boundary at least **two**. Thus the
witness side has boundary at most $d$, contradicting inclusion
minimality even in the equality case. Since $R$ is subcubic
the pieces are 2-connected and have distinct inner exits.

For clarity, make the following choices in the rest of the
packing argument. Take a maximal disjoint family of minimal
qualifying sets of boundary below $d$. Mark one vertex and
all inner boundary vertices of each. Also mark one vertex
per component of $R$. The resulting set $X$ has size $o(n)$
and hits every qualifying connected set of boundary below
$d$, by minimality and connectivity. Discard the candidates
meeting $X$ and identify $X$ to $z$. Every cut separating
a whole remaining candidate from $z$ costs at least $d$.

Choose a maximal nonadjacent subfamily of candidates at each
of which $d-5$ exits can be deleted simultaneously while
retaining the cut bound five for **all** candidates. If
only $o(n)$ were selected, linearly many unselected candidates
would be nonadjacent to all selected ones. At each such piece
try deleting any $d-5$ exits. A failing trial gives a pretrial
bond of size between five and $d-1$ separating a candidate
from $z$ and containing a trial edge. Indeed minimize among
the pretrial edges of a failed cut inside the component of $z$,
using connectivity of the candidate. The side away from $z$
contains an endpoint of an earlier successful deletion, since
otherwise it was a qualifying set of boundary below $d$
missing $X$. On undoing the identification every component
of the other side meets $X$.

Apply the [tree deletion argument](../../boundary049/packing/README.md#a-small-set-controls-every-short-bond-meeting-it-on-both-sides)
to this common pretrial subgraph of $R$ with $X$ and both
ends of successful deletions marked. In every component
meeting both sides, each side has a path from every vertex
to a mark on that side. This suffices for the argument, which
uses only bounded degree and the path bound. Thus all these
bonds together have $o(n)$ edges, impossible since each
trial needs one at its own candidate.

Consequently linearly many pieces can be selected. Contract
only these to marks and mark $z$. The
[five-edge terminal theorem](../../boundary049/hyper/FIVE.md)
applies, since every cut separating marks costs at least
five and unmarked degrees are at most three. Each selected
piece has exactly five exits after deletion. In a connected
even support through the marks its two or four used ends
can be realized by disjoint paths inside it, preserving
a single tour by Menger as in the
[original lifting step](../../boundary049/packing/README.md#lifting-without-a-length-assumption-on-the-quotient).
Opening at $z$ costs at most $3|X|/2$ paths. Their coverage
contradicts the path bound. This proves the claim.

## Bridge trees and contacts

Suppose first that a positive fraction of vertices have no
connected set as in 3 even with upper order bound $L_n\to\infty$.
Flag them and use as witnesses all 2-connected subgraphs of
order at least $a$ containing a flag. Thus $p_4\le n/L_n$,
so $p_d=o(n)$ for every fixed $d$.

For the stronger contact assertion, instead flag a positive
fraction of vertices in $T$ not in any required piece of
order at most $L_n$. Use as witnesses the 2-connected
subgraphs with at least $a$ contacts containing a flag.
Again $p_4=o(n)$. Otherwise there are linearly many disjoint
qualifying sets of some fixed bounded order. Trim them to
minimal qualifying connected subsets of boundary at most
four. Away from the negligible exceptions above the bridge
argument again gives 2-connectivity. The full assertion
on contacts follows there, because the boundary is at least
three, every contact already needs both its neighbors within
the piece, and no exit can repeat at a vertex of internal
degree at least two.

To see the last connectivity assertion, call the two added
vertices $z,t$ respectively, and the resulting graph $J$.
Deleting $t$ and at most one
other vertex leaves a connected graph by 2-connectivity of
$R[C]$ and $d(z)\ge4$. If $t$ remains and there is a
component away from $t$ after at most two deletions, it
contains no neighbor of $t$. Include with it each deleted
vertex having at least two neighbors in the component.
Every omitted deletion costs at most one lost incidence
and each restored vertex costs at most one deficit, giving
a nonempty subgraph of $J-t$ with deficit at most two.
This is impossible. Thus all the requested properties hold,
contradicting the flags.

In either case delete at most $\sigma n$ vertices of $R$ leaving
components of order at most a fixed $L=L(\sigma)$. Components
meeting the exceptional sets at this bound cost $o(n)$ vertices
and can be ignored. For a remaining component $C$ put $c=b(C)$.
The sum of $c$ is at most $3\sigma n$. Split $C$ at all
bridges to obtain a tree of blocks, each a singleton or
2-connected by subcubicity. Every leaf block uses at least
one exit of $C$, since otherwise its only outside neighbor
in $R$ would be along the one bridge. A one-block tree has
$c\ge1$ as well.

Distinguish blocks incident to exits and those of tree degree
at least three, at most $2c$ in total by the leaf count.
Every remaining block belongs to a run of degree-two blocks
with no exits. There are at most $2c$ runs by suppressing
them in the tree. The union of each run is connected with
boundary two in $R$. In the ordinary flag case it contains
fewer than $a$ flags since otherwise the run itself qualifies
once $L_n\ge L$. In the contact case it contains at most two
contacts by the fresh-vertex argument. Each distinguished
block containing flags has fewer than $a$ flags unless it
contains a witness. Only $o(n)$ such witness blocks exist,
by $p_{3L}=o(n)$, and their total order is $o(n)$.

Thus at most $(1+12a)\sigma n+o(n)$ flags exist, including
the original deletions. Choose $\sigma$ sufficiently small,
a contradiction. This proves both covering assertions along
the sequence. The stated uniform version follows by taking
$M,N\to\infty$, $N>2M+2$ and $\rho,\delta\to0$ in any
putative counterexamples.
