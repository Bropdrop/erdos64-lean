# Forcing arbitrarily many compatible passages on one path

Use either of the two settings of [the limit lemma](LIMIT.md).
These are the dyadic-free selected graph $K$ (including
the larger selection) **with no degree ceiling**, or any
dyadic-free 2-connected graph of minimum degree at least
three and bounded maximum degree $\Delta$. Let $n$ be its
order. Here and below an order threshold for a selected
graph is measured on that graph itself.

**Theorem.** For every fixed positive integer $k$, after
arbitrary deletion of $o(n)$ vertices, there are $\Omega_k(n)$
vertex-disjoint configurations of bounded order as follows.
The constants may depend on $\Delta$ in the second setting.
Each configuration has $k$ pairwise disjoint subdivisions
of $K_4$ of **absolutely bounded** order. Each has two
specified distinct vertices. There is a simple path through
the $k$ subdivisions in order, with arbitrary independent
choices of a simple passage between the two specified
vertices of each subdivision. Between subdivisions it uses
fixed connecting paths, disjoint from them except for their
ends and disjoint from each other.

Moreover the choices include a common **positive** length
increase $w$ in all $k$ positions of a configuration. The
upper bound on $w$ is absolute. Thus between the same
two ends one obtains all the simple path lengths
$$
                     a,\ a+w,\ \ldots,\ a+kw.
$$
The path visits every selected subdivision without re-entry.
The statement is asymptotic for fixed $k$, with a uniform
positive fraction and order bound for all sufficiently
large $n$ along any such sequence. There is no assertion
that the order bound is linear in $k$.

## A subdivision always permits a change at any two landings

Let $F$ be a subdivision of $K_4$ and $u,v$ any two
distinct vertices of $F$. Suppress all degree-two vertices
except $u,v$, giving each resulting edge its **actual**
positive length. This leaves a simple 2-connected graph
whose nonterminals all have degree three. Indeed only
the original six edges have been subdivided, and $u,v$
may be retained even in the same edge. Apply the
[four-path identity](../../boundary032/terminal.md).
A signed combination of the four $u$–$v$ path lengths is
twice a positive edge weight, so the lengths cannot all
agree. Each weighted path expands to a simple path in $F$.
If $|F|\le b$, a change from a shortest to a longest
passage is in $[1,b]$. This works even when neither end
is a branch vertex.

## An infinite family in a single end

By [subdivision packing](../packing/README.md) mark a
linear number of disjoint subdivisions of order at most
an absolute $b$ before the deletions. The selected graphs
have only two possible degree exceptions. Retain marks
of intact subdivisions in [the locally finite limit](LIMIT.md).
Only $o(n)$ disjoint marks can be lost to the discarded
vertices. Thus with positive probability the limit root
belongs to a marked subdivision.

With positive probability the root component has infinitely
many marked subdivisions. Here is a count avoiding any
assumption of transitivity. In a finite sampled graph
consider marked vertices whose radius-$2r$ balls contain
at most $M$ marked vertices and whose radius-$r$ balls
contain at least $r$ vertices. Each such vertex sends a
unit to each vertex in its radius-$r$ ball. Each receiver
gets at most $M$, since all senders to the same vertex
are within $2r$ of one another. Thus the fraction of
eligible vertices is at most $M/r$. Pass to the limit
where all radius-$r$ balls contain at least $r$ vertices
by infinitude, let $r\to\infty$ and take all finite $M$.
A marked root almost surely lies in a component with
infinitely many marks.

Fix such a locally finite graph $H$ having no finite
nonempty set with at most one outside neighbor and at most
two ends. We can take it so that every one of its finite
rooted marked balls has positive limiting probability,
since at each radius the types are countable.

Choose an end and an infinite ray $R$ tending to it such
that after any finite deletion the component containing
the tail of $R$ also contains infinitely many marked
subdivisions in full. Indeed one can use an exhaustion by
balls and pass successively to a component with infinitely
many marks, nested in the previous component. There are
only finitely many components at each stage by local
finiteness. A ray in this direction is obtained by taking
a diagonal limit of shortest paths from the root to marks
in the chosen components. After leaving each fixed ball
these shortest paths stay outside it. In the two-ended
case fix a finite set separating the ends.

## Reaching a ray twice beyond any earlier choices

Let $S$ be any finite set including the fixed end separator
when needed. Let $U$ be the component of $H-S$ containing
a tail $R'$ of $R$. This is the only end represented in $U$.
It contains infinitely many full marked subdivisions.
We show that one of them, say $F$, has two disjoint paths
to $R'$ within $U$, with distinct ends at each side.

The vertices of $U$ adjacent to $S$ form a finite set.
Take a finite connected subgraph $W$ of $U$ containing
them all and one vertex of $R'$. Choose $F$ in the
component of $U-W$ containing the tail of $R'$. For
$v\in W$ a connection from $F$ to that tail survives
in $U-v$. For $v\notin W$ the component of $U-v$
containing $W$ meets $R'$. Every component missing $W$
is infinite, since a finite one would have at most the
one outside neighbor $v$ in $H$. There is just one
infinite component since two would give rays in the
same end separated by $S\cup\{v\}$. It too meets $R'$
on the surviving tail. Thus after any one deletion a
vertex of $F$ still reaches $R'$. There are at least four
vertices of $F$. Finite Menger
suffices even here. Keep one finite joining path, and for
each of its vertices another such path avoiding that vertex.
Their finite union admits two disjoint paths, allowing
zero lengths at common vertices.

If $F$ meets $R'$ in at least two vertices take its first
and last visits as the two landings. Replace the intervening
segment of $R'$ by any passage in $F$. When it meets $R'$
in just one vertex take the trivial path there and a path
avoiding that vertex between $F$ and $R'$, trimmed to have
no other visit to either. When disjoint, trim the two
disjoint paths in the same way. In either case the used
segment of $R'$ runs between the two attachments and can
be replaced by the two arms and any passage in $F$.
Choose $R'$ to be the surviving tail after the last
previously reserved occurrence on $R$, including the
preceding prefix in $S$. This ensures that earlier
segments are untouched.

## Iteration and the finite conclusion

Protect all vertices of the previous subdivisions, arms
and used ray prefix at each step. A new subdivision or
arm could also hit the future ray beyond its two attachments.
The choices above prevent this within the current $R'$.
If enlarging $S$ cuts off an initial part of the unused
ray, first pass along that part as a fixed connector,
reserving it before the new attachments. Equivalently
keep the fixed end separator in the initial prefix region,
begin past its last ray visit, and at every step take
$R'$ precisely after the used prefix. The other reserved
vertices never meet this tail. Thus one obtains arbitrarily
many ordered regions with independently usable changes.
Taking $bk$ regions and keeping a most frequent increase
gives $k$ identical changes, fixing passages on the omitted
ones.

The whole finite configuration lies in some marked rooted
ball of positive limiting probability. It therefore appears
with positive limiting frequency in the finite graphs.
To make the disjoint packing assertion explicit, suppose
there were no uniform bounds. Take a sequence for which
fewer than $n/i$ disjoint configurations of order at most
$i$ can be found at step $i$, with the initial deletion of
size at most $n/i$ and orders tending to infinity. Use
the subsequence and extra deletions in [the limit lemma](LIMIT.md).
For the particular positive-probability ball above, a
maximal disjoint packing of the fixed configuration still
has $o(n)$ members. Their union has $o(n)$ vertices.
Every occurrence of the ball must meet that union for
large $i$, by maximality. Its fixed-radius neighborhood
still has order $o(n)$ by uniform integrability, contradicting
positive frequency. This proves the theorem.

Having multiple paths of lengths in progression does not
yet supply a disjoint exterior return of the required
length. The [two-path version](CYCLES.md) addresses actual
closures under a stronger connectivity hypothesis.
