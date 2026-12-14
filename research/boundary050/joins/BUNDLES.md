# One simple cycle through an arbitrary tree of cycles

The [component inequality](TURNS.md) can fail by a linear amount
even when a Hamiltonian cycle exists. See the [explicit
family](CONTROL.md). Here we bypass that inequality by choosing
the actual links **before** choosing turns.

**Theorem.** Let $T$ be a finite tree. Give each vertex $v$ a
simple cycle $C_v$ in a graph, all disjoint. For every tree edge
$vu$ supply links, meaning actual edges between $C_v$ and $C_u$.
All the supplied links together must be a matching. The cyclic
orders of their endpoints are arbitrary. Additional graph edges
may be ignored. Put
$$
                     a_v=\max(1,d_T(v)-1).
$$
If each tree edge $uv$ has **at least $a_u a_v+1$ links**,
there is one simple cycle meeting every $C_v$ and using exactly
two links per tree edge. Neither branching nor height is bounded.
The [four-link example](FOUR.md) proves sharpness at degree three
even for unrestricted visits. The [local corollary](#local-bound-on-primitive-cores)
gives a dyadic bound on the actual primitive cores.

In particular **five** links per tree edge suffice for any tree
of maximum degree three. A leaf adjacent to a degree-three
vertex needs only three. A single cycle needs no links.

## A selection lemma on a circle

There are $d\ge2$ colors of distinct contacts on a circle.
For each color $i$ there is a family of acceptable pairs
of its contacts. Assume that any $b_i+1$ contacts of color
$i$ contain an acceptable pair, where $b_i\ge1$. Suppose the
number of contacts of color $i$ is at least
$$
                         (d-1)b_i+1 .
$$
Then one can simultaneously choose one acceptable pair of each
color and an alternating matching of consecutive selected ends
such that the two matchings together give a **single circuit**.
The alternating matching uses disjoint arcs of the circle.
For two colors the claim follows by taking any acceptable
pair of each and choosing a consecutive matching different
from the pair matching.

For $d\ge3$ cut the circle at an arbitrary gap and scan linearly.
In the current suffix, stop at the first contact completing
an acceptable pair of a still needed color, starting anywhere
in that suffix. Keep that pair, discard the prefix through
its last contact and forget its color. Any unchosen color $i$
loses at most $b_i$ contacts at this step. Otherwise it had an
acceptable pair strictly before the stop. Thus the first $d-1$
steps succeed, since even after $d-2$ steps at least $b_i+1$
contacts remain of each unchosen color.

Write $C_1,\ldots,C_{d-1}$ for the chosen colors in order and
$L$ for the last. If $L$ still has an acceptable pair in the
suffix, take it. The chosen contacts occur in consecutive
same-color pairs, so using the arcs **between** successive
pairs gives the desired circuit.

Otherwise take together the suffix and the **first** discarded
prefix. We have excluded only $d-2$ discarded prefixes, so these
two pieces together have at least $b_L+1$ contacts of $L$.
An acceptable pair there must have one end in each piece.
Indeed the first discarded prefix has no such pair by the
stopping rule, and the suffix has none by assumption.

If its first-prefix end precedes both chosen contacts of $C_1$,
we again have consecutive same-color pairs in **cyclic** order.
Otherwise this end lies between the two contacts of $C_1$,
since the prefix ends at the second of them. Starting at the
suffix end of $L$, the selected order is
$$
              L,C_1,L,C_1,C_2,C_2,\ldots,C_{d-1},C_{d-1}.
$$
Use the arcs in positions $(2,3),(4,5),\ldots,(2d,1)$.
After identifying the two ends of each acceptable pair these
arcs go once around $L,C_1,C_2,\ldots,C_{d-1},L$.
This proves the lemma.

## Choosing the parent links and expanding the paths

Root $T$ anywhere. At a nonroot vertex $v$ call a pair of its
parent links feasible if there is a simple path from one inner
endpoint to the other in the subtree of $v$ meeting every cycle
there, using two links per internal tree edge. We claim that
**any $a_v+1$ given parent links contain a feasible pair**.
For a leaf take either arc.

A feasible child pair supplies a path outside $C_v$ between its
two contacts on $C_v$, using those links and the child's path.
Distinct children supply disjoint excursions. For the parent
color use just the $a_v+1$ given sites and allow any pair.
Such a pair is to be used as a virtual edge. With $d=d_T(v)\ge2$
the selection lemma applies to the parent color with $b=1$,
since $a_v+1=d$. It applies to each child color $u$ with
$b_u=a_u$ by induction and the link count. Thus all excursions
and the virtual edge form a single circuit with disjoint arcs
along $C_v$. Deleting the virtual edge gives the promised
simple path.

At the root of degree at least two apply the lemma to child
colors alone. A root of degree one has enough links for one
feasible pair and closes its excursion by either arc. This
completes the proof. Every visit uses disjoint arcs between
distinct sites. The resulting simple cycle has length
$$
              2|E(T)|+\sum_v\sum_{\text{used arcs on }C_v}
                                      \text{arc length}.
$$
It is the actual lengths that enter. No power of two is implied
by the tree order.

## A further required obstruction

Use the [dyadic-free sequence](EXCESS.md#consequences-at-the-four-edge-boundary)
with $m\to\infty$ and $b=o(m)$. Take **any** disjoint cycles in
the carrier on $U$. On their link multigraph every forest of
$o(m)$ trees satisfying the link bound must meet only $o(m)$
cycles. Otherwise apply the theorem separately on each tree and
break one edge per circuit. The resulting $o(m)$ disjoint paths
meet a positive fraction of $m$ sites, contradicting [the path
bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage).
Cubicity ensures the required link endpoints are disjoint.

In particular this applies to every subcubic forest in the
simple graph obtained by keeping an adjacency only when there
are at least five parallel links. Five-edge connectivity of the
**whole quotient** does not imply five parallel links between
individual cycles.

## Local bound on primitive cores

Let $Q$ be finite simple cubic and 3-connected with only trivial
three-edge cuts. Use any spanning 2-factor, and any spanning forest
on its cycles whose tree edges meet the multiplicity bound of the
theorem. Count isolated cycles as one tree each, and write $f$ for
the total number of trees. For any $U$ of $m$ sites and boundary
$b$ with dyadic-free expansion under the seven assignments,
there is an absolute non-effective $C$ such that
$$
                              m\le C(1+b+f).
$$
No restriction on the total link degrees of the cycles is required.

Otherwise take a sequence with $m\to\infty$ and $b+f=o(m)$.
The sites of $U$ on factor cycles leaving $U$ lie on at most
$b$ disjoint paths and so number $o(m)$ by the path bound.
The retained whole cycles therefore cover $m-o(m)$ sites and
number $\Omega(m)$, again by opening one edge per cycle.
Delete all other cycles from the forest. A forest component
retaining any cycle either survives whole or is adjacent to a
deleted cycle by an original forest edge. Such adjacencies
number at most $b+3o(m)$, by counting links from retained
cycles to the exterior or to the discarded sites in $U$.
Thus only $o(m)$ trees remain and their degrees have only
decreased. This contradicts the preceding obstruction.

In particular $m\le C'(1+b)$ if a spanning tree on the cycles
meets the bound. One sufficient case is that a factor meeting
all four-edge cuts has a quotient whose underlying simple graph
is a tree of maximum degree three. Every bundle on that tree
is then a cut and has size at least five. Additional links
are also allowed whenever a suitable spanning tree still exists.
