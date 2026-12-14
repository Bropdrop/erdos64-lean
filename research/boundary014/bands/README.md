# Ordered links between two paths

These are computer-assisted sufficient conditions for a simple dyadic
cycle. They use the ordering and the actual distances between contacts.
They apply both within a cycle and between different cycles.

## A restriction on the permutation at every scale

Let $A,B$ be two vertex-disjoint simple paths on $k$ vertices each.
Choose a bijection $f$ from $A$ to $B$ and a simple path of length
$L$ from each $a$ to $f(a)$. The link interiors must be disjoint from
one another and from the two paths. Unused edges are allowed. Number
each path in order. An interval of the permutation is a consecutive
set of positions whose images form a consecutive set, in any order.

**Theorem.** Each of these conditions forces a simple cycle of length
4, 8, 16 or 32.

* $L=1$ and there is an interval of size 2 through 13.
* $L=2$ and there is an interval of size 11.
* $L=3$ and there is an interval of size 3 through 12.

Thus for $L=1$ and $k\ge2$, in any failure a *smallest* nonsingleton
interval has size at least 14. Restricted to this interval, the
permutation has no proper nonsingleton interval. More generally,
consider a rooted tree partitioning the full interval recursively into
two or more smaller intervals, down to singletons. For $L=1$ a
partition with at most 13 children per node forces a dyadic cycle,
since a lowest internal node gives a forbidden interval. For $L=3$
and $k\ge3$, at most six children suffice. Take a lowest node of size
at least three. All its children have at most two elements, so it has
size at most twelve. These consequences allow arbitrary $k$.

Uniformly multiplying **all** lengths by a power of two $D$ gives
the same conclusions with cycle lengths multiplied by $D$. In this
version consecutive marked positions along the two paths must be
exactly $D$ edges apart, and the joining paths have length $LD$.
The interiors of all the representing paths must be disjoint and
avoid every marked position. This ensures a simple cycle lifts to a
simple cycle with the stated length.

## The local tests

The finite cases verified below use paths on $n$ and $m$ vertices.
Each vertex of the first must be joined by a link to one of the
second. In the last column, distinct means the chosen ends on the
second path must all be different. The interiors have the same
disjointness requirements as before.

| $n$ | $m$ | $L$ | Target ends |
|---:|---:|---:|---|
| 2 through 8 | $n$ | 1 | distinct |
| 9 | 13 | 1 | distinct |
| 13 | 10 | 1 | may repeat |
| 11 | 11 | 2 | distinct |
| 3 through 10 | $n$ | 3 | distinct |
| 11 | 12 | 3 | distinct |

Each row suffices for a simple cycle of length 4, 8, 16 or 32.
This proves the interval theorem by restricting to the paths along
the interval and its image. For sizes 9 through 13 at $L=1$ take
the first nine positions and use the entire target interval.
For sizes 11 and 12 at $L=3$ take the first eleven. When the target
interval has fewer than the listed $m$ positions, append a pendant
path to one end just for the test. No simple cycle can use a pendant
edge, so the cycle lies in the original graph.

In particular, in a failure at $L=1$, **every nine consecutive**
positions must have images of diameter at least 13 (measured in
edges), even when those images do not fill an interval. Likewise
for $L=3$ every eleven must have image diameter at least 12.

### A cut at an edge

Here the two paths have 18 vertices each, numbered from zero,
and an additional edge joins their zeroth vertices. They can for
example be the two arms of a longer path about its middle edge.
Suppose on **each** arm every position $0\le i\le5$ has a further
edge to a position $j$ on the opposite arm satisfying
$$
                        j<15\quad\text{or}\quad |i-j|\le12 .
$$
The same target can be used more than once. Then there is a
simple cycle of length 4, 8 or 16. This excludes even highly
nested near-diagonal assignments around that edge. For example,
on a Hamilton cycle of order at least 36 with minimum degree three,
the hypothesis follows if at these twelve positions every edge
off the cycle goes to the indicated opposite range.

## Certificate and coverage proof

Run from the repository root using Python 3 and a C++17 compiler.

    python3 research/boundary014/bands/check.py --cache /tmp/ordered-links

Omit the cache to regenerate all 20 independent streams from scratch.
A cached replay rechecks every byte, generating any missing case.
Each case is independently restartable.

Represent links by edges of weight $L$ for the purpose of the test.
The two original paths and the possible central edge have unit weight.
The reduction is exact for the witnesses. A cycle on distinct marked
vertices uses each link at most once. Its lift inserts the prescribed
disjoint interiors, so there are no repeated vertices before return
and the sum of the weights is the exact number of edges. No extra
edge is required to close this traversal.

Start from the two paths and the possible central edge. At each node
choose one required vertex still lacking a selected contact. Try every
permitted opposite vertex in increasing position order. In an injective
case omit already used targets. In the central-edge test omit the
central edge itself. In that test choosing a new edge can satisfy
requirements on both arms. Any desired configuration extending the
node contains some such choice at the pivot. Thus recursively covering
all the extensions covers every desired configuration, including hosts
with higher degrees. There are no symmetry reductions. Each recursive
step reduces the number of unsatisfied requirements.

The [generator](generate.cpp) writes a depth-first byte stream. Each
node starts with a pivot vertex. Labels in the two separate paths
are consecutive from zero through $n+m-1$, first path first. For the
central-edge test the two arms use even and odd labels respectively,
starting at zero and one. For each extension a zero byte means add
the edge and read a recursive node. A positive byte $q$ is followed
by the $q-1$ intermediate vertices of a path in the current graph
between the proposed endpoints. Its edges, together with the proposed
link, must close a cycle of an allowed length. A node without possible
extensions is valid only when its unsatisfied pivot has no legal target.
There is no instruction for accepting a fully covered graph.

The independent [Python verifier](check.py) reconstructs the allowed
pivots and all target lists. For every rejected extension it checks
that the path uses distinct vertices and actual edges, and adds the
new link weight to the verified path weight. It enforces exact end
of stream and prints per-case counts and SHA-256 digests.

| Branch nodes | Length 4 | Length 8 | Length 16 | Length 32 |
|---:|---:|---:|---:|---:|
| 423,152 | 126,791 | 543,345 | 1,261,202 | 155,543 |

This is a local certificate, without a Lean formalization. The large
link count in [packet 013](../../boundary013/README.md) alone supplies
neither consecutive contact positions nor the specified ratios of
lengths.
