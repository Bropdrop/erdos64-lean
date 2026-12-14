# Short chords on a path

Here is the finite test used to force a vertex with no short chord.
Vertices are numbered from zero. The base is either an $n$-cycle,
or a path with $K$ extra vertices on both sides of an interval of $B$
consecutive vertices, so $n=B+2K$. A contact is a chord joining
nonconsecutive vertices at distance at most $K$ on the base. The
required vertices are all cycle vertices or the middle $B$ path
vertices. Each required vertex must touch at least one contact.

## Exhaustive test and certificate format

Start with only the base, choose any required vertex not yet covered,
and try every possible contact there. It suffices to add only one
edge at that step. Every candidate supergraph covering the vertex has
at least one of these extensions, even when it has many contacts per
vertex. No order on the degrees, canonical labeling or maximality
hypothesis is needed. Each recursive step covers a new vertex.
Each rejected extension must supply a simple path in the current
graph between its endpoints of length 3, 7 or 15. Closing with
the proposed edge supplies a simple cycle of length 4, 8 or 16.

An exclusion certificate is a depth-first byte stream. Each node
starts with the chosen uncovered vertex. For possible other ends
in increasing order, byte zero starts a recursive subcertificate
after adding the edge. Otherwise the byte is the path length,
followed by the internal vertices of the witness in order. All
indices fit in a byte. Each complete order or path test can be
saved and checked separately, with a fixed initial graph and
parameters. A verifier must require a valid pivot at every node,
all branches in their prescribed order and exact end of file.
A timeout or a surviving graph cannot supply such a certificate.

## What the certificates prove

On a simple path of 36 vertices numbered $0,\ldots,35$, suppose
each of the 20 vertices $8,\ldots,27$ is incident with a chord of
span between two and eight, inclusive. Then there is a simple cycle
of length 4, 8 or 16 in the path plus those chords. In particular,
this holds for **any 20 consecutive vertices** with such contacts
on a cycle of order at least 36. Take the eight preceding and eight
following vertices as margins. All 36 positions are distinct and all
the required contacts lie within them.

The 20 is sharp for this path statement. The explicit 35-vertex
path with eleven added edges in [check.py](check.py) covers all
19 middle positions. For each possible least vertex the checker
enumerates every simple path starting there on at most 16 vertices
and using only larger vertices thereafter. No path on 4, 8 or 16
vertices closes. This test makes no assertion about longer cycles.

On a simple cycle of **any order**, if every vertex has such a
chord, a power-of-two cycle exists. For orders 3 through 35 the
checker uses the cyclic model, skipping 4, 8, 16 and 32 because
the given cycle itself suffices. In the 29 remaining orders it
checks the stronger 4, 8 or 16 conclusion. An uncovered pivot
with no possible chord is a valid leaf, for example at order 3.

## Replay

From the repository root run

    python3 research/boundary012/contacts/check.py --cache /tmp/contacts012

The C++17 generator supplies one stream per order. Each stream
is checked by separate Python code, which reconstructs the entire
set of legal extensions and verifies the closing paths without
calling the generator. With the optional cache a rerun regenerates
only missing orders and verifies all streams again. No unfinished
subtree is counted as a proof. The packet replay omits the cache
and regenerates everything, recording each SHA-256 digest.
Together the 30 certificates have 165,103 nodes, with 630,010,
1,232,758 and 281,120 closing paths for lengths 4, 8 and 16
respectively. This is a computer-assisted finite lemma.

## Span nine and ten choices of length

**Flexible path lemma.** On a path indexed $0,\ldots,38$, suppose
each of $9,\ldots,29$ has a chord of span two through nine.
There is a simple cycle of length 4, 8 or 16, or the segment
$[8,30]$ contains simple paths from 8 to 30 of **every length
from 13 through 22**. Their vertices all lie in the segment.
The chord hypothesis allows the other ends in the full path,
including the margins.

For this additional certificate set $K=9$, $B=21$. Use the same
branching rule. Permit one additional byte, 255 in place of a
pivot. It is allowed only for this path test, when all 21
requirements have been met. At such a leaf the Python verifier
itself enumerates simple paths, extending only to unused neighbors
in the segment, stopping at 30, and requires all ten lengths.
In particular, one can save any number of edges from zero through
nine, without using any vertex in the margins beyond 8 and 30.
For a supergraph all of these paths remain available.

The path test uses 514,259 pivots and 370 leaves of this additional
type. Four further cycle tests use $K=9$ at orders 3, 6, 12, 24,
with no such leaves allowed. These are the orders $3M<39$ for
$M$ a power of two. Over **all 35 certificates** the totals are
680,362 pivots, 370 flexible leaves and 2,525,809, 5,874,039 and
1,472,372 witnesses closing cycles of length 4, 8 and 16. The
single replay command above includes both values of $K$.
