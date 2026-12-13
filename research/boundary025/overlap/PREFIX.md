# A compulsory second meeting

Use the [paired returns](README.md) around a ten-cycle $T$ in a
**subcubic** graph, with its vertices cubic. Suppose the girth is
ten and there is no simple cycle of length 16, 32 or 64.

**Theorem (computer-assisted).** For any collection of paired
returns meeting all twenty requests, at least one of these occurs.

* Two returns with four distinct endpoints have paths meeting
  outside $T$.
* Two returns with exactly one common endpoint have paths that
  meet again after diverging from that endpoint.

This rules out even a branching tree of shared initial paths at
each root with independent interiors between different pairs of
roots. Within the two paths of a single return no restriction on
their other intersections is imposed.

Assume both alternatives fail. By the [cover test](README.md),
we may keep just one paired return on each single-edge interval.
It provides paths of lengths 16 and 17 joining the ends of that
edge externally. Write $P_i^j$ for the path of length $16+j$ on
edge $i,i+1$, with $j=0,1$. Paths at nonadjacent edges are
disjoint. At adjacent edges each choice of two paths intersects
in exactly a common initial path read from the shared vertex.
The length of this initial path can depend on both choices.

## Local data and the overlap test

At $i$ use a two-by-two matrix $H$ with entry $h_{jk}$ equal to
the common prefix length of $P_{i-1}^j,P_i^k$, both read from $i$.
All entries are positive since the initial edge off $T$ is unique.
Joining the two paths after removing the common prefix gives a
simple exterior path of length $32+j+k-2h_{jk}$ between $i-1$
and $i+1$. It must pass the joined-path test of [check.py](check.py)
against all independent choices away from these three roots.
In particular the joined length is at least 12. It suffices to
test $1\le h_{jk}\le15$.

Also let $l,r$ be the common prefix lengths of the two paths of
the left return and those of the right return at $i$, respectively.
For the two paths on any one edge the sum of the common prefix
lengths at its two ends is at most 11. Indeed that sum must first
be below 16, since overlapping even at a vertex on the shorter
path would repeat a vertex on the longer one at two consecutive
indices. Removing the two common portions leaves distinct paths
with the same endpoints, of total length at least ten. Thus
$33-2(r_i+l_{i+1})\ge10$, as claimed. In particular both values
are between one and ten.

For three paths starting along the same edge, among the three
pairwise common prefix lengths the minimum occurs exactly twice.
At the first divergence there are only two forward edges, so
exactly two paths go together one step farther. No path can end
at the divergence before it takes a different edge, since all
interiors avoid $T$ and even paths with the same endpoint have
different lengths. Given the two entries in a column of $H$,
this rule restricts $l$ to their minimum if they differ, or to
values strictly larger if they agree. Intersect the two column
conditions. Apply the row tests to $r$. For each matrix keep
just the smallest allowed $l,r$, since only upper bounds will
be used. This leaves 542 possible states.

For consecutive matrices $H,H'$ we have $r+l'\le11$. Also, for
$j=0,1$,
$$
      \max(r,h_{0j},h_{1j})+\max(l',h'_{j0},h'_{j1})<16+j.
$$
Indeed consider the path $P_i^j$ from the first root to the
second. Prefixes shared with a preceding path and suffixes shared
with a following path cannot even touch, since those other paths
are disjoint. Neither can such a prefix reach a suffix shared with
$P_i^{1-j}$. A vertex in both would have the same index from $i$
in the two paths, by their prefix intersections with the preceding
path. It would have the same index from $i+1$ by the shared suffix,
contrary to the different path lengths. The reversed argument
handles the other mixed bound. The test still holds with the
stored minima.

## Actual simple cycles from consecutive choices

A word of $w$ consecutive matrices spans $w+1$ edges of $T$.
We use $1\le w\le7$. For each of the edges either keep the edge
or substitute one of its two exterior paths. Where two paths are
substituted consecutively, omit their common initial path from
both, joining them at the divergence vertex. The preceding strict
bound ensures the two omissions on a path never meet. The result
is simple. Different nonadjacent substitutions are disjoint,
neighbors now meet only at their junction, and no retained root
edge has an endpoint internal to a remaining exterior piece.

The gain over $w+1$ is the sum of $15+j$ for all substitutions
minus twice the sum of the relevant matrix entries at consecutive
substitutions. Close by the remaining root edges. We can also
substitute $k$ disjoint single-edge returns on the $8-w$ vertices
outside the block for every $0\le k\le\lfloor(8-w)/2\rfloor$.
They are independent of all block choices. Thus a gain $g$ gives
simple cycles of every length
$$
                         10+g+15k+t,\qquad 0\le t\le k.
$$
In particular $g\ge0$ by girth. When **every** edge of the block
was replaced, the remaining path uses only the two terminal
vertices on $T$, so we can instead close on the original block
itself. This gives a simple cycle of length $2(w+1)+g$.

## Finite verification

[The checker](prefix.py) keeps bitsets of the possible gains by
last choice, once allowing all choices and once requiring all
edges replaced. Initially there is just one edge and gains are
$0,15,16$. A shift adds the next gain and subtracts the cost of
the junction, and union combines alternatives. Bits for negative
gains are unnecessary by girth. Any attainable length of 16, 32,
64 or 128 rejects the word.

At each width retain only words admitting a one-position shift
in **each** direction within the list. Iterate this deletion to
stability. Every actual cyclic sequence of ten matrices survives
these deletions, because all its windows must occur together.
For the next width try all words with retained prefix and suffix
of the previous width, using their overlap. The consecutive
matrix test is imposed at width two. Longer words inherit it.
A word's gain sets depend only on the word, so no information
from a different predecessor is required.

| Width | After length tests | After shifts |
|---:|---:|---:|
| 1 | 542 | 542 |
| 2 | 15,251 | 14,713 |
| 3 | 146,688 | 95,637 |
| 4 | 416,367 | 147,605 |
| 5 | 190,377 | 15,520 |
| 6 | 7,828 | 72 |
| 7 | 4 | 0 |

Thus no such cyclic sequence exists. From the repository root run

~~~sh
python3 research/boundary025/overlap/check.py
python3 research/boundary025/overlap/prefix.py
~~~

The case in which routes from different intervals diverge and
then meet again is outside this exclusion. Moreover, paired
returns on common intervals need not be supplied by the two
separate minimality arguments.
