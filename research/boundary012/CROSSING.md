# Using two crossing chords in the same replacement

Fix a simple cycle $C$ of length $mM$, where $M$ is a power
of two and $m\ge3$ is odd. Suppose the graph has no simple
cycle whose length has odd part below $m$. Consider any family
of arcs of $C$ whose endpoints are joined by a chord, each arc
having $1+w$ edges for some power of two $w\ge4$. Write $U$ for
the union of their vertex sets, including the endpoints.

**Theorem.** If $M\le4$ there are no such arcs. For $M\ge4$
and any power of two $B\ge2$ we have
$$
 |U|\le\min\left\{
     \tfrac52(M-4),\quad
     \tfrac94 M-8,\quad
     2M+8B+M/B
                     \right\}.                                 \tag{1}
$$
In particular $|U|\le2M+O(\sqrt M)$ by choosing $B$ between
$\sqrt M$ and $2\sqrt M$. The argument allows arbitrary
degrees and overlapping arcs. It supplements the
[coverage theorem](COVERAGE.md) by using both chords at some
overlaps.

## Paths of overlapping arcs

Take an inclusion-minimal subfamily with the same union. By
[the coverage argument](COVERAGE.md#proof), all weights $w$
are strictly below $M$, and the graph of conflicts, where two
arcs conflict if they share a cycle edge, consists of paths.
Any independent set has total weight strictly below $M$.
This gives the empty case and lets us assume $M\ge4$.

In component $i$ write $W_i$ for the total weight and $A_i$
for the maximum independent weight. The two alternating sets give
$W_i\le2A_i$. Put $A=\sum_i A_i$. Since all weights are
multiples of four and $A<M$, we have $A\le M-4$.

Let $U_i$ be the vertices covered by component $i$. Each arc
after the first along the conflict path shares at least two
vertices with the preceding arc, so
$$
                |U_i|\le W_i+2\le 2A_i+2\le\tfrac52 A_i.        \tag{2}
$$
This proves the first bound in (1). Each component therefore
has a proper subpath of $C$ as its union of edges. Along that
subpath the successive arcs have strictly increasing starts
and strictly increasing ends, since a contained arc has no private
vertex. This order or its reverse is the order along the conflict
path. Indeed any two consecutive arcs in increasing order must
share an edge, since otherwise no arc on one side of that gap
would share an edge with an arc on the other.

Call a component exceptional if $|U_i|>2A_i$. Then $W_i=2A_i$
by (2) and divisibility by four. Each alternating set is optimal.
The component has at least two arcs. All consecutive overlaps
have length one in edges, except possibly one overlap of length
two. Indeed an overlap of length $d$ saves at least $d-1$
additional vertices in (2), and the sum of these additional
savings can be at most one.

At least one **end** of the conflict path has an overlap of
length one. For a path of two arcs, equality of the alternating
weights makes the two chord weights equal, say $w$. If the overlap
had length two, the two chords and the nonshared pieces of the
arcs would form a simple cycle of length $2+2(w-1)=2w$, impossible.
For longer paths the two end overlaps are distinct.

## A crossing as an alternative

Orient each exceptional component from such an end. Use its
even-indexed arcs, starting the numbering at one. This achieves
$A_i$. In the other components choose any maximum independent
set. The resulting baseline saves $A$ edges. In an exceptional
component let the first two weights be $a,b$, respectively.
We have $a\le b$, since replacing just the second by the first
would otherwise improve this independent set.

There are now two extra choices, independently in every
exceptional component.

* Omit the second chord, losing $b$ of the saving.
* Use both chords in a single path across their union. Number
  the consecutive vertices of the union from $0$ to $a+b+1$.
  The path is $0,a+1,a,a+b+1$. This is a simple three-edge
  path through both chords and the shared edge in reverse. It
  saves $a+b-2$, an **increase** of $a-2$ over the baseline.

The union of the first two arcs is edge-disjoint from the
fourth and all later even arcs. Distinct components share no
edges. The interiors of the new three-edge paths consist of
vertices strictly inside their respective subpaths of $C$.
All replacements thus give a single traversal in the cyclic
order of their junctions, without repeating any vertex before
return. In particular any choices giving total saving $M$
would produce a simple cycle of length $(m-1)M\ge3$ with
odd part less than $m$. Such choices are impossible.

## The small-scale estimate

Write $g=(M-A)/2\ge2$. In a component with $A_i\ge8$ we
already have $|U_i|\le9A_i/4$ by (2). If $A_i=4$ the only
exception to this inequality has two arcs of weight four
overlapping in one edge. It covers ten vertices. Crossing
increases the saving by two there. There must be fewer than
$g$ such components, since otherwise crossing in exactly $g$
would give saving $M$. Consequently
$$
            |U|\le\tfrac94 A+g-1
                 =\tfrac94 M-\tfrac72g-1
                 \le\tfrac94 M-8.
$$

## Combining different scales

Write $N$ for the number of exceptional components. For each
of them put $h=a/2-1$ and $c=b/2$. In units of two, the
available changes to the baseline saving are
$$
                            0,\quad h,\quad -c,
$$
where $h$ is odd, $1\le h<c$, and $c\ge2$ is a power of two.
No selection can sum to $g$. Let $N_c$ count the components
with that value of $c$.

Fix a power of two $B\ge2$. The number with $c>B$ is at most
$M/(2B)$, since each contributes at least $2c$ to $A$.
Among the other components choose the largest $c\le B$ such
that $N_c\ge2c$, if it exists. Reserve $c-1$ of these components
for possible positive changes and a separate $c$ for possible
negative changes.

Suppose at least $g$ unreserved components have scale at most
$c$. Use their positive changes until the running sum first
reaches or exceeds $g$. This is possible since each adds at
least one. The overshoot is less than $c$. The $c-1$ reserved
positive changes have subset sums covering every residue
modulo $c$. Indeed, starting from the residue zero, adding an
odd number enlarges the attainable residue set by at least one
unless it is already full. Otherwise translation by that odd
number would preserve a nonempty proper set, whereas it generates
the whole group since $c$ is a power of two. Use some of the
reserved positive changes to make the overshoot a multiple of
$c$. It remains below $c+(c-1)c=c^2$. Each reserved negative
change subtracts exactly $c$, so we can reach $g$ exactly.
This is the forbidden saving.

Thus $\sum_{q\le c}N_q<g+2c$, summing over powers $q$ of two.
For $c<q\le B$ we have $N_q<2q$. In the absence of a qualifying
$c$ this last estimate holds at every scale up to $B$. In either
case the geometric sum gives
$$
                     N\le g+4B+M/(2B).
$$
Using (2) for exceptional components and $|U_i|\le2A_i$ for
the others gives
$$
 |U|\le 2A+2N\le 2M-2g+8B+M/B.
$$
This proves the last bound in (1).

## Gaps and the degree condition

For a nonempty family the component subpaths appear in cyclic
order. Let $d_i$ count the untouched edges from the last vertex
of component $i$ to the first vertex of the next component.
A shared junction gives $d_i=0$. Putting $J=|\{i:d_i=0\}|$
we have the exact counts
$$
 |U|=\sum_i |U_i|-J,\qquad
 mM-|U|=\sum_i\max(0,d_i-1).
$$
In particular the sum of the positive numbers of uncovered
vertices in the gaps is at least
$$
           (m-2)M+2g-8B-M/B+J.
$$
The total remains valid when components meet at vertices,
and it does not require that the gaps have comparable sizes.

If $m=3$, the graph is triangle-free of minimum degree at
least three and the graph has no dyadic cycle, take all
chord arcs of weight a power of two. Weight one would give
a triangle and weight two a four-cycle, so the theorem applies.
At each unmarked vertex an additional incidence must either
leave $C$ or belong to a chord unaccounted for by these arcs.
If $b$ edges leave $C$ and $z$ chords have neither cyclic
distance of the form $1+2^j$, it follows that
$$
                       b+2z\ge M-O(\sqrt M).
$$
In particular a Hamilton cycle of this length needs at least
$M/2-O(\sqrt M)$ such chords.
