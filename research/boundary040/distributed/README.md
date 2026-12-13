# Power lengths from expansion of a graph of passages

We give a placement theorem. The graph controlling expansion
can have arbitrary degrees. The proof builds **one path** with
many choices and many possible ends. All those ends can be
joined in pairs through a single disjoint region at small cost.
This lets us choose the location of the interval of cycle
lengths, in addition to varying the length inside it.

## Model and conclusions

Let $Q$ be a finite simple graph on $n$ vertices. A realization
in a finite simple graph $G$ uses these data.

* Each vertex $v$ has its own connected region, possibly a
  single vertex. All regions are vertex-disjoint. Each incidence
  of $v$ is assigned a port in that region.
* Each edge has a simple path of positive length between the
  indicated ports. The path interiors are outside the regions.
  Interiors for distinct edges are disjoint, including every
  alternative described below.
* In each region there is a tree through the ports of diameter
  at most $L$. Each edge path has length at most $L$, with
  $L\ge1$. Repeated ports are allowed.
* Mark any edges that have two such choices of lengths differing
  by one or two. Mark any vertices for which **every** pair of
  distinct incidences has two simple paths in the region
  between their ports of lengths at most $L$ differing by one
  or two. In particular those ports are distinct. Choices for
  one edge, or for different passages in one region, may
  overlap each other.

Any simple cycle in $Q$ gives a simple cycle in $G$ by choosing
one path for each edge and one traversal per region, using a
zero-length traversal for equal ports. Each region is visited
only once. Additional edges in $G$ are immaterial.

Let $U$ consist of the unmarked vertices with just the unmarked
edges between them. Write $\xi$ for the vertex expansion of $Q$,
capped at one, using the ratio of the number of external neighbors
to the size of a nonempty set of at most $n/2$ vertices.
All logarithms below are natural.

**Theorem.** Put $a=1/10$. For all sufficiently large $n$, suppose
$L\le \exp(a\sqrt{\log n})$ and either

1. $U$ has maximum degree at most two, or
2. each component of $U$ has at most
   $b\le \exp(a\sqrt{\log n})$ vertices, with $b\ge1$.

If $\xi\ge\exp(-a\sqrt{\log n})$, the realization has a simple
cycle of length a power of two at least four.

See [the separator consequences](WIDTH.md) for a version with
**small treewidth of $U$**, a treewidth upper bound for $Q$ in
the absence of a power, and applications to three-port components.
No minimality or longest-cycle hypothesis is required here.

## A stack with many exits

Use depth-first search in $Q$, prioritizing all edges outside
$U$ over edges in $U$ whenever choosing an unvisited neighbor.
Stop as soon as
$$
                    k=\lfloor \xi n/100\rfloor
$$
distinct vertices have been visited, and call their set $D$.
The graph is connected by expansion. All vertices of $D$ with
an unvisited neighbor are on the current stack, a simple path.
This includes vertices visited earlier which still have an
unvisited neighbor when the search stops.

Prune the graph on the unvisited vertices as follows. In the
current graph, while there is a nonempty set of at most half
its order having fewer than $\xi/8$ times its size in external
neighbors, remove that set and its external neighbors. Write $B$
for the union of the sets, $S$ for the union of the removed
neighbors and $R$ for the remainder. At every step $B$ has no
edges to $R$ and $|S|\le\xi |B|/8$.

We have $|B|\le n/2$ throughout. As long as this holds, expansion
gives $|B|\le 8k/(7\xi)\le n/80$ by counting its neighbors
in $D\cup S$. At a first crossing of $n/2$, the new $|B|$ would
be at most $(n+n/80)/2$ by the half-size condition. Then
$n/3<|R|<n/2$ since $|S|\le\xi |B|/8$ and $k\le n/100$.
Yet $R$ would have at most $k+|S|<\xi n/3$ external neighbors,
impossible. Thus at termination $R$ has more than half the
vertices and expansion at least $\xi/8$. It has diameter at most
$$
                h=2\left\lceil\log n/\log(1+\xi/8)\right\rceil .
$$
Indeed balls grow at that rate until larger than half its order.

Let $A$ be the vertices in $D$ with a neighbor in $R$.
The external neighbors of $(D\setminus A)\cup B$ lie in
$A\cup S$, and this union of $D\setminus A$ and $B$ has
size at most $n/2$. Therefore
$$
          |A|+\xi |B|/8\ge \xi(k-|A|+|B|),\qquad
          |A|\ge \xi k/(1+\xi).
$$
Keep as contacts all vertices in $A$ internal to the stack.
For large $n$ there are at least $\xi^2 n/500$ contacts.
Neither the pruning nor the count uses an upper degree bound.

In case 1, each contact has a marked vertex at distance at most
one **on the stack**, or is incident with a marked stack edge.
Otherwise both incident stack edges lie in $U$, so an edge to
$R$ is outside $U$. That edge was available when the search
chose the current successor of the contact. Priority forbids
choosing an edge of $U$ then, a contradiction. One marked
object accounts for at most three contacts. In case 2 any
$b+1$ consecutive stack vertices contain a marked vertex or
an intervening marked edge, by the component bound.

## Prices on one path and cheap returns

Use the shorter marked choices on the stack, the designated
paths on other edges and the tree routes in other regions.
Write $z_i$ for the total length from the beginning up through
stack vertex $i$, counting the traversal at $i$. Assign zero
cost to the first and last vertex traversals here. The $z_i$
are strictly increasing integers in $[0,2Ln]$.

For each contact choose one incident edge to $R$. Use a
breadth-first tree of $R$ and close any segment between two
contacts by their chosen edges and the tree path between
their ends. This uses at most $2h+2$ edges off the stack.
Even equal ends in $R$ give a simple cycle of $Q$.

To handle parity, label every port by the parity of its depth
in its region tree. Give every edge of $Q$ the parity of its
path length (shorter choice on marked edges) plus the two
port labels modulo two. This computes cycle parity exactly
when using the tree traversals in all regions. Color each
contact by the sum of these edge parities along the stack
up to it, its chosen edge to $R$ and the path in the tree of
$R$ from there to the root. Retain the larger color class.
For a pair in that class the cycle has even parity with tree
traversals, by cancellation of common edges.

Now use the specified stack traversals strictly between a
retained pair, keeping tree traversals at the two ends and
on the return. If parity becomes odd, revert **one** internal
marked traversal that changed parity to the tree traversal.
Thus the baseline length $T$ is even, and all but at most
one of the marked objects strictly inside the segment are
available for independent increases by one or two. With
$d=z_j-z_i$ for $i<j$,
$$
                        |T-d|\le H=16L(h+1).
$$
Indeed discard the priced traversal at $j$, price the two
ends anew, use at most $2h+2$ return edges and $2h+1$ visits
in $R$, and allow one correction of size at most $L$.
There is no parity hypothesis on the individual regions.

## Density and simultaneous increases

Take $b=1$ in case 1 and put
$$
               \rho=\min\{\xi^2/(10^5 L),\ 1/(100 b L)\}.
$$
In the integer interval $[0,2Ln]$ consider all subintervals
containing fewer original contacts than $\rho$ times their
number of integer points. Delete their union as possible
endpoints only. This loses at most $2\rho(2Ln+1)$ contacts.
Indeed a minimal subcover of the union has multiplicity at
most two. Among any three intervals through one point, the
ones reaching farthest to the left and right cover the third,
or one covers both others. Thus at least
$m\ge \xi^2 n/2000$ possible endpoints remain in the retained
color class.

For any two remaining endpoints with $d\ge100/\rho$, every
even increase from zero through $\rho d/8$ is possible. In
case 1 the closed interval contains at least $\rho d$ contacts,
including any excluded as endpoints. Omit its two ends and
their immediate stack neighbors. The rest give at least
$(\rho d-4)/3$ marked objects strictly inside the segment.
In case 2 there are at least $d/(2L)-1$ internal stack
vertices. Use disjoint groups of $b+1$ of them, giving at
least $\lfloor(d/(2L)-1)/(b+1)\rfloor$ marked objects.
In either case even after the one parity correction at least
$\rho d/4$ choices remain. Each choice with increment two
supplies two, and pairing the increment-one choices also
supplies twos, losing at most one unit. These choices are
simultaneous on the very same simple cycle.

## Forcing the location

Let $q$ be the least power of two at least $128/\rho$.
Use the [dyadic bin argument](../../boundary038/distributed/README.md#a-forbidden-interval-at-every-sufficiently-large-scale)
with differences **below** the target. Suppose no dyadic
cycle occurs. Subdivide a half-open integer interval of
dyadic length $V\ge4qH$ into $q$ equal bins. Pair each
bin in the first half except its first two with the bin
$q/2-2$ places to its right. These pairs are disjoint.
If both bins contain possible endpoints, their difference
satisfies
$$
                V/2-3V/q<d<V/2-V/q .
$$
In particular $d>V/3\ge100/\rho$. The baseline is below
$V/2$, and the required even increase to $V/2$ is less than
$4V/q\le \rho V/32<\rho d/8$. This gives a simple cycle
of length $V/2$, a contradiction.

Thus at most $q/2+2\le3q/4$ bins survive. Start with the least
dyadic length greater than $2Ln$ from zero and recurse until
the interval lengths are below $4qH$. Counting integer points
there gives
$$
             m\le (8Ln)^{1-\theta}(4qH)^\theta,\qquad
             \theta=\log(4/3)/\log q.
$$
In fact at each nonterminal step the count relative to the
available length loses a factor $3/4=q^{-\theta}$. The bound
also holds when no subdivision is needed.

Put $t=\log n$. Under the hypotheses,
$\log q\le(3a+o(1))\sqrt t$ and
$\log H\le(2a+o(1))\sqrt t$, uniformly. Hence
$$
 (3a+o(1))\sqrt t
 \ \ge\ \log(8Ln/m)
 \ \ge\ \theta\log(8Ln/(4qH))
 \ \ge\ \big(\log(4/3)/(3a)-o(1)\big)\sqrt t .
$$
This is impossible since $9a^2<\log(4/3)$. The theorem follows.

## Arbitrary passage costs

On a longest even cycle, [separation of scales](HEAVY.md)
removes the cost bound for three-port components of arbitrary
size, and for independent marked edge passages, with a weaker
asymptotic width bound.
