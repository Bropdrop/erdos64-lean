# A signed identity for four simple terminal paths

The terminal step in [the ring bound](packing.md) has a more
general form. It applies at arbitrary degrees and requires no
cycle covering hypothesis. This is a written elementary argument.
The identity below is a convenient way to track actual edges.
No historical priority claim is intended.

## Terminal ordering

Let $J$ be a finite simple graph on at least three vertices with
distinct terminals $x,y$. Assume

* adjoining $xy$ if absent makes a 2-vertex-connected graph,
* every vertex other than $x,y$ has degree at least three in $J$.

There are four simple $x$–$y$ paths $A,B,C,D$ in $J$ and an edge
$f$ of $J$ with the following identity of **integer edge vectors**,
where $\chi$ is the unoriented indicator vector.
$$
           \chi_A+\chi_D-\chi_B-\chi_C=2\chi_{\{f\}}.          \tag{1}
$$
In particular $|A|+|D|-|B|-|C|=2$, counting lengths in edges.
For arbitrary edge weights the right side of this length equation
becomes twice the weight of $f$.

To prove this, put $x$ first and $y$ last in a linear ordering in
which every interior vertex has both an earlier and a later
neighbor. Start with any simple path from $x$ to $y$ avoiding
$xy$, available by 2-connectivity. Every connected component
of the vertices not yet ordered has two distinct neighbors among
the ordered vertices. Otherwise deleting one vertex separates
it from the rest. Join those neighbors by a simple path with
interior in that component. Insert its interior in order between
the two neighbors, from earlier to later. This preserves all
previous comparisons, so iteration gives the ordering using
edges of $J$ alone.

Direct edges in increasing order. Every vertex can be reached
from $x$ and can reach $y$. Call a vertex with two or more
outgoing edges a split, and one with two or more incoming
edges a merge. Each interior vertex is at least one of these.
There is an edge from a split to a merge. Indeed along any
directed terminal path the first vertex is a split, or its
unique successor is a split since no other vertex can precede
that successor except $x$. At the other end $y$ is a merge
or its unique predecessor is a merge. The vertices immediately
after and before a degree-one terminal in these two cases have
respectively just one incoming or just one outgoing edge. Thus
the indicated split precedes the merge, giving a transition.

Choose such an edge $f=uv$, directed from $u$ to $v$, with the
smallest gap in the order. No alternate directed $u$–$v$ path
exists. It would have a split-to-merge transition of smaller gap.
Take directed paths
$$
 P:x\leadsto u,\qquad Q:v\leadsto y,\qquad
 R:x\leadsto v,\qquad S:u\leadsto y,
$$
requiring $R$ to enter $v$ by a different edge and $S$ to
leave $u$ by a different edge. These choices exist by the
degrees and reachability. The paths $R$ and $S$ are vertex-disjoint.
Any common vertex would give an alternate directed $u$–$v$
path, including if the vertex were $u$ or $v$.

Now use
$$
 A=PuvQ,\qquad B=RQ,\qquad C=PS,\qquad D=RvuS.
$$
The first three are directed, hence simple, and the fourth
is simple by disjointness. Cancelling their pieces proves (1).

## What this forces about length residues

For the set $L$ of all simple terminal path lengths in $J$,
$$
 \gcd\{a-b:a,b\in L\}=
 \begin{cases}
  2 &\text{if }J\text{ is bipartite},\\
  1 &\text{otherwise}.
 \end{cases}                                                \tag{2}
$$
Indeed the gcd divides two by (1). In a bipartite graph all
terminal paths have the same parity. Conversely if they have
the same parity, give each vertex the parity of any directed
path to it from $x$. This is well-defined since one can append
a fixed directed suffix to $y$. Each directed edge changes
the color, giving a bipartition.

For a 2-connected simple graph of minimum degree at least three
and a specified edge $xy$, take $J$ to be the graph minus this
edge. Closing the four paths with $xy$ proves the same vector
identity for four simple cycles **through that edge**. In a
bipartite graph some such cycle has length divisible by four.
Otherwise all four lengths would be two modulo four, contrary
to (1).

## Application to the full minimum-counterexample reduction

Use the [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
$B$. Its existence follows from any counterexample to Erdős 64.
It is 2-connected. Write $r$ for its deleted vertex, and
$K=B-r$. For a fixed terminal $x$ of $K$ let $L_x$ be the
lengths of simple paths in $K$ from $x$ to any other terminal.

* **Case R.** Add the missing terminal edge to $K$ if needed.
  Suppressing $r$ this way preserves connectivity after deletion
  of any vertex of $K$, since a path through $r$ can be shortened
  using that edge. Thus the terminal theorem applies directly.
  The graph $K$ cannot be bipartite. It has two degree-two
  vertices and all other degrees at least three. If bipartite,
  the [two-terminal parity argument](../boundary006/global/TERMINALS.md#bipartite-obstruction-on-either-side-under-ordinary-minimality)
  would produce a smaller ordinary counterexample, impossible
  also for this minimum. Hence $\gcd(L_x-L_x)=1$, with no bound
  on maximum degree.
* **Case C.** Apply (1) to $B-rx$ with endpoints $r,x$.
  Adjoining $rx$ gives $B$. Every terminal path in $B-rx$
  starts with another edge at $r$ and then is the reverse of
  a path counted by $L_x$, with the converse immediate. Thus
  $\gcd(L_x-L_x)$ is two if $B$ is bipartite and one otherwise.
  Indeed if the cubic graph minus $rx$ is bipartite, $r,x$
  must lie in opposite parts. If both deficits were in one
  part, the two part degree sums would differ modulo three.
  Restoring $rx$ therefore preserves bipartiteness.

In both cases four lengths in $L_x$ have alternating sum two
in the order of (1), for **each** prescribed terminal $x$.
For C the additional first edge has constant length one and
cancels in the signed sum, even though its identity can vary.
The four paths witnessing (1) are individually simple and may
intersect one another. Neither the signed sum nor the gcd permits
arbitrary concatenation of these paths.

For example the set $\{3,5,7,11,12\}$ has gcd of differences
one and contains the relation $3+11-5-7=2$, yet misses every
$2^k-2$ with $k\ge2$. This is an arithmetic control only.
The exact outstanding assertion is that some actual terminal
length equals $2^k-2$ in at least one of the terminal spectra
of the given graph. Adding $r$ and the two edges would then
give the needed simple cycle.
