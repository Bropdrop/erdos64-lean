# How many long contacts can one cyclic block carry?

Let $G$ be a finite simple graph obtained from a 3-connected
graph $J$ by deleting at most one edge. Assume $G$ has no
simple cycle whose length is a power of two at least four.
Take as $A$ a longest path between two prescribed distinct
vertices of $G$, or a longest cycle of $G$. Either parity
is allowed. Write $n$ for its length.

Fix an integer span cutoff $a\ge2$. Use the
[local convention](../../boundary036/path/LOCAL.md) for bridges.
Mark every vertex of $A$ incident with a bridge of span
greater than $a$. A group of marks is **supported** by a
2-connected block $B$ of $G-V(A)$ if the marks have
vertex-disjoint arms to distinct vertices of $B$, meeting
$A$ and $B$ only at their respective ends. The arms may be
single edges. No disjointness is asked between different
groups.

**Theorem.** Fix $a$ and a maximum degree bound $\Delta\ge3$
on the supporting blocks themselves. Suppose the marks are
covered by $k\ge1$ supported groups. Then for a constant
$C=C(a,\Delta)$ each group has size at most
$$
                    C\log(2+n)+\exp(Ck).                    \tag{1}
$$
For direct edges the bound is simply $\exp(Ck)$.
In particular a single subcubic cyclic block cannot receive
unboundedly many direct long-bridge contacts if it receives
all the marks this way. No degree bound on $J$ is needed.

When the longest cycle is even, or the longest path has
a return of length $t\le n/10$ with $n+t$ even as in the
[local theorem](../../boundary036/path/LOCAL.md), we get
$$
                             k=\Omega_{a,\Delta}(\log n).
                                                               \tag{2}
$$
In that count one may leave $o(n)$ marks uncovered. Statement
(2) also holds for a longest **even** cycle, even if a longer
odd cycle exists, provided each supporting block is bipartite.
For instance these bounds apply in a cubic graph when the
long bridges are components which themselves are 2-connected.
There all contacts are direct, and their block ends are
distinct because each has two neighbors inside the block.

## The cost of passing through a block

Write $c$ for the circumference of $B$. Between any two
distinct vertices of $B$ there is a simple path of length
at least $c/2$. Take two disjoint paths from the vertices
to a longest cycle by Menger, truncated on first meeting,
allowing zero lengths. Use the longer arc. Conversely
the distance is at most $c/2$ by the two arcs of a cycle
through both vertices.

For two marks of the group with arms of lengths $h_i,h_j$
and separation $d$ along $A$ (either arc in the cycle case),
$$
                        d\ge h_i+h_j+c/2.                     \tag{3}
$$
Indeed the long path just constructed with the two arms
can replace the entire interval, without repeated vertices.
This improves the girth weight for a cyclic block in the
[block spacing bound](../../boundary035/ports/README.md#the-width-of-a-component-on-a-longest-terminal-path)
to half its circumference. In that bound one can use
$\lceil c/2\rceil$ separately for **each** cyclic block
on the block-tree path by the same concatenation.

When only maximality among even cycles is known and $B$
is bipartite, split the group by parity of
$$
                 i+h_i+\operatorname{color}(b_i),
$$
where $i$ is the index on $A$ and $b_i$ is the block end
of the arm. For two in the same class every replacement
preserves parity, so (3) holds within each class.

In any interval of $L$ edges of $A$ the number of marks
of one group is therefore
$$
     O_\Delta(L/\log L)\qquad (L\ge3).                        \tag{4}
$$
Indeed there are at most $1+2L/c$ per class. Also the
distinct block ends number at most $|V(B)|\le
1+\Delta+\cdots+\Delta^{\lfloor c/2\rfloor}$ by the
distance bound. If $c<\log_\Delta L$ the latter is
$O(\sqrt L)$, and otherwise use the former. For the entire
cycle one can omit one edge in the listing. The
[fixed-cutoff bound](../../boundary036/path/LOCAL.md#a-bound-simultaneous-in-the-span-cutoff)
forces $\Omega_a(n)$ marked vertices in the settings of
(2), so (4) gives (2).

## Localizing inside an even closure

Here we use the following interval version of the
[local theorem](../../boundary036/path/LOCAL.md). Take a
subpath $I$ of $A$ of length $L$, where $A$ is longest
without any parity constraint. In the cycle case $I$ is
a proper arc. Suppose a simple return of length at most
$L/10$ through **one long bridge** joins the ends of
$I$ with interior off $A$, and its length plus $L$ is
even. Then $I$ contains $\Omega_a(L)$ marks as $L$ grows.

To check the localization, use the fixed-cutoff proof there
with chunks along $I$. Set aside the first and last $a+1$
vertices of $I$, and mark deleted-edge exceptions exactly
as there, at most $O(a)$ more vertices. Every unmarked
vertex in the remaining interior has all its incident
bridges of span at most $a$, and these can reach only
indices inside $I$. For a cycle, no covering arc of
length at most $a$ through such a vertex can escape
across either end. Thus the same chunk subgraphs retain
all incidences in $J$ away from their boundary bands.
Every detour and traversal in a chunk has length at
most that of its replaced interval by maximality of $A$.
The separator count, successful blocks and independent
savings in that proof consequently apply unchanged. In
particular for $L$ sufficiently large depending on $a$,
if the mark count is below a sufficiently small fixed
fraction of $L$, every even saving between $(240a)^2$
and $0.59L$ is available. No used bridge meets the
return in its interior, since all used bridges are
short and the return lies in a long bridge. The resulting
even cycle lengths reach from at most $0.51L+2$ to at
least $L-(240a)^2-2$. They include a power of two, a
contradiction. The use of short bridges of the **original**
path or cycle avoids treating its omitted parts as new
independent bridges.

## Extracting a closure of either original parity

Fix one supported group of size $r$. We may assume $r$
is large compared with $a$. In particular its supporting
component is a long bridge, since an interval or arc of
length at most $a$ contains at most $a+1$ vertices.

Take a breadth-first tree in $B$ rooted anywhere. Its
depth is at most $c/2$. Split the group by parity of
$i+h_i+$ the depth of $b_i$ in the tree, working with
one linear listing of $A$. Retain a larger class of size
$m\ge r/2$. Every pair in the class admits an even closure
of the interval between them, via the arms and the tree
path in $B$, costing at most $h_i+h_j+c$ edges outside
the interval. By (3) the span $L$ of a list of $s$ retained
marks is at least $(s-1)c/2$.

With direct edges the full list already has closure cost
at most $L/10$ for large $r$. In general, while $s\ge m/2$
and the closure of the extreme pair costs more than $L/10$,
we have $h_i+h_j>L/20$ for large $m$. Drop both extremes.
By (3) the remaining span decreases by more than $L/20$.
There can be only $O(\log(2+n))$ such steps because the
initial span is at most $n$ and positive spans are integral.
Unless $r=O(\log(2+n))$ we therefore obtain an interval
of length $L\ge (m/2-1)c/2$ with a suitable even closure.

By localization, $I$ has $\Omega_a(L)$ marks. The groups
cover all these marks, so (4) forces $\log L=O_{a,\Delta}(k)$.
Since $L=\Omega(r)$, this proves (1), including the
direct-edge version. The proof neither orders the arms
at the block nor requires simultaneous routes for different
pairs.

These statements leave long chords, components with many
tree branches sharing the same block vertex, and many
separate cyclic blocks. In particular the group hypothesis
does not follow from minimum degree.

For an independent arithmetic criterion, the
[two alternatives lemma](SPECTRA.md) gives gcd dividing two
for changes in path lengths to at most two other ports from
a fixed anchor. It yields an explicit interval of simple
cycle lengths when the supports at different blocks are
disjoint.
