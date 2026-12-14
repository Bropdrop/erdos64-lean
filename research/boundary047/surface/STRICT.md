# A strict wheel inequality on closed surfaces

Use the 3-connected primitive cubic graph $Q$ of the
[main theorem](README.md), $n=|V(Q)|>4$, in any cellular
embedding on a closed connected surface of Euler genus $g$.
The sphere dual tests of [packet 046](../../boundary046/wheel/README.md)
will be used on embedded disks. A new certificate gives
**strictly positive** final charge at every tested small
center.

In the dual $D$ mark a set $B$ of vertices hitting every
loop, digon and nonfacial triangle. We also allow forbidden
sites in $Q$, requiring all corners of each corresponding
dual face to be marked. At each remaining site use any one
of the four intervals
$$
     I_0=[1,1],\quad I_1=[2,3],\quad I_2=[4,7],\quad I_3=[6,15].
$$
If no simple cycle avoiding the forbidden sites has an
interval sum meeting $\{4,8,16,32,64\}$, then
$$
                        n\le914(g-2)+666|B|.                  \tag{1}
$$
This applies to the actual four-piece replacements. The
intervals count vertices on simple passages, using the
range common to every pair of incidences of that piece.
Each integer in the interval sum is obtainable, independently
in the disjoint pieces. Keeping the joining edges gives a
simple cycle of that edge length, with no passage through
a forbidden site.

## Dual corners and local disks

The dual is a cellular triangular map. A triangular face
has three distinct edges since its primal vertex is cubic
with three distinct incidences. It may repeat a marked
corner. Unmarked vertices occur at most once in any face
because otherwise a loop misses $B$. Degrees count incidences,
including twice at a loop. Every dual degree is at least
four. Indeed each primal face walk is nonbacktracking by
local rotation at cubic vertices, so a walk of length below
four would be a triangle by simplicity. A primal triangle
gives a nontrivial three-edge cut, impossible here.

Every edge joining unmarked vertices is unique for that pair.
At any unmarked center its cyclic list of neighbors has
distinct **unmarked** entries. Repetitions of marked entries
are allowed. Two consecutive unmarked entries are adjacent
by the triangular face between them. Two nonconsecutive
unmarked entries cannot be adjacent, since the resulting
unmarked triangle would have to be a face. These conclusions
require no consistent orientation across the surface.

Label each face by its site's interval, using type zero at
forbidden sites. For an unmarked vertex $x$ let $S(x)$ be
the sum of its incident intervals. For an edge $e$ between
unmarked vertices let $T(e)$ be the sum on its two incident
faces. Use coordinatewise operations on endpoint pairs.
For each tested set $X$ use
$$
                 J(X)=\sum_{x\in X} S(x)
                        -\sum_{e\in E(D[X])} T(e).
$$

We test only sets of unmarked vertices inducing one of the
following patches.

* A singleton or an induced tree, including a proper
  consecutive run of neighbors of an unmarked vertex.
* A center and a consecutive run of neighbors, up to
  the entire rim. Fill the incident triangles between
  consecutive selected neighbors.

Every such patch is a tree or a closed disk. In the fan
and full wheel cases the circular order gives a triangulated
disk with no extra identifications, by uniqueness of the
selected vertices and edges and the absence of rim chords.
The rim size in the full wheel is at least four. In all cases
the patch includes precisely the edges and triangles with
all corners selected.

To see that this gives **one simple primal cycle**, color
the selected vertices 1 and the others 0 and interpolate
linearly on each triangular face, including when outer
corners are identified. In the abstract triangle take
the level $1/2$. Each mixed face has just one segment
joining the midpoints of its two cut edges. The segments
form the boundary of a regular neighborhood of the patch.
Explicitly the region on the selected side consists of the
filled triangles, collars along the exposed edges and
sectors around the selected vertices. An embedded disk
thickened this way is still a disk. The neighborhood of
a tree is a disk too, by attaching leaf disks one at a
time along bands, including on a nonorientable surface.
Thus the segments make one circle. It visits each mixed
face just once. Reading the corresponding primal vertices
across crossed edges gives a simple cycle. Forbidden faces
have no selected corner and are avoided.

A face with $j$ selected corners contributes
$j-\binom j2$ copies of its interval to $J(X)$. This
holds also for repeated marked corners since all selected
corners are distinct. Thus exactly the mixed faces are
counted once. Every tested $J(X)$ must miss the five powers.

## Transfers and the finite check

Use the [rules](rules.h) and [verifier](check.cpp). Give
every dual vertex initial charge $d-6$. All marks have
wildcard label 419 regardless of degree. So do unmarked
vertices of degree at least 15. At remaining vertices keep
the four incident type counts. Number the possible labels
0 through 418 in increasing degree, then lexicographic
order of the four counts, retaining only labels passing
the singleton test. The first 18 labels (degrees 4 to 6)
are small. All others, including wildcards, are donors.

At each face corner of a nonwildcard donor with degree $d$
and counts $c_i$ allocate
$$
       \frac{d-6}{d}+\sigma_u-\frac{\sum_i c_i\sigma_i}{d}
                              +(5e-3)\tau ,
$$
where $u$ is the face type, and $e=1$ if the two other
corners both have label $(4,1,0,0)$, called special, zero
otherwise. Use the four shifts and extra amount of its
modifier, zero for missing entries. A wildcard allocates
$3/5$ at **each corner**, counting repeated marked corners
separately. Divide each allocation equally among the small
corners of the face and leave it unused if there are none.

The shifts cancel around a nonwildcard donor. At most
$3d/5$ incident angles have $e=1$. Indeed a run of special
neighbors is an induced path for every proper subrun
of three or four, since these vertices and the donor are
unmarked. The [special-angle calculation](../../boundary046/wheel/README.md#labels-and-charges)
uses only those paths. On three special vertices, at least
one path edge has an incident type 1, or the interval would
be $[14,17]$. Adjacent edges cannot both have such a face,
by uniqueness at the middle vertex and nonadjacency of
the ends. On four special vertices both end edges having
type 1 would give $[16,18]$. Thus the middle edge is
the unique one with a type 1 on any run of four. This
excludes five consecutive special neighbors. A run of
length $j\le4$ has $j-1\le3(j+1)/5$ special angles,
counting its following nonspecial neighbor with the run.
The bound follows. The table has $\tau\ge0$, so these
donors stay within budget. Unmarked wildcards do as well,
since $3d/5\le d-6$ for $d\ge15$.

On each edge between small vertices take the two flank
codes, each four times the label at the opposite corner
plus the type index of the corresponding face. Order the
codes increasingly, allowing equality. At unequal endpoint
labels $a<b$ transfer the signed gain from $b$ to $a$ for
the matching table key, zero if absent. Equal endpoints
exchange nothing. This convention is independent of any
orientations.

The checker verifies final charge at least $1/25$ at every
small vertex. Here are details of the finite coverage.

* At a center of degree $d$ enumerate every cyclic type
  word $U$ of the given counts up to rotation. Position
  $i$ is the neighbor between types $U_{i-1},U_i$. The
  rim edge from $i$ to $i+1$ has type $U_i$ toward the
  center and exterior type $V_i$. Try every neighbor
  label and every exterior type, with no further symmetry
  restriction. Repeated marked neighbors simply take the
  wildcard label in each position. Edges between repeated
  marks may be loops. Even in that case the two incident
  faces are distinct by the distinct-edge property above.
* For a nonwildcard neighbor the two interior and two
  exterior faces at its slot are distinct. They occupy
  four consecutive corners around that unmarked vertex,
  whose degree is at least four. A face cannot occur at
  it twice. Thus the known face counts must fit this
  label. No multiplicity test is imposed at a wildcard.
* Skip a cut test if any selected vertex is a wildcard.
  Otherwise test the center with one neighbor, and with
  two nonconsecutive neighbors, using the two interior
  face types at each spoke. Test each proper consecutive
  run both alone and with its center, and the full wheel
  including the center. The rim edge subtractions use
  $U_i,V_i$. The nonwrapping tests are made when all their
  data are fixed, with the wrapping cases and full wheel
  at completion. Every rejection thus uses a disk test
  already justified. For unmarked small vertices and
  donors, any possible coincidences between marked vertices
  affect none of these tests.
* A prefix is funded once a lower bound on its balance
  reaches $1/25$. For a small neighbor with an unknown
  flank use the minimum of zero and every signed transfer
  to the center for that label pair. For a donor with an
  unknown third corner count half its allocation at that
  corner without the special bonus. This is safe since
  the allocations and bonuses are nonnegative. For an
  unassigned neighbor take the minimum over its initial
  candidates with both flanks unknown. With all labels
  known the balance is exact. A legal underfunded full
  wheel would terminate the replay with an error.

The table uses units of $1/720720000000$. Its entries
have magnitude below two whole units of charge. All
integer numerators and balances fit signed 64-bit
arithmetic, with at most 15 used as the degree multiplier,
four type counts totaling at most 14 for modified labels,
one modifier per such label, and at most six neighboring
slots and twelve donations for a center. The installer
checks nonnegativity of allocations and exact divisibility
even after halving, and rejects duplicate transfer keys.
A linear program was used to find the table. Neither the
program nor any floating-point computation is a proof input.

## Euler characteristic

Let $h=|V(D)|$, $b=|B|$ and $s$ be the number of small
vertices. Put $A=\sum(d-6)$. Every mark retains at least
$2d/5-6\ge-22/5$. By the verified balances and conservation,
and also by the initial degrees,
$$
      A\ge s/25-22b/5,\qquad A\ge h-3(s+b).
$$
Multiplying the first inequality by 75 and adding the
second gives $76A\ge h-333b$. The map has $n$ triangular
faces, so $h=n/2+2-g$ and $A=6(g-2)$. This gives (1).

## Reproduction

Run from the repository root with a C++17 compiler.

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary047/surface/check.cpp -o /tmp/strict047
/tmp/strict047 > /tmp/strict047.out
diff -u research/boundary047/surface/counts.txt /tmp/strict047.out
```

The [recorded output](counts.txt) covers 51 canonical words,
14,190,043 visited prefixes and 13,743,681 funded prefixes.
