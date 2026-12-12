# Removing the terminal obstruction to preselection

This is a written argument with the precise minimum and notation of
[the terminal formulation](../../../docs/TERMINAL_SELECTION.md).
Assume a failure of Erdős 64. Minimize order and then edge count
of a nonempty dyadic-free simple graph $B$ with
$D(B)=\sum_v\max(0,3-d_B(v))\le1$. Delete the exceptional
degree-two vertex $r$ if present, giving type R. Otherwise $B$ is
cubic and any vertex can be the deleted root $r$, giving type C.
Write $K=B-r$ and $t$ for its number of degree-two vertices,
called terminals. We use the following consequences of that selection.

* Every nonempty graph of order at most $|V(K)|$ with deficit at most
  one has a simple dyadic cycle.
* $K$ has no 4-cycle and distinct terminals have no common neighbor.
  Indeed a common neighbor together with $r$ would give a 4-cycle.
* In type R no two vertices of degree at least four in $B$ are
  adjacent. Removing their edge would preserve the deficit bound at
  equal order with fewer edges.

All matchings below consist of edges outside triangles of $K$.
The word *witness* means a simple cycle of length $P+s$, where
$P$ is a power of two at least four and $0<s<P$ is exactly the
number of selected edges on the cycle. No selected chord is allowed.

## Universal preselection theorem

**For either type one can choose the root and a nonempty matching
$R$ of at most two edges in $K$ such that every admissible extension
$M\supseteq R$, including $R$ itself, must have a cycle witness.**
In type R no root choice is required. For the case with no available
terminal edge one can require the cycle to avoid a specified terminal.

Two elementary facts explain the construction. A terminal is blocked
if its two neighbors are adjacent, equivalently if it lies on a
triangle of $K$. Its two incident edges are then both unavailable.
At an unblocked terminal both edges are available. Further, in any
simple graph without 4-cycles an edge lies in at most one triangle.
Two different common neighbors of its endpoints would make a 4-cycle.

### C. Choose the root on a triangle if possible

If $B$ has no triangle, delete any root. Choose two terminals and
one incident edge at each. They are disjoint since the terminals are
nonadjacent and have no common neighbor.

If $B$ has a triangle $ruv$, take its vertex $r$ as root. The two
terminals $u,v$ of $K$ are adjacent and their respective other edges
$uu',vv'$ are available. In fact a triangle in $K$ using either would
also use $uv$, giving a second triangle containing $uv$ in $B$.
Their other endpoints are distinct by absence of common neighbors.
Choose these two edges. Thus $d=2=t-1$ in both cases.

For a *fixed* root, two terminal edges can be selected precisely when
at least two terminals are unblocked. In the adjacent case take their
other edges, and in the nonadjacent case take one edge at each.
The only possible failure of this direct test is avoided by the
choice of root above.

### R. An unblocked terminal

One edge at any unblocked terminal gives $d=1=t-1$. In particular this
works when the terminals themselves are adjacent, since a common
neighbor is forbidden.

### R. A blocked terminal, including the case when both are blocked

This construction only requires that one terminal $x$ be blocked.
Let $y$ be the other terminal. Write $u,v$ for the two neighbors of
$x$. Neither is $y$, since otherwise the third triangle vertex would
be a common neighbor of the terminals. Neither $u$ nor $v$ is adjacent
to $y$, for the same reason. Both have degree at least three, the same
as in $B$. At least one is cubic by the high-degree edge deletion
observation applied to $uv$.

For each cubic vertex among $u,v$, choose its **unique edge leaving
the triangle** $xuv$. This gives a nonempty matching $R$.

* An exterior edge at $u$ cannot lie on a triangle. That triangle
  would use either $ux$ or $uv$ again. The argument at $v$ is the same.
* If there are two exterior edges their far ends are distinct.
  A common far end would be a second common neighbor of $u,v$ besides
  $x$. Every far end is different from $y$.

These edges touch no terminal of $K$. Nevertheless the following
one-vertex deletion restores the count. Put $K'=K-x$ and let $c$ be
the number of cubic vertices among $u,v$. The terminals of $K'$ are
exactly $y$ and those $c$ vertices. All other degrees are at least
three. The selected edges now meet **$c=(1+c)-1$** distinct terminals
in separate edges. Every admissible extension in $K$ uses no edge
of $xuv$. It is still an admissible matching in $K'$, covering at
least these $c$ terminals in separate edges. This works also when
the remaining vertices of $K'$ have arbitrarily high degrees.

For clarity, $d\ge t-1$ in the *original* $K$ is impossible when
both terminals are blocked. Only the cycle conclusion of that rule
is needed. The graph $K'$ need not satisfy the original terminal
path exclusion and need not have type C when it has three terminals.

### Justification of the cycle conclusion

Use $F=K$ except in the blocked construction, where $F=K'$.
The preceding choices meet all but at most one of the degree-two
vertices of $F$ in separate matching edges. In every extension $M$,
simultaneous contraction has deficit at most one. Indeed no singleton
loses a neighbor to merger, and no two matched pairs have more than
one joining edge, by the triangle and 4-cycle exclusions. A matched
pair has degree equal to the sum of its two degrees minus two.
Thus the deficit is exactly the number of degree-two vertices before
contraction less the number of matching edges touching at least one
of them. This counts a matched pair of terminals only once.

The quotient is nonempty of order at most $|V(K)|$, so it has a
simple dyadic cycle. Each visited class contributes its entry
vertex and, if distinct, its exit vertex, joined by its matching edge.
The successive classes are distinct before return, so this produces a
simple cycle with no selected chord. The inserted edge count $s$ is
between zero and the quotient length $P$. Neither extreme is possible,
since $F$ has no dyadic cycle. This is a witness in $K$ for the very
same $M$, avoiding $x$ in the blocked construction.

## Additional information for a terminal triangle

In the blocked construction put $c=|R|$. A witness avoiding $x$ for
$R$ alone uses $uv$ and **all** edges of $R$. The reason is that
any selected exterior edge on it reaches a vertex of degree two in
$K'$ whose other edge is $uv$. If both were cubic, the same argument
at the other end of $uv$ forces its exterior edge too. Thus the length
is $P+c$. Replacing $uv$ by $u,x,v$ gives an additional simple cycle of
length $P+c+1$. In particular, when both neighbors are cubic, $R$ is
itself the matching cut of the triangle in $K$, and the two cycle
lengths are $P+2,P+3$.

For any admissible extension, a witness avoiding $x$ that uses $uv$
can make the same detour. Since the longer cycle cannot have length
$2P$, the original count satisfies $s\le P-2$. If both neighbors
are cubic then $s\ge2$ for such a witness. Every other witness
avoiding $x$ uses no edge of $R$.

The residual selection argument in the terminal formulation therefore
applies using only cycles of $K'$ in this case. Both the zero-residual
family to be marked and the positive-residual rows can discard cycles
through $x$. The universal preselection theorem does not itself give
a lower bound on the number of marked blocks or an upper bound on the
number of surviving rows.

The [short-witness analysis](SHORT.md) classifies the first marking
obstruction. For quotient length four a single auxiliary matching
marks every initial witness avoiding $x$ unless it encounters an
induced $H_7$. In that case a different preselection on a smaller
induced subgraph excludes this specific obstruction.
