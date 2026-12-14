# Allowing all seven regions in the genus theorem

The [linear genus or bounded packing theorem](README.md)
also holds with any assignment of the
[seven regions](../../boundary046/obstruction/README.md#seven-exact-regions)
to the sites of the **cubic** core $Q$. The absolute
constants may change. In particular the conclusion applies
to the cubic-core branch of that reduction, even though
some region completions are nonplanar.

In fact each site may be a singleton or any finite simple
region on at most 15 vertices with three distinct ports
satisfying the following conditions.

1. Adding a new center adjacent to all three ports gives
   a 3-connected graph.
2. There is a single choice of one of the [four intervals](STRICT.md)
   such that all its vertex counts are attained by simple
   paths between every pair of ports.

The second condition holds for $K,A,B$ of the seven-region
list with interval $[4,7]$. For the first condition,
the completion of $K$ is a triangle expansion of $K_{3,3}$.
The other two completions can be checked before expanding
the indicated triangle in $A$. Here is the entire check of
two-vertex deletions, with center 0.

~~~python
from itertools import combinations
for edges in ("14 15 24 25 34 36 46 56",
              "14 15 26 27 36 38 45 47 48 56 78"):
    E = [tuple(e) for e in ("01 02 03 " + edges).split()]
    V = set(sum(E, ()))
    for pair in combinations(V, 2):
        U = V - set(pair)
        R = {min(U)}
        for _ in V:
            R |= {a for a,b in E if b in R and a in U} | {b for a,b in E if a in R and b in U}
        assert R == U
~~~

## The completion of each chain

The full expansion is still 3-connected. A substitution
deletes a degree-three vertex from each of two 3-connected
graphs, then matches their three neighbors across the
cut. After one additional deletion on each side, both
sides remain connected and at least one link survives.
If all additional deletions (at most two) are on one
side, the intact opposite side is connected and takes
the place of the deleted degree-three vertex for
connections on the damaged side.

Consequently the main proof through (1) and the formation
of the annular chains work unchanged. Before expansion
each chain graph is planar. The path lifting still works,
since each visited region is connected. On a chain
of expanded order at least four we still have a
3-connected completion $J$ by at most 66 shortcut edges.
We show that $J$ excludes a **fixed** $K_{3,t}$ minor,
even when it is nonplanar.

## Passing a minor through three edges

Take $t=90000$. Suppose $J$ has a minor model of $K_{3,t}$.
Call a region touched by any of the at most twelve exposed
ends exceptional. Replace each nonexceptional region in
turn by a single vertex keeping its links. We retain all
three branch sets of the small side and at least 6000
branch sets of the large side, allowing the sets to
change as we go.

Use disjoint connected branch sets, requiring one adjacency
per edge of $K_{3,t}$. Let $U$ be the current region to
replace. It has at most 15 vertices and at most three
edges to its exterior. Provided at least 6000 large-side
branch sets remain, all three branch sets on the
size-three side have vertices outside $U$. Indeed a
branch set entirely in $U$ could touch at most 14 other
branch sets inside and three through the boundary.

If some large-side branch sets are entirely in $U$,
retain one of them and discard the others, at most 14.
Several internal branch sets could use the same three
connections to the exterior. For the one retained, its
three required adjacencies give three edge-disjoint
accesses from the exterior. For each small-side branch
set either it enters the region or its adjacency edge
crosses the cut. Thus the cut is exhausted, with exactly
one exterior end in each of the three small-side branch
sets. Each such set has a connected exterior portion,
since disconnection would require two accesses for that
branch set. The other surviving large-side branch sets
are entirely outside and cannot have lost any required
adjacency, as none touches the cut. Use the replacement
vertex for the retained internal branch set. It is
adjacent to all three exterior portions.

Otherwise all branch sets have exterior portions. At most
three touch the cut on its exterior ends. Only those
branch sets may become disconnected or lose required
adjacencies when $U$ is deleted. If one becomes
disconnected, each of its exterior components uses a
different boundary edge. Thus only one other branch
set at most is affected. Give the replacement vertex
to the disconnected one, restoring connectivity and
any lost adjacency. If none becomes disconnected, all
lost adjacencies are edges of a simple bipartite graph
on at most three vertices. They therefore have a common
end if nonempty. Give the replacement vertex to that
end, using the corresponding exterior accesses.

At every step the surviving branch sets keep all their
vertices outside $U$. In particular a branch set retained
at a replacement vertex never becomes internal to any
later region. Charge the at most 14 discarded sets of
that step to this permanent survivor. Distinct steps
with discards have distinct such survivors. Thus after
each step at least $90000/15=6000$ large-side branch
sets remain. This proves the required inductive bound.

The resulting graph consists of the planar chain with
at most twelve exceptional substitutions and the shortcut
edges. Removing all edges in or incident with those regions
and all shortcuts leaves a planar subgraph. At most
$12(\binom{15}2+3)+66=1362$ edges need be restored, so
one handle per edge gives Euler genus at most 2724.
Euler genus does not increase on taking minors. Yet
$K_{3,6000}$ requires Euler genus at least $(6000-2)/2$ by
Euler's formula and face lengths at least four, a
contradiction.

## Packing in the chain

Use the [fixed minor version](../../boundary044/planar/SHORT.md)
of the same uniform packing theorem with $t=90000$ in
place of its planar version. The graph before shortcut
edges has maximum degree at most 15. Greedy selection
of vertex-disjoint cycles from the edge-disjoint packing
loses at most a factor $15W_0$, since the selected cycles
have length at most $W_0$ and each incident edge occurs
at most once. Replace $\eta_0$ by $\eta_0/(15W_0)$ in
the final estimate of the main proof.
