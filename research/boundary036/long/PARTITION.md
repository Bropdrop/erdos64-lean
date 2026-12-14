# An obstruction for path partitions in cubic graphs

Let $G$ be a finite simple graph on $N$ vertices with no
dyadic simple cycle. Take a partition of its vertices into
$k$ nonempty paths. Fix a direction on each. Consider any
matching $M$ with edges joining different paths. Suppose that,
for each pair of paths separately, listing the edges of $M$
between them in order at one path gives either the same or
the reverse order at the other. The choice may depend on
the pair. Write $U=N-2|M|$ for the number of uncovered
vertices. No condition is imposed on unused edges of $G$.
All logarithms below are natural.

**Theorem.** There are absolute constants $c,C>0$ such that
$$
           |M|\le U+\binom{k}{2}
                     +C k^3 N\exp(-c\sqrt{\log N}).          \tag{1}
$$

**Cubic consequence.** In a cubic graph with no dyadic cycle,
suppose the partition is into induced paths. For each pair
of paths suppose the edges joining their interior vertices
obey the order condition. Then
$$
                    k=\Omega(\exp(c'\sqrt{\log N}))
$$
for an absolute $c'>0$. Thus boundedly many such paths, or
even any fixed power of $\log N$ paths, cannot cover these
graphs at arbitrarily large orders. For a Hamiltonian path
this applies in particular to partitions into consecutive
induced intervals with the stated order on the chords.
Neither the partition nor that order is forced by the
minimum degree condition.

## Two counts of changes

Label a vertex on path $A$ by the other path reached by
its matching edge. Uncovered vertices have no label.
Count consecutive changes from one label to a **different**
label along the directed paths. Only adjacent vertices of
the original path are considered, with no unlabelled vertices
skipped. Write $T$ for the total number of changes.

Take two paths with $e>0$ edges of $M$ between them.
There are $e-1$ successive pairs of these edges and each
pair is successive in both orders, up to reversal. The
ends of such a pair cannot be adjacent on both paths,
since this would make a four-cycle. Choose a side with
a gap. From the first endpoint there in that path's own
direction, take one step forward. Its destination is
either unlabelled or has a different label, since the
pair was successive. Thus we charge one unlabelled vertex
or one counted change. No charge is used twice. The step
is fixed by its destination, the initial label identifies
the other path, and the initial vertex identifies the
gap in that order. Summing,
$$
                          |M|-\binom{k}{2}\le U+T .          \tag{2}
$$

Now fix distinct paths $A,B,C$ and count $t$ changes on
$A$ from label $B$ to label $C$. In order along $A$ write
the adjacent vertices of these changes as
$x_1,y_1,\ldots,x_t,y_t$. They are all distinct, as a
vertex cannot have both labels. If $t>0$, take the edges
at $y_1,y_4,y_7,\ldots$ as the ordered contacts from $A$
to $C$. Between successive chosen vertices $y_i,y_{i+3}$
the three vertices $x_{i+1},x_{i+2},x_{i+3}$ have edges
to $B$. Their other ends are in the same or reverse order,
and their spanning subpaths on $B$ are vertex-disjoint
between the different triples by monotonicity for $A,B$.

This is the [three-path configuration](README.md) with
$m=\lfloor(t-1)/3\rfloor$. Its [density bound](DENSITY.md)
gives $t=O(N\exp(-c\sqrt{\log N}))$, absorbing bounded
values of $t$ in the constant. There are at most $k^3$
ordered triples. This proves (1) by (2).

## Applying the count

In the cubic case use the matching of all edges joining
interiors of distinct paths. Indeed every internal vertex
has exactly one incident edge off its path and, by inducedness,
that edge goes to a different path. There are at most
$2k$ vertices at the ends of paths, counting a singleton
once. They have in total at most $4k$ incidences not used by
the paths, since even a singleton contributes only three.
Thus $U\le6k$. Equation (1) yields
$$
                 N\le18k+k^2+2C k^3 N\exp(-c\sqrt{\log N}).
$$
If the first two terms sum to at least $N/2$, already
$k=\Omega(\sqrt N)$. Otherwise the last term gives the
claim with $c'=c/3$.

## Allowing high degrees and repeated ends

**Extension.** Let $G$ have minimum degree at least three.
Partition its vertices into $k$ induced paths. For each
pair of paths suppose the edges joining their interiors
can be listed in **weakly** increasing order at both ends,
allowing a separate reversal for each pair. Vertices may
occur repeatedly in these lists. Then again
$$
                  k=\Omega(\exp(c''\sqrt{\log N}))
$$
for an absolute $c''>0$. This condition is imposed separately
on each pair. Even within a single pair a vertex may have
many neighbors. Incidences at path ends are unrestricted.

Call the ends of the original paths terminals, counting a
singleton once, and trim off all terminals. At most $k$
nonempty paths remain, called the interior paths. Every
vertex on an interior path has a neighbor off its original
path, by inducedness and minimum degree. We first find a
small set $S$ of vertices meeting all edges between distinct
interior paths.

### Marking opposite vertices

Take the ordered list of edges for a pair of interior paths
$A,B$. For any two edges the sum of the distances between
their ends along $A,B$ cannot equal two. The edges and the
intervening segments would give a four-cycle, even if they
share an endpoint. For successive edges, call the gap long
if the sum is at least three. Each other gap has sum one,
as the graph is simple. No two consecutive gaps can both
have sum one, by weak monotonicity and the same four-cycle
test on the outer edges. Thus every edge except possibly the
first and last is incident in the list to a long gap. Mark
one endpoint of the first and last edges if present.

At a long gap choose a side with distance at least two, say
$A$. At **each** of the two edges mark its opposite vertex
on $B$. Carry this out for all pairs. Every edge between
interior paths has at least one endpoint in the resulting
set $S$.

We claim that
$$
              |S|\le 2\binom{k}{2}
                      +O(k^3N\exp(-c\sqrt{\log N})).         \tag{3}
$$
For a mark made at a long gap, write $x$ for its neighbor
on $A$ along the edge responsible for it. Let $y$ be the
next vertex on $A$ going from $x$ into the gap. No edge
joins $y$ to $B$, as it would lie strictly between the two
successive edges in the list. Choose a neighbor of $y$ off
its original path. Its location $C$ is another interior path
or one specified terminal, viewed as a singleton. Use the
ordered triple $A,B,C$ and direction of the step $x,y$ to
classify the mark.

Fix one class. Take one responsible step for every **distinct**
marked vertex on $B$ in this class. A given $x$ has at most
one responsible edge for a step in this direction. In fact
it must be the last edge at $x$ in the list read in the
direction of the step, since the next edge then moves
strictly past $x$. Thus the chosen $x$ are distinct, and
no $y$ can be one of them because it has no edge to $B$.
Write these steps as $x_i,y_i$ in order on $A$, oriented
in their common direction.

As before, take the contacts at every third $y_i$ and the
intervening triples at $x_i$. The vertices reached on $B$
are distinct and ordered, so the spanning subpaths of the
triples are disjoint. The contacts on $C$ need only be
weakly ordered. Indeed the [ordered-contact proof](README.md#matching-equal-changes)
still works with zero distances between equal vertices
of $C$. The marks in that proof remain strictly increasing
from the positive lengths on the $A$ side. When two closing
edges end at the same exterior vertex they still give a
simple cycle, as the attachment points on $A$ are distinct.
The [density increment](DENSITY.md) uses only the resulting
even intervals. This gives the same bound on the number of
steps, even when $C$ is a singleton. There are at most
$6k^3$ classes, proving (3).

### Bounding the runs between marks

The interior vertices outside $S$ form at most $|S|+k$
runs along the interior paths. For each such vertex choose
a neighbor off its original path. It belongs to $S$ or is
a terminal. Break each run into disjoint consecutive triples
with at most two vertices left over. In each triple the
chosen neighbors of its first and last vertices must differ,
or there would be a four-cycle. Thus we have a path of
length four between them through the triple. No unordered
pair of chosen neighbors occurs twice, since the two such
paths would have disjoint interiors and give an eight-cycle.

Group the possible chosen neighbors into sets $S\cap B$
for each interior path $B$, and one singleton per terminal,
at most $3k$ sets in all. For a fixed interior path $A$
and a fixed ordered pair of these sets $F,H$, consider the
triples on $A$ with first neighbor in $F$ and last neighbor
in $H$. Reading along $A$, both neighbors move weakly
monotonically in their respective sets by the order
assumption, including when $F=H$. The ordered pair must
change at every step. Hence there are at most $|F|+|H|$
such triples. Summing gives $O(k^2(|S|+2k))$ triples
overall, since the sizes of all the sets sum to at most
$|S|+2k$.

Counting also the terminals, marks and leftover vertices,
we conclude from (3) that
$$
          N=O(k^2(|S|+2k))
           =O(k^4+k^5N\exp(-c\sqrt{\log N})).
$$
One of the two terms on the right must account for at
least a constant fraction of $N$. This proves the claim,
for instance with $c''=c/5$.
