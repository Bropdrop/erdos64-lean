# Bounding a cluster by its irregular corners

Let $G$ be a finite simple 2-connected graph. Suppose it has no
cycles of length 4 or 8 and no two vertex-disjoint cycles.
Choose a set $H$ of blocked vertices and a further set $H'$ of
exceptions. Both sets may contain vertices of arbitrarily large
degree. Put $k=|H\cup H'|$. Call each degree-two vertex outside
$H\cup H'$ regular and assign it one of the labels
$$
 D=\{1\},\qquad E=\{2,3\},\qquad P=\{3,4\},\qquad
 T=\{2,5,6,7\}.
$$

Use two path restrictions.

1. For every simple path of length $d$ in $G-H$ between distinct
   regular vertices with labels $A,B$, require
   $$
          d+a+b\notin\{4,8,16\}
          \quad(a\in A,\ b\in B).
   $$
   The intermediate vertices may belong to $H'$. This hypothesis
   applies, for example, if one can take independent arms of
   the indicated lengths to a boundary, avoiding $G$ internally,
   and all the resulting dyadic cycles and boundary paths are
   excluded.
2. For a simple path from $h\in H$ to a regular vertex, with
   **every vertex after $h$ outside $H\cup H'$**, forbid these
   combinations of length and final label:
   * length one to any label,
   * length two to E or T,
   * length three to D.

   Each would give a path of total length 2, 4 or 8 upon adding
   an appropriate final arm. For length one choose an arm of
   length 1, 3, 3 or 7 for D, E, P or T respectively. For length
   two choose 2, and for length three choose 1.

**Claim.** With no degree ceiling,
$$
                  |V(G)|\le 2960+425k.
$$
In particular a cluster with at least one blocked vertex or
exception costs at most $3385k$ vertices. This estimate by itself allows a bounded
cluster when $k=0$.

## Four consecutive spokes are impossible

Here are the allowed unordered endpoint pairs for paths in $G-H$,
by direct addition. Only the specified path is tested on each row.

| $d$ | Pairs |
|---:|:---|
| 1 | DD, DP, EE, PT |
| 2 | DE, DP, ET |
| 4 | DD, DT, EP, PP, PT |
| 5 | DD, DP, EE, EP, ET, PP |
| 6 | DE, DP, DT, EE, EP, PP |

Every vertex outside $H$ has at most two regular neighbors, since
the second row forms the simple path P–D–E–T and has no triangle.
Each vertex of $H$ has none by the second restriction.
On any path of three consecutive regular vertices the first
two rows allow just DDP and PDD. Overlapping these gives only
PDDP on four vertices, and no run of five.

Suppose a simple path outside $H\cup H'$ has four distinguished
vertices in order, all adjacent to the same vertex $h$ outside the
path. Suppose every vertex strictly between successive distinguished
vertices is regular. No restriction is placed on $h$.
The three gaps, measured in edges, belong to $\{1,2,3,4,5\}$.
Each gap makes a cycle together with the two edges to $h$.

Gap 2 gives a four-cycle regardless of $h$.

First suppose $h\in H$. In gap 3 each interior vertex can be
reached from $h$ at both distances two and three. The second
restriction rules out E and T at distance two and D at distance
three. The remaining pair PP is impossible at distance one.
For gap 4 or 5 the second interior letter is D by the allowed
words on three and four vertices. It is reached from $h$ at
distance three, impossible. Only gap 1 remains, and two such
gaps together with $h$ give a four-cycle.

Now suppose $h\notin H$, allowing $h\in H'$. The table applies
to paths through $h$.

* Gap 4 has interior word DDP or PDD. The extreme letters DP
  have distance four on the complementary route through $h$,
  impossible.
* Gap 5 has word PDDP. The central DD have a route of length
  six through $h$, impossible.

The remaining gaps 1 and 3 alternate, since two equal consecutive
gaps would give a cycle of length 4 or 8 through $h$.
For gap 3 its two interior letters must be compatible at lengths
one and four, and also at length five by continuing through a
neighboring gap 1 before using the edge to $h$. Thus both letters
are D. For gaps $1,3,1$, join the two D's via the first and
last distinguished vertices and $h$. For gaps $3,1,3$, use
the same route between the second D of the first gap and the
first D of the last gap. In each case the route is simple and
has length $2+2+2=6$, again impossible.

## Reducing to a forest with a bounded set of attachment points

If $G$ is a cycle, five consecutive regular vertices are
impossible. For $k>0$ this gives $|V(G)|\le5k$.
For $k=0$ the only remaining length would be three,
and the two rows for distances one and two have no pair in
common. Hence assume some vertex has degree at least three.

Suppress degree-two vertices to obtain a multigraph $J$ on
$m$ vertices of minimum degree three. Each edge represents a
path with disjoint interior, called direct when it has length
one. There are no loops. Such a loop would use a path with
internal vertices, and deleting its base would disconnect them
from the rest of $G$ because the base has degree at least three.
We count a parallel pair as a cycle of length two in $J$.
Two disjoint cycles of $J$ would lift to two disjoint cycles of $G$.

Choose a shortest cycle of $J$, and denote its vertex set by
$F$ and its length by $r$. The graph $A=J-F$ is a forest.
We have $r\le4$. Indeed if $r\ge5$ then $J$ is simple, and
there is no chord of the shortest cycle. Thus $A$ is nonempty
by minimum degree. A vertex of degree at most one in $A$ has
two distinct neighbors on the cycle. Using them with the
shorter arc makes a cycle of length at most $2+r/2<r$.

Mark the following vertices of $A$, obtaining a set $X$.

1. Mark those with two or more direct edges to $F$. There are
   at most $\binom r2$ since any repeated pair of direct
   neighbors would give a four-cycle in $G$.
2. Mark any vertex incident to a nondirect edge to $F$ whose
   first vertex after leaving $F$ is regular. There are at
   most $2r$ such edges by the bound on regular neighbors.
3. Mark the endpoints in $A$ of every edge of $J$ whose
   expanded interior meets $H\cup H'$. Also mark all vertices
   of $A$ that themselves lie in $H\cup H'$. Together these
   operations cost at most $2k$, as the expanded interiors
   are disjoint from one another and from $V(J)$.

In particular $|X|\le14+2k$. Every leaf and isolate of $A$
is marked, since it has at least two edges to $F$. Add to $X$
all vertices of degree at least three in $A$, forming $Y$.
By the degree sum in each tree there are at most $|X|$
such vertices. Thus $|Y|\le28+4k$.

## Counting the remaining chains

Every vertex of $A-Y$ has degree two in $A$ and exactly one
edge to $F$, which is direct. Each component of $A-Y$ is a
chain between two different vertices of $Y$. Suppressing the
chains leaves a forest on $Y$, so there are at most $|Y|$
chains. Color each chain vertex by the neighbor in $F$.
Each chain vertex is outside $H\cup H'$ and edges between
consecutive vertices have only regular vertices in their
expanded interiors. Hence four consecutive equal colors are
impossible by the spoke argument.

A chain of length at least $r+1$, counting vertices, has a
repeated color $h$ among its first $r+1$ positions. This makes
a cycle in $J$ on a subpath of that prefix and $h$. The suffix
after those positions cannot have a repeated color other than
$h$, since this would give a vertex-disjoint cycle. There are
at most $r-1$ other positions in the suffix, separating at most
$r$ runs of $h$ of length at most three. The whole chain has
at most $(r+1)+(r-1)+3r=5r\le20$ vertices. We obtain
$$
           m\le r+21|Y|\le592+84k.
$$

Finally, every nonempty maximal run of regular degree-two
vertices in $G$ has two edges to nonregular vertices. There
are at most $m+k$ nonregular vertices, each with at most two
regular neighbors. There are at most $m+k$ runs, each of
size at most four. This proves
$$
         |V(G)|\le5(m+k)\le2960+425k .
$$
