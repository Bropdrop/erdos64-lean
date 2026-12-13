# An extra step and the antipodal case

Let $C$ be a shortest eligible circuit of length $m$ in a simple
graph. Eligible means balanced for the given edge signs modulo
two or containing a designated flexible vertex. Assign signs on
edges at flexible vertices to make $C$ balanced if needed, and
switch so that $C$ has all signs zero. Every shorter simple
circuit then has sum one. Suppose that at every vertex entered
by an edge there are at least four allowed exits other than that
edge. They need not be all the other edges.

Start with $u$ on $C$ and an exterior neighbor $z_1$ having no
other neighbor on $C$. We seek an induced path
$u,z_1,\ldots,z_k$ with no other edges to $C$, using allowed
exits at each step after the first. We can reach

* $k=m-2$ if $m\ge9$,
* $k=4$ if $m=8$,
* $k=3$ if $m=7$.

Here and below, a candidate next vertex is the neighbor across
an allowed exit. All candidates are off $C$ and the earlier
path by the invariant, except the predecessor which is excluded.
The following proof strengthens the
[original chain argument](../../boundary030/long/README.md#successive-detours).

## Returning to the path

For $k\le m-3$, at most one candidate at $z_k$ has a neighbor
among $z_1,\ldots,z_{k-1}$. Otherwise take two routes of length
two to $z_i,z_j$ where $1\le i\le j<k$. The three circuits in
their union with the path from $z_i$ to $z_k$ have lengths
$$
                    k-i+2,\quad k-j+2,\quad j-i+4 .
$$
This also holds for coincident targets. Each is less than $m$,
including at $k=m-3$. Their sums add to zero, impossible.
Discard such a candidate if present.

If no extension remains, at least three other candidates return
to $C$. Select a route of length two through each to a vertex
of $C$. A route’s bit, including when we discuss its suffix, is the sum from $u$ along the chosen
path and then the route. For two routes with the same bit their
targets must be at cyclic distance at least $m-4$. Indeed the
two routes with the shorter arc of $C$ would otherwise make a
shorter balanced circuit, also when both targets coincide.
For $m\ge9$ even one equal-bit pair is impossible.

## Eight vertices

Number the vertices on $C$ modulo eight with $u=0$. Equal-bit
targets via different candidates must be antipodal. A bit-zero
target must be at distance at least $6-k$ from 0, by closing
the return of length $k+2$ along the shorter arc. At $k=1$
there are only bit-one returns, so at least two choices of
$z_2$ are possible.

Call a path blocked when it has no extension. At $k=2,3$ a
blocked path has, after the earlier-path discard, **exactly**
three candidates. Two give bit one at antipodal targets and
one gives bit zero. Indeed there can be at most two bit-one
candidates and at most one bit-zero candidate, since the latter's
targets are restricted to $\{4\}$ at $k=2$ or $\{3,4,5\}$ at
$k=3$. This holds for every independent choice of a target
for each candidate. In particular the bit through each such
candidate is fixed even if it has several neighbors on $C$.

At most one of the choices of $z_2$ is blocked. Two such
choices would give two bit-zero paths of length three from
$z_1$ to 4. Their penultimate vertices meet $C$ while the
first internal vertices do not. If the penultimate vertices
are different this gives a balanced six-cycle, and if equal,
a balanced four-cycle. Choose an unblocked $z_2$.

If a candidate at $z_2$ has a neighbor on $C$, no choice of
$z_3$ can be blocked. Compare this two-step return from $z_2$
with the returns through a blocked $z_3$, reached in three
steps from $z_2$. These use different internal vertices since
the last candidates at $z_3$ under consideration have no edge
to $z_2$. Two equal bits would require target distance at
least three. For bit one the earlier target is within two of
one of the antipodal pair. For bit zero the earlier target is
4, within one of every later bit-zero target. Both are impossible.

Otherwise at least three choices of $z_3$ survive. For any two
blocked choices compare their bit-zero paths from $z_2$ of
length three. They cannot use the same penultimate vertex.
Indeed both could then choose the same target on $C$, since
the bit is fixed, giving a balanced four-cycle. The paths are
therefore internally disjoint, and their targets must be at
distance at least two to avoid a shorter balanced circuit.
At most two such targets fit among $3,4,5$. An unblocked
choice remains and the fourth step follows.

## Seven vertices

Number the vertices modulo seven with $u=0$. At $k=1$ every
return has bit one since $3+3<7$. The targets of distinct
returning candidates must be at distance at least three, so
at most two candidates return. At $k=2$ a bit-zero target must
be 3 or 4, by the same shorter-arc argument. Thus if blocked
after two steps, exactly three candidates remain after the
earlier-path discard. Two have bit one with targets at distance
three and one has bit zero.

If two candidates at the first step returned to the circuit,
their bit-one targets at distance three exclude six vertices
for the later bit-one targets. Indeed the latter must be at
least two away from each former target, by comparing the
two- and three-step routes from $z_1$. Their interiors are
disjoint since a remaining candidate at $z_2$ does not meet
$z_1$, and $z_2$ is fresh relative to the circuit. This leaves
only one vertex, so no choice of $z_2$ is blocked.

Otherwise at least three choices of $z_2$ exist. If all
were blocked two would give bit-zero routes to the same
target in $\{3,4\}$. As at order eight this yields a balanced
four- or six-cycle. An unblocked choice therefore exists,
giving three steps.
