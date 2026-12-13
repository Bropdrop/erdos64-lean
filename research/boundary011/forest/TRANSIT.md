# Letting a route pass through a high-degree corner

The excess degree term in [the unrestricted bound](DEGREES.md) can
be removed **on the band itself** when the block lengths are close
enough to the girth. Unlike that bound, the following statement does
not need a greedy packing.

**Theorem.** Take a finite simple graph $G$ of total degree deficit
from three at most one. Delete any set of vertices $D$ leaving a
graph of girth at least $m$. Let $b$ be the number of edges from $D$
to its complement. Use the integer parameters of
[the returns theorem](../scales/RETURNS.md), with the additional
restriction
$$
                        H<2m-6p .
$$
Suppose $G-D$ has disjoint cycles of lengths in $[m,H]$ covering
$W>0$ vertices, and
$$
                  b+1+2|E(G)|/p\le 0.30 W.                    \tag{1}
$$
Then $G$ contains a simple dyadic cycle. There is no upper degree
bound, even on cycle vertices.

In either minimum case one may use $4n$ for $2|E(G)|$ by the
[edge count](DEGREES.md). For $D$ empty the only size condition
is $1+4n/p\le0.30W$ in such a minimum. For a greedy packing, one
may take $D$ to be the vertices removed before reaching length $m$.
Then the cut term $b$ accounts only for that earlier removal.

## A reversible walk that can cross the proposed blocks

Call the specified cycles blocks. Temporarily erase their cycle
edges but keep their corners. At each corner $v$ with at least
one remaining incidence, attach one new pendant vertex called its
terminal. A corner has $d_G(v)-2$ original incidences left,
including edges into $D$. Thus at most one corner gets no terminal.
All ordinary vertices outside $D$, except isolated corners, now
have degree at least two, counting terminal edges.

Launch one unit from each terminal into its corner. At every
subsequent arrival outside $D$ and the terminals, choose uniformly
among the incident edges except the one just used. Stop upon
reaching $D$ or any terminal. In particular, when entering a corner
of original degree four, one may exit on its other original unused
edge or stop via its terminal. Terminal edges are bookkeeping only.
Length counts just original edges.

A directed edge has total traversing mass at most one, summed
through any finite horizon, as in [FLOW](../scales/FLOW.md).
Indeed this holds initially on the terminal departures. Every
other directed edge from degree $d$ receives contributions from at
most $d-1$ incoming directions at the preceding horizon, each
scaled by $1/(d-1)$. Thus at most $b$ units ever stop in $D$.
The mass still traveling after $p$ original edges, with the next
possible terminal stop included, is at most $2|E(G)|/p$, since
every such walk has consumed $p$ original traversals. Consequently
at least $0.70W$ units connect two terminals by way of at most $p$
original edges.

Each such original path is nonempty and simple. Nonbacktracking
and the girth bound rule out repeats. More generally a path of length
at most $3p$ using no block edges cannot connect different corners
of one block. If it has other visits to that block take the subpath
between consecutive visits. The shorter internal arc closes it to
a cycle of length at most $3p+H/2<m$. This excludes a return to
the departure block by every surviving path. The same observation
applies to a walk between distinct corners by first shortening it
to a simple path without changing endpoints.

The complete terminal-to-terminal paths, with the bookkeeping edges
removed, have symmetric weights. Reversal preserves the product of
transition probabilities at all original vertices, **including both
endpoint corners**. Outgoing weight at each corner is at most one
because it has just one terminal. At this point the paths may cross
other blocks internally.

## Peel before truncating

Use the weighted deletion in FLOW on the **two endpoints** of these
full paths. A nonempty family of blocks remains with incident
weight at least $0.35M$ per block of length $M$, hence at least
$0.35M$ different starting corners. From each such corner take a
surviving path in its outgoing direction and stop it at its first
subsequent visit to a retained block. There is such a visit because
the final block is retained. It is a different block by the girth
observation. Take these truncated paths as the route family. The
number of active corners still meets the requirement, and their
interiors avoid all retained blocks. Symmetric weights are no
longer needed. A visit to a peeled block at a high-degree corner
now causes no difficulty, since the girth bound in $G-D$ applies
there as well.

## Spacing

Two routes from distinct corners of one block cannot intersect
internally. Otherwise splicing gives a forbidden walk of length at
most $2p$ between those corners. At most one corner can have a
route meeting the interior of a given route internally, since two
such hits would give a walk of length at most $3p$. All these walks
remain in $G-D$ and use no block edges.

For blocks of lengths $M,N$ choose one route to the other per
departure corner on the first block having such a route. They have
disjoint interiors. As in [the torus argument](../scales/FLOW.md),
the sum of shorter distances between any two pairs of endpoints
is at least $m-2p$, since the two paths and the two shorter arcs
form a simple cycle. Coincident far endpoints use a single vertex.
Diamonds of radius $(m-2p)/2$ thus show that at most
$$
           2MN/(m-2p)^2\le 2H^2/(m-2p)^2<8H/m
$$
corners can reach this other block, using $H<2m$ and $p\le m/1000$.
All three hypotheses of the returns theorem hold. This proves the
claim.

The width restriction is substantive. In a wider band a short
transit through a previously peeled block could join two corners
far apart on one long cycle. Shortest-first removal by itself need
not prevent this, since the peeled block might have been removed
earlier than that long cycle.
