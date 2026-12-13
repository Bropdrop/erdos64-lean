# A constant admissible loss of degree

The [previous extraction proof](../boundary010/heptagon/EXTRACTION.md)
required a deficit fraction decreasing as the order bound grew.
Here is a uniform replacement, for **arbitrary maximum degree**.
All logarithms in the parameter definitions have base two.

For a finite simple graph put
$\delta(G)=\sum_v(3-d_G(v))_+$. Fix an order bound $n\ge4$.
Use the same parameters as in that proof,
$$
 b=\lceil\log_2 n\rceil,\quad c=\lceil\log_2(2b)\rceil,\quad
 \alpha=1/(2^{21}bc),\quad h=2^{35}b^2c,\quad
 K=2400\lceil\log_2 h\rceil,\quad D=40hK/\alpha,\quad
 s=h/200,\quad \varepsilon=1/(10^5 K).
$$

**Theorem.** Suppose $h\le |G|\le n$, $\delta(G)\le 2^{-16}|G|$,
and
$$
         e_G(X)\le (1+\varepsilon)|X|+s
                    \quad\text{whenever } |X|\le4D.              \tag{1}
$$
Then $G$ has a simple cycle of length $2^k$, $k\ge2$.

The new point is how to grow many paths. Stop counting a degree-two
vertex as a failure. Traverse it at full probability, charge the lost
branching to the expected number of these visits, and process competing
proposals in order of probability. Two paths with the same number of
steps need no longer have comparable probabilities.

## Extract first, then take the 2-core

Run section 1 of [extraction](../boundary010/heptagon/EXTRACTION.md).
The potential there gives an induced $F$ of order $m>4D$, with
external vertex expansion at least $\alpha$ for sets of sizes $D$
through $m/2$, and
$$
      \delta(F)/m\le 2^{-16}+16\alpha b\le2^{-15}.
$$
Indeed the bound holds at each step. With this deficit, any child of
size between $h$ and $4D$ still contradicts (1) by degree sum.
Only the numerical deficit bound has changed.

Peel vertices of current degree zero or one from $F$ to obtain $C$.
Each removal reduces deficit by at least one, even after charging its
neighbor. Thus $|C|\ge m-\delta(F)$ and $\delta(C)\le\delta(F)$.
In particular $C$ is nonempty. Every simple path in $F$ with both
ends in $C$ lies in $C$, since the first removed vertex of such a path
would have two surviving neighbors. We can therefore use the expansion
of **$F$** for connections after growing the initial paths in $C$.
No expansion claim about the pruned graph is necessary.

## Control of slow walks

Let
$$
     L=\lceil\log_2(4000K/\alpha)\rceil,\qquad
     T=\lceil\log_{1+\alpha/2}n\rceil,\qquad t=2L .
$$
We have $L\le54c$, $T\le3b/\alpha+1$, and
$2(t+T)\le h/1000$ by the same estimates as in extraction.
Start a walk at each vertex of $C$ with initial mass its degree in $C$.
Take a uniform first edge and subsequently a uniform edge other than
the reverse of the arrival edge. At every step each directed edge
carries one unit in total, by induction using the $d-1$ possible
arrivals for each departure. In particular the mass at degree-two
vertices at each time is $2\delta(C)$.

For a walk of $t$ steps let $Y$ count degree-two vertices among the
$t-1$ internal positions, with multiplicity. Mark every degree-two
vertex and every start with $\mathbb E Y\ge t/48$. The marked set $Z$
has small total degree,
$$
          \sum_{z\in Z} d_C(z)\le (2+96)\delta(C)<m/40 .
$$
From each unmarked start thin the choices to three equally likely first
edges, and subsequently two equally likely forward edges if possible
and the unique forward edge otherwise. At each prefix retain those
allowed neighbors giving the lowest conditional expected remaining
cost under the original walk, with arbitrary tie breaking. Backward
induction shows that the new expectation is no greater. In particular
the probability that $Y\ge t/2$ is at most $1/24$. Do this on full
walks, allowing repeats, before testing for intersections.

## A forest grown in order of probability

Use the reservation conditions of extraction. A subgraph $H$ of $C$
has at most two components and at most $20hK$ vertices. Take
$A\subseteq V(H)\setminus Z$, $|A|\ge h/10$, with
$\sum_{a\in A}d_H(a)\le2|A|+4$. We show that paths from $A$, outside
$H$ after their start, of length at most $t$ reach at least $D$ new
vertices. Begin with one unit at each start.

Each proposed extension of a retained prefix has probability
$w_j=1/(3\cdot2^j)$ for some $0\le j\le t-1$. Here $j$ counts the
two-way decisions after the first step. Process a pending proposal
of **greatest probability** first. Discard proposals entering $H$ or
already reached vertices. Accept the others and generate the next
proposals from that prefix if its length is below $t$. A child has
probability at most that of its parent, so the indices processed are
nondecreasing. The process is finite, including ties. Accepted edges
give a forest rooted in $A$ with one prefix per reached vertex.

Suppose fewer than $D$ new vertices are reached. Let $N_j$ count
vertices first reached by proposals of weight $w_j$ and put
$S_j=\sum_{i\le j} N_i$. At each actual walk length accepted prefixes
have total probability at most $|A|$. Hence
$$
              \sum_j w_j N_j\le t |A|,
       \qquad \sum_j w_j S_j\le 2t|A|.                        \tag{2}
$$
The second inequality sums the geometric tail starting at each $i$.

First steps using edges of $H$ cost at most $(2|A|+4)/3$. Every
other rejected proposal uses an edge outside $H$ and the accepted
forest. Indeed the arrival edge cannot be reversed, both endpoints
are already present at rejection, and a prefix proposes each forward
edge at most once. At the end of class $j$ the reserved graph plus
forest has $|H|+S_j$ vertices and at least $|H|+S_j-2$ edges, writing
$|H|$ for its reserved vertex count. Its order is below $2D$. Thus
(1) allows at most $s+2+\varepsilon(|H|+S_j)$ extra edges for the
class. Each can be proposed at most once per direction in this class.
Using (2) bounds the additional rejected mass by
$$
 \sum_j 2w_j(s+2+\varepsilon(|H|+S_j))
 \le \tfrac43(s+2+20\varepsilon hK)+4\varepsilon t |A| .
$$
This counts the first rejection of any lost walk, independently of
the order in which its prefixes were processed.

After subtracting both rejection costs and $|A|/24$ for the slow
walks, more than $|A|/25$ mass remains. This follows from
$|A|\ge h/10$, $t\le108c$, $K\ge2400c$ and $h\ge2^{35}$.
A remaining length-$t$ walk has fewer than $L$ internal degree-two
positions, hence at least $L$ two-way decisions. Its probability is
at most $1/(3\cdot2^L)$. The surviving endpoints are distinct, so
there are more than $3\cdot2^L|A|/25\ge48hK/\alpha>D$ of them, a contradiction.

## Finishing with simple cycles

For $D\le |U|\le m/2$ in $F-V(H)$ the external boundary has size at
least $\alpha|U|-20hK\ge(\alpha/2)|U|$. Two disjoint eligible sets
on $H$ can therefore be connected by a simple path of length at most
$2(t+T)$ with interior disjoint from $H$. Grow from the reached sets
of size $D$ for at most $T$ further steps in this remainder. The two
sets of size greater than $m/2$ meet. A shortest resulting connection
is simple and, by the peeling observation, lies in $C$.

The long unmarked path needed at each stage exists in
$C-(V(H)\cup Z)$. Indeed this set has size greater than $0.95m$,
and the number of edges internal to it or joining it to $H$ exceeds
$(3\cdot0.95m-m/40)/2=1.4125m$. As in section 3 of extraction, if
there were no path of length $3h$, group the depth-first finishing
order in batches of $D$. Assign each internal edge at the first
endpoint to finish and every edge into $H$ at its unmarked endpoint.
Its ends are in the batch, the stack at the end of the batch, or $H$.
The stack has at most $3h$ vertices. Applying (1) and summing gives
at most $(1+\varepsilon)[m+(m/D+1)(3h+20hK+s)]<1.1m$ such edges.

These are exactly the two construction requirements of
[section 4](../boundary010/heptagon/EXTRACTION.md#4-building-the-cycles-and-taking-the-returns).
Use the $3h$-edge paths and short connections to produce $2K+3$
disjoint cycles, reserving the connecting paths, and close from the
last cycle to the first and to cycle $K+1$ with indexing from zero.
The connection length is still at most $h/1000$. The same turn
selection, two suffixes and third ring of
[the interval proof](../boundary010/heptagon/SCATTERED.md#short-paths-in-place-of-links)
therefore give a simple dyadic cycle. Paths and cycles use original
edges. Degree-two vertices were never suppressed.

## Uniform consequences for every choice of anchors

Set $\rho=2^{-16}$, $d=\lceil\log_2(4D)\rceil$ and
$L_0=10^5K(2d+1)=O((\log\log n)^2)$. Let $B$ be a nonempty
dyadic-free graph of order $n$ and total deficit at most one.
Choose **any** maximal packing of disjoint cycles of length at most
$L_0$ with vertex union $W$. Then
$$
 \delta(B[U])>\rho |U| \quad
       (\varnothing\ne U\subseteq V(B)\setminus W).              \tag{3}
$$
Indeed if $|U|\ge h$ and (3) fails, the theorem forces a violation
of (1) inside $U$. Otherwise the degree sum on a smaller such $U$
already gives $e(U)>(1+\varepsilon)|U|$. In either case take an
inclusion-minimal set of order at most $4D$ with this last strict
density inequality. The [chain and ball proof](../boundary010/heptagon/ANCHORS.md#why-every-set-disjoint-from-the-cycles-loses-degree)
gives a cycle of length at most $L_0$, contrary to maximality.
Every component meets $W$ by the same proof, using
$e\ge(3|U|-1)/2$ for a component smaller than $h$.

Consequently for $a(v)=d_B(v,W)$ the
[attachment argument](../boundary010/heptagon/ANCHORS.md#attachment-distances)
gives
$$
 |\{v:a(v)\ge i\}|\le n(1+\rho/3)^{1-i}\quad(i\ge1),
 \qquad \frac1n\sum_v a(v)\le1+3/\rho.
$$
Thus the mean depth has an **absolute bound**, with no degree cap.
At maximum degree three there are at most $|W|$ edges leaving $W$,
so (3) applied to its complement gives
$|W|\ge(\rho n-1)/(1+\rho)$. In particular $|W|\ge 2^{-18}n$
for $n\ge 2^{17}$. This is a positive constant fraction, independent
of the order. The packing can be the initial segment of any
shortest-first packing through cutoff $L_0$.

Even without a degree cap, (3) forces either many corners or many
edges out of them. More generally in a dyadic-free graph of order
$n\ge 2h$ and total deficit at most three, a maximal disjoint
packing of violations of (1), with union $Y$, has $|Y|>n/2$ or at
least $\rho n/2-3$ edges to its complement. This follows by applying
the theorem to the remaining induced graph as in section 5 of
extraction. In particular the terminal graphs are covered by this
alternative.
