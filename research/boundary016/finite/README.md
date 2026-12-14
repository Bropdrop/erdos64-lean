# Two units of degree deficit through order 23

**Computer-assisted theorem.** Every nonempty simple graph $G$
on at most 23 vertices with
$$
                  D(G)=\sum_v\max(0,3-\deg_G(v))\le2
$$
contains a simple cycle of length **4, 8 or 16**. There is no
maximum degree assumption. In particular, in this order range
every **specified edge** of a graph of minimum degree at least
three can be avoided by such a cycle. Delete that edge first.

This is a two-deficit result. The published ordinary bound through
40 cited in [the earlier record](../../../docs/CONTINUATION.md)
applies to minimum degree three. We do not use that bound, any
cubic classification, or a theorem about graphs with a prescribed
maximum degree.

## Why two starting graphs suffice

Assume a failure, choosing least order and then fewest edges.
It is connected by passing to a component. It has minimum degree
at least two since removing a leaf eliminates its two units of
deficit and costs at most one at its neighbor. With no deficit,
deleting an edge would keep deficit at most two. With deficit
one, deleting its degree-two vertex costs at most two after
eliminating one. Thus there are exactly two degree-two vertices,
called terminals, and all other degrees are at least three.

Deleting either terminal shows both its neighbors are cubic.
Indeed if a neighbor has higher degree the deletion costs at most
one after eliminating one. The terminals are nonadjacent, since
deleting both would leave deficit at most two. The remainder is
nonempty since a simple graph with these degrees has other
vertices. The terminals have at most one common neighbor since
two give a square. Label them 0 and 1. Up to relabeling the
initial edges can therefore be taken as
$$
    02,03,14,15 \qquad\text{or}\qquad 02,03,14,12 .
$$
Only these edges have yet been specified. Edges between other
vertices of these seeds can be added later.

## Safe exclusions during completion

Call degree at least four high. No two high vertices are adjacent,
since deleting such an edge preserves deficit. A vertex already
high cannot cease to be high. A high vertex of degree $d$ has
$d$ cubic neighbors. The $2d$ other incidences there reach distinct
vertices other than the center, since a repetition would give
a square. Thus $2d\le22$, including when two neighbors are adjacent.

No nonterminal has three neighbors each of which is high or a
terminal. If it did, the vertex would itself be cubic since no
high vertex is adjacent to either type. Delete this vertex and
all its $s$ adjacent terminals. The remaining deficit is at most
$2-s+s=2$, since the high neighbors each lose just one edge and
each deleted terminal contributes at most one further lost edge.
The remainder is nonempty because at least one high vertex remains.
The same exclusions apply once the required incidences and high
degrees are visible in a partial graph.

Before adding an edge from $v$ to $x$, reject it if there is
already a simple $v,x$ path of length 3, 7 or 15. The function
'avoid' in [search.cpp](search.cpp) extends the path only to
neighbors outside the used vertex mask and takes all such choices.
It marks just the endpoints at those depths, skipping depths that
cannot fit. Each new forbidden cycle would be detected at its last
edge. No larger power of two fits. Attaching a fresh leaf cannot
create a cycle.

## The completion tree

The current graph is a partial **subgraph**. A nonterminal is
called full at degree three, but can receive further edges unless
it is locked by adjacency to a terminal or known high vertex.
Terminals are full and locked from the start. The designated
source $v$ is the least-index nonfull vertex, which needs one
or two edges to reach degree three. Add exactly that many, in
one batch. Choose any subset of eligible old targets of size
at most the need, in increasing order. Recheck the forbidden
paths before the next old target and enforce the degree exclusions.
Use fresh, consecutively labeled vertices for the rest of the
batch if they fit. This placement of fresh vertices last just
names previously unseen targets. They can themselves receive
arbitrary later edges subject to the tests.

Two old targets with equal neighborhoods outside their own pair
are interchangeable. Their transposition is an automorphism of the
current partial graph fixing the source and terminals. Neither
can be a terminal and the full, high and locked statuses follow
from adjacency. Among the targets still available in the sorted
list, skip a later twin when selecting the next target. A proposed
completion selecting the later twin first can swap the two names.
The earlier twin was not already selected and the rest of the
sorted batch remains possible after the swap. This argument is
local to one choice and does not require any symmetry of the
unknown final graph.

Inductively a minimum failure extending a partial graph has the
necessary number of missing incidences at $v$. Take any such
incidences in the failure, using the renaming just proved. No
exclusion can block their addition. The cap still holds. Each
batch permanently fills another old vertex, so this process
terminates. When every current vertex is full, even if some
vertices or edges have not been exposed, the current nonempty
graph already has the required deficit bound. The program prints
the adjacency masks and exits with code 2 there. An exhaustive
run with no such state contradicts the assumed failure.

## Certificates and replay

With Python 3 and a C++17 compiler run

    python3 research/boundary016/finite/check.py
    python3 research/boundary016/finite/reference.py

The first command compiles the source, generates the complete
depth-six frontier separately for the two seeds, and actually
reruns every subtree. The frontier contains child numbers, starting
at zero, of six successive completed batches. Branches exhausted
earlier were checked during frontier generation. A successful
candidate there would also stop the run. Each subtree replays
its prefix, then checks all its descendants, recording nodes,
dead ends and node counts by step. All records must agree exactly
with [frontier.txt](frontier.txt). The profile is a replay check.
The absence result depends on the exhaustive traversal.

| Shared neighbor | Subtrees | Reported nodes | Dead ends |
|---|---:|---:|---:|
| No | 754 | 37,718,465 | 18,811,023 |
| Yes | 98 | 1,141,668 | 584,388 |
| Total | 852 | 38,860,133 | 19,395,411 |

Node totals include prefix replays and exclude the separate
frontier construction. All subtrees returned zero. For resumable
local runs one can add the option below. Only use a checkpoint
directory from one's own trusted runs. The default verification
does not read any checkpoints.

    python3 research/boundary016/finite/check.py --workers 4 --checkpoints /tmp/terms-progress

The [independent reference](reference.py) uses just one terminal
at first, dynamically selecting the other. It adds one edge per
step, compares whole vertex lists when seeking paths and omits
the twin, ordering and high-vertex exclusions. Its separate check
through order **14** exhausts 725,773 nodes. It does not verify
orders 15 through 23.

## Cut consequences for larger graphs

In a dyadic-free graph of minimum degree three every nonempty
shore of an edge cut of size at most two has order at least 24.
Indeed all lost degrees together cost at most two there. Thus
such a graph of order below 48 must be 3-edge-connected.

If deleting at most two vertices disconnects the graph, each
component $U$ left behind has at least **22** vertices. For
each deleted vertex with at least two neighbors in $U$ retain
that vertex together with $U$, at cost at most one unit of
deficit. Omitting either other vertex costs at most one incidence
in $U$. This gives total deficit at most two on at most $|U|+2$
vertices. More precisely if the separator has size $s=1,2$ then
$|U|\ge24-s$, so a separation needs order at least $48-s$.
Consequently below order 46 the graph must be 3-vertex-connected.
At order 46 any separating pair leaves exactly two components
of 22 vertices, and both deleted vertices must have at least
two neighbors in each. These implications concern arbitrary
degrees. They do not settle all graphs in those order ranges.
