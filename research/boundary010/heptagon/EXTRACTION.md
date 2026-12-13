# Forcing a usable decomposition without a given partition or expansion

Here is a sufficient condition on **small induced subgraphs only**.
It applies to irregular graphs. A sparse global cut is allowed. The
proof constructs a chain of cycles and connecting paths, with alternate
returns that resolve the parity of the lift.

For a graph $G$ put $\delta(G)=\sum_v (3-d_G(v))_+$, and let $e_G(X)$
count edges with both ends in $X$. Fix any integer upper bound $n\ge4$
on the order, and put
$$
 b=\lceil\log_2 n\rceil,\quad c=\lceil\log_2(2b)\rceil,\quad
 \alpha=1/(2^{21}bc),\quad h=2^{35}b^2c,\quad
 K=2400\lceil\log_2 h\rceil,\quad D=40hK/\alpha,\quad s=h/200,\quad \varepsilon=1/(10^5K).
$$

**Theorem.** Let $G$ be a nonempty finite simple graph of order $h\le m_0\le n$
with $\delta(G)\le m_0/(2^{21}c)$. If
$$
 e_G(X)\le (1+\varepsilon)|X|+s\qquad\text{for every } |X|\le 4D,                  \tag{1}
$$
then $G$ contains a simple cycle of length $2^k$ for some $k\ge2$.

In particular a dyadic-free graph of minimum degree at least three
of order $n\ge h$ must have a set of $O((\log n)^3(\log\log n)^3)$ vertices with
$\Omega((\log n)^2\log\log n)$ more edges than vertices. The constants
are large. If $h\le m_0\le4D$, the premise (1) is already impossible.

The proof uses the [increment and parity argument](SCATTERED.md)
and the construction in [EXPANSION](EXPANSION.md), replacing its
global hypothesis by extraction and a count of walks that reach
low-degree vertices. All estimates below are for ordinary graphs.
There is no imported large-girth theorem. The
[positive linear allowance](THRESHOLD.md) in (1) matters. Dropping it
would make the hypothesis impossible. With it, even [simple cubic
graphs](NONVACUOUS.md) satisfy (1) for arbitrarily large orders.

## 1. Extracting an expanding piece with little degree loss

In the statement take $h\le m_0\le n$. Start with $G$ and iterate
the following operation on an induced graph $F$ of order $m$.
If some $A$ with $D\le a=|A|\le m/2$ has external vertex boundary
$S=N_F(A)$ of size $z<\alpha a$, form the induced graphs on
$A\cup S$ and $V(F)\setminus A$. Both include $S$. Their orders are
$m_1=a+z,m_2=m-a$. Their total deficit is at most $\delta(F)+6z$
since only copied vertices can lose neighbors.

Keep a child with no increase in the quantity
$$
  \delta(F)/m+16\alpha\log_2 m.
$$
To see it exists, put $f(x)=x\log_2 x$. Then
$$
 f(m)-f(m_1)-f(m_2)\ge a-(b+2)z\ge a/2 .
$$
Indeed $f(m)-f(a)-f(m-a)\ge a$ since $m/a\ge2$, and $f'$ up to
$n$ is at most $b+2$. The sum of the numerators
$\delta+16\alpha f$ cannot increase, and $m_1+m_2\ge m$.

Every graph reached has
$$
 \delta(F)\le\eta m,\qquad \eta=17/(2^{21}c),
$$
and order at least $h$ since a child has order at least $D$.
It therefore has order **greater than** $4D$, as otherwise
$e(F)\ge(3-\eta)m/2>(1+\varepsilon)m+s$ contradicts (1). Both children have
strictly smaller order than their parent. At termination $F$ has
external vertex expansion at least $\alpha$ on sets of sizes
$D$ through $m/2$. No bound on the maximum degree was used.

## 2. Reserving paths while avoiding loss of degree

Put
$$
 L=\lceil\log_2(4000K/\alpha)\rceil,\qquad
 T=\lceil\log_{1+\alpha/2} n\rceil.
$$
We use $L\le54c$ and $2(L+T)\le h/1000$. Indeed
$\lceil\log_2 h\rceil\le41c$, so $4000K/\alpha\le2^{50}bc^2$.
Also $T\le 3b/\alpha+1$ by $\ln(1+\alpha/2)\ge\alpha/3$.
Substitution gives the stated bounds.

A walk started at a vertex of degree at least three chooses its first
neighbor uniformly and thereafter chooses uniformly among neighbors
other than its immediate predecessor. Stop on arrival at a vertex of
degree below three. Mark all such low-degree vertices and every other
vertex whose probability of stopping within $L$ steps is at least
$1/24$. Denote the marked set by $Z$.

Give each starting vertex of degree at least three mass equal to its
degree in $F$. At the first step every directed edge carries at most
one unit. This remains true at every step. At a vertex of degree $d$
an outgoing edge can receive mass from only $d-1$ incoming edges,
each contributing at most $1/(d-1)$. At a low-degree vertex the
walk stops. Thus the mass stopping in any one step is at most
$2\delta(F)$. In particular
$$
 \sum_{v\in Z}d_F(v)\le(2+48L)\delta(F)<m/40.
$$
This estimate controls the number of lost **edges** even for unbounded
degrees. There are at most $\delta(F)$ isolated vertices as well.

Let $H$ be any reserved subgraph with at most two components and at
most $20hK$ vertices, possibly empty. Write $R=F-V(H)$.
For $D\le|U|\le m/2$ in $R$,
$$
 |N_R(U)|\ge\alpha|U|-20hK\ge(\alpha/2)|U|.
$$
We will need smaller starting sets too. A set $A$ of at least $h/10$
unmarked vertices of $H$ with
$\sum_{v\in A} d_H(v)\le2|A|+4$ reaches at least $D$ vertices of $R$
within $L$ steps on paths avoiding $H$ after the initial vertex.

To prove this, thin the walk to three equally likely first choices
and two equally likely choices at each later live step. Make these
choices at each prefix using the neighbors with **smallest** probability
of stopping within the remaining horizon under the original walk,
excluding the immediate predecessor after step one. Conditional on
that prefix, their mean risk is at most the original mean. By backward
induction on the remaining horizon, the thinned walk stops by step
$L$ with probability at most $1/24$ at each unmarked start. Repeating
a vertex is still allowed in this probability calculation.

Grow a forest one level at a time from $A$, sending a proposal along
each of the chosen edges from a live vertex at the current level.
Never enter $H$ after the start. Keep just one parent for each newly
reached vertex in $R$, discarding proposals to previously reached
vertices as well as duplicate proposals. A stopped vertex adds no
children. Suppose fewer than $D$ new vertices occur up to level $L$.
Through level $j$ there are at most $3(2^j-1)|A|$ new vertices.
The graph consisting of $H$ and the forest has at least its number
of vertices minus two edges and has order below $2D$. By (1), through
level $j$ there are at most
$$
 s+2+\varepsilon(|V(H)|+3\cdot2^j |A|)
$$
further edges among those vertices.

Start one unit of mass at each vertex of $A$. Walks taking an edge
of $H$ initially cost at most $(2|A|+4)/3$ units. Stopping by step
$L$ costs at most $|A|/24$. For every other walk leaving the forest
take its **first** rejected proposal. At step $j$ it is on one of
the further edges through level $j$. Indeed it cannot return along
the parent edge, every new target gets a parent, and an edge giving
a duplicate proposal differs from the retained edge. Each direction
of one edge carries at most $1/(3\cdot 2^{j-1})$ rejected mass at that
step since there is just one retained prefix to its source. Hence
the rejection cost, excluding initial edges in $H$, is at most
$$
 \sum_{j=1}^L\frac{2(s+2+\varepsilon|V(H)|+3\varepsilon 2^j |A|)}
                        {3\cdot2^{j-1}}
 \le \tfrac43(s+2+20\varepsilon hK)+4\varepsilon L|A|.
$$
Subtracting all three costs from $|A|$ leaves more than $h/50$
units, using $|A|\ge h/10$, $L\le54c\le K$ and $h\ge 2^{35}$.
The retained length-$L$ paths have distinct endpoints and each carries
$1/(3\cdot2^{L-1})$ units. This requires more than $D$ vertices by
the definition of $L$.

Each set of $D$ vertices expands past $m/2$ in $R$ in at most $T$
further steps. Two disjoint eligible sets of starting vertices in $H$
therefore admit a connecting path of length at most $2(L+T)\le h/1000$
with interior in $R$. Take a shortest such connection. In particular
it is simple.

## 3. Producing paths of unmarked vertices

There is a simple path of length $3h$ in $F-(V(H)\cup Z)$.
Let $U$ denote this last vertex set. We have
$|U|\ge m-|V(H)|-m/40-\delta(F)>0.95m$.
Count edges in $F$ internal to $U$ or joining $U$ to $H$.
There are at least $(3|U|-m/40)/2>1.4m$ by the degree bound on
unmarked vertices and the marked volume estimate.

If no such path exists, perform a depth-first search of $F[U]$.
The stack always contains at most $3h$ vertices. Break the order
of finishing into groups of $D$ vertices, with a possible final
smaller group. Assign each internal edge to its earlier finished
endpoint and each edge to $H$ to its endpoint in $U$. For a group
$Y$, every assigned edge has both ends in $Y$, the stack just
after the group finishes, or $V(H)$. Indeed at the first endpoint's
finish its other endpoint in $U$ was already discovered, and if it
did not finish in the group it remains active. By (1) the number
of assigned edges is at most $(1+\varepsilon)(|Y|+3h+20hK)+s$. Summing gives at most
$$
 (1+\varepsilon)[m+(m/D+1)(3h+20hK+s)]<1.1m,
$$
a contradiction. The estimate uses $m>4D$ and $D=40hK/\alpha$.
Counting the edges to $H$ is important when some reserved vertices
have very large degree.

## 4. Building the cycles and taking the returns

Use the [construction with reserved paths](EXPANSION.md#producing-another-cycle).
For clarity, take a $3h$-edge path as in section 3 and temporarily
reserve it while the previously reserved graph is connected or empty.
Its first and last $\lfloor h/4\rfloor$ vertices are eligible sets for
section 2. Closing by a connecting path produces a fresh cycle of length
between $2h$ and $4h$. At most $h/1000$ of its vertices are marked,
as only the new connection can introduce them. Release unused path ends.

Produce $2K+3$ such cycles successively. Join each new cycle to the
previous one by the connecting procedure, using the
[selection of turns](SCATTERED.md#the-path-rule) from the previous
arrival corner. This offers at least $h/9$ corners. Discarding marked
corners leaves at least $h/10$. On the first cycle and the receiving
cycle the contact is free. Finally join the last cycle to the first
and separately to the cycle of index $K+1$ (numbering from zero),
from the same set of offered corners. Reserve each connection before
the next choice. The reserved subgraph has at most two components,
at most $(2K+3)4h+(2K+4)h/1000+3h+1<20hK$ vertices, and at most
four link incidences on any one cycle. Thus every use of sections
2 and 3 meets their hypotheses.

The [short-path calculation](SCATTERED.md#short-paths-in-place-of-links)
applies. Each return gives a simple ring with at least $K$ scheduled
turns. If both give only odd lifts, the ring along the first part of
the chain to index $K+1$ and back through the last cycle has even
parity, $K$ prescribed turns and three unrestricted turns. The
interval argument supplies a simple dyadic lift in that case too.
The lift is in $F$, hence also in $G$.

## 5. What a minimum failure must contain

Let $B$ have order $n\ge 2h$, with $h$ computed from this $n$, and
$\delta(B)\le1$. Under (1) the theorem gives a dyadic cycle. If
$B-r$ is dyadic-free it must pass through $r$, giving a simple path
of length $2^k-2$ between distinct neighbors in $B-r$. This is the
[terminal conclusion](../../../docs/TERMINAL_SELECTION.md) without
a supplied partition or any restriction on maximum degree.

There is also a packing consequence **inside** the terminal graph.
Let $G$ be dyadic-free of order $n\ge 2h$ and $\delta(G)\le3$.
This applies to either terminal graph using its own order $n$.
Call $X$ a violation if
$$
 |X|\le4D,\qquad e_G(X)>(1+\varepsilon)|X|+s .
$$
Take **any maximal family** of pairwise disjoint violations and let
$Y$ be its union. Then
$$
 |Y|>n/2\quad\text{or}\quad
 |E_G(Y,V(G)\setminus Y)|\ge n/(2^{22}c)-3 .
$$
Indeed the induced remainder inherits (1) by maximality, and its
deficit is at most three plus the number of crossing edges. If both
alternatives failed it would have order at least $n/2$ and deficit at
most its order divided by $2^{21}c$. The theorem would force a dyadic
cycle there. No upper degree bound enters this alternative.

In the subcubic case the boundary has size at most
$3|Y|-2e_G(Y)\le(1-2\varepsilon)|Y|$ by summing over the disjoint
violations. Thus $|Y|\ge(n/(2^{22}c)-3)/(1-2\varepsilon)$. In particular in case C of the terminal
formulation a counterexample of sufficiently large order needs disjoint
violations on $\Omega(n/\log\log n)$ vertices, with total edge excess
$\Omega(n/(\log\log n)^2)$. Here $K=O(\log\log n)$.
Each violation can be disconnected. A positive excess alone need
not produce an eligible smaller comparison graph. The subgraphs
may have many degree-two vertices, and suppressing their chains
would change the lengths of cycles.
