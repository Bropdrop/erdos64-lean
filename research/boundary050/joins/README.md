# One 2-factor across a whole hierarchy

The existence result for primitive cubic graphs is **previously known**.
See T. Kaiser and R. Škrekovski, [*Cycles intersecting edge-cuts of
prescribed sizes*, Theorem 3.3(b) and Corollary 3.5](https://dmtcs.episciences.org/3465/pdf)
and the [journal paper](https://doi.org/10.1137/070683635).
They prove the stronger existence statement for bridgeless cubic
graphs meeting all bonds of sizes three and four. In a primitive
carrier all cuts of size four are bonds. The proof below was
developed independently in this investigation. The applications
are the [two-tree inequality](EXCESS.md) and [simultaneous
turn criterion](TURNS.md).

**Theorem.** Let $Q$ be a finite connected bridgeless cubic graph.
Choose any laminar family of four-edge shores, meaning nonempty proper
sets with four edges out, any two disjoint or nested. Require each shore
and its complement to induce connected subgraphs. There is **one spanning
2-factor** using at least two edges of **each** of the chosen cuts.
Parallel edges are allowed, loops excluded.

This applies to every hierarchy in
[049 branching](../../boundary049/packing/BRANCHING.md), omitting its
formal root. In the primitive cubic setting connectivity of both sides
follows from edge connectivity three. We also get a rooted version.
For any such shore and all its descendants there exists a partition of
its four incidences into two pairs such that one can use all four, or
**any** two from different pairs, while still spanning every site and
crossing every descendant cut. No pairing of the resulting paths
inside the shore is promised. Other cycles may remain inside.

## A four-terminal matching lemma

Use a connected graph $D$ with four labelled external half-edges called
ports. Each site has degree three counting ports. Its closure by one
degree-four vertex $t$ is bridgeless. Ports can share a site. We select
a perfect matching at the sites, allowing external matches at a
prescribed set of ports. The complementary edges then give degree two
everywhere in $D$ counting used ports.

* A perfect matching with no external matches always exists. Indeed $|D|$ is even.
  For $S\subseteq V(D)$ every odd component of $D-S$ has odd boundary
  in the closure, hence at least three. Their number $o$ satisfies
  $3o\le 3|S|+4$ and $o\equiv |S|\pmod 2$, so $o\le |S|$.
  Apply Tutte's perfect matching theorem.
* If any two ports cannot be matched externally together as the
  **only** external matches, put those two in one pair and the other
  two in another pair. Every choice of one from each pair works.

To prove the second assertion let $u,v$ be the sites of the failed
choice. If distinct, $D-\{u,v\}$ has no perfect matching. By Tutte
and parity there is a set $B$ containing $u,v$ for which $D-B$ has
at least $|B|$ odd components. For $u=v$ take $B=\{u\}$, since
$D-u$ has odd order. Write $s=|B|$, and let $p\ge 2$ count ports in $B$.
The bounds on total boundary of the odd components give
$$
                   3s\le 3s-p+4-p\le 3s .
$$
Thus $p=2$, $B$ is independent, and there are exactly $s$ odd
components, each of boundary three. There is no even component, since
every component has an edge to $B$ by connectivity and all those edges
are accounted for.

Contract the components to vertices to obtain a connected bipartite
graph with $s$ vertices on each side, each of degree three counting
ports. Delete the site $b$ of either port in $B$ and the contracted
component $C$ of either port on the opposite side. There is a perfect
matching on the remaining bipartite graph. Indeed a nonempty set $A$
on the $B$ side avoiding $b$ has at least $3|A|-1$ ordinary edges
out. If it had at most $|A|-1$ neighbours besides $C$, those plus
$C$ could receive at most $3(|A|-1)+2$ edges. Equality uses up all
ordinary degrees of these neighbours and of $C$, disconnecting them
and $A$ from $b$. This proves Hall's condition.

Each original odd component now has exactly one designated match
out, including the chosen external match of $C$. These choices extend
independently. Contract everything outside that component in the
closure, dropping loops. The result is bridgeless cubic since cuts lift.
Any specified edge occurs in some perfect matching of a bridgeless
cubic graph. For example, weight $1/3$ on every edge satisfies Edmonds'
perfect matching polytope inequalities since all odd cuts have size
at least three. This finishes the proof.

Taking complements preserves the family of cross-pairs. Thus in terms
of the **2-factor**, all four and every cross-pair work. If no pair
failed, use any partition.

## Composition

Replace a processed shore by two adjacent cubic sites, one per pair,
with its two ports incident there. A spanning 2-factor on this replacement
uses all four ports or one per pair, exactly the states just guaranteed.
Only the set of used incidences matters. Induct from the leaves, making
this replacement for every maximal proper descendant of the current
shore before applying the lemma to it.

Here are the connectivity checks. At any one level we replace disjoint
connected pieces by connected pieces, so the current interior stays
connected. Before replacement, closing the exterior to $t$ preserves
bridgelessness by lifting cuts. After replacement a bridge other than
a new central edge would lift to an old bridge. For a central edge of
a replacement, the original complement of that child was connected.
Contracting the exterior to $t$ and replacing the other children
preserve this connectivity. Both ends of the central edge have links
to that complement, so the edge lies on a cycle. This also works at
the very top without $t$.

Consequently the lemma applies at every level. At the top take a
perfect matching of the resulting bridgeless cubic graph and its
complement. Expand all replacements, preserving selected incidences.
This proves both versions of the theorem.

## What this buys

In a dyadic-free sequence from [049](../../boundary049/packing/README.md),
take the hierarchy in the full primitive graph. Restrict the factor
to the region of $m$ sites and boundary $b=o(m)$. Its path components,
including isolated vertices, number at most $b$ unless the region is
the entire graph, when there are none. By the [path coverage
bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
they cover $o(m)$ sites. The cycles of order greater than any threshold
tending to infinity also cover $o(m)$ sites, by opening each at one
edge. Thus for every fixed positive tolerance, all but that fraction
of the sites lie on bounded cycles of this **same** factor, by a
diagonal argument. Every designated cut is crossed, even at nested
levels. A cycle across one cut need not be the one across the next.

The theorem removes the simultaneous incidence obstruction for a
laminar family with these allowed root states. Joining the cycles into
few trails is a further requirement. In particular a degree condition
alone does not pass the connected test of packet 049.

The proof here is classical graph theory on paper. It uses Tutte,
Hall and Edmonds as in [packet 004](../../boundary004/gadgets/interval_theorem.txt).
We claim no literature priority for the matching statements.
