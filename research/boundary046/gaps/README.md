# Planar graphs with unrestricted degrees away from two triangle configurations

**Theorem.** Every nonempty finite simple planar graph of minimum
degree at least three has a simple cycle of length **4, 8, 16,
32 or 64** if both of the following configurations are absent.

1. A triangle through a vertex of degree at least four.
2. Two vertex-disjoint triangles joined by an edge and by a path
   of length two, the path having its internal vertex of degree
   at least four outside both triangles. On each triangle the
   two links have distinct ends.

These are ordinary subgraphs. Extra edges do not invalidate
an occurrence. In particular the conclusion holds if no vertex
of degree at least four lies on a triangle or on a 5-cycle.
Alternatively, it holds if no vertex of degree at least four
is on a triangle or has neighbors in two distinct vertex-disjoint
triangles. The graph may be disconnected. In a given plane
embedding we can even allow total degree deficit at most two
provided the deficient vertices are on a common face.

This extends the [cubic certificate](../wheel/README.md).
Its new finite check is [check.cpp](check.cpp) with a separate
[table](rules.h). We use integer transfers throughout.

## Reducing the configurations

Suppose the conclusion fails. Apply the [irregular reduction](../irregular/README.md)
with $P=\{4,8,16,32,64\}$. Use its plane graph $Q$, deleted
vertex $v$, and expansion $F$. Every triangle of $Q$ contains
exactly one high vertex (degree at least four), since the high
vertices are independent and since an all-cubic triangle
contradicts primitivity. It avoids $v$ whose neighbors are
cubic. Its only surviving triples of orders are
$(1,1,1),(1,3,3),(1,7,7)$ by the tetrahedral calculation.
The first two realize precisely the configurations excluded
above, with a high vertex of $Q$ still high in the original
graph. Thus every such triangle uses two pieces of order seven.

Use the [wheel geometry and detours](../irregular/NINE.md).
We summarize the facts needed here for the sphere dual $D$.

* The three vertices of the face at $v$ form the boundary $B$.
  They have degree at least four since no primal triangle
  contains $v$. All remaining vertices are interior.
* A gap at a dual vertex is an incident face of length at least
  four. There are no consecutive gaps since high primal sites
  are independent. Each gap has the singleton interval. Two
  successive neighbors on the rim of a wheel are adjacent
  exactly when there is no gap between them.
* The interior vertices of degree three have only neighbors
  of degree at least seven or boundary neighbors. At such a
  vertex $y$ there is one gap, and the other two faces have
  order-seven type. At its opposite neighbor $f$ the two
  sites of order seven on the primal face can be traversed
  directly or via the high site for a combined interval
  $[6,15]$. At each side neighbor $g,h$ the high site and
  one order-seven site can also use the other for a combined
  interval $[4,15]$. Apply these tests at interior neighbors
  only. The detours are simple.
* Around an interior center of degree four through six all
  cut tests below give **one simple cycle** avoiding $v$.
  This uses the mixed cut restriction to exclude cofacial
  nonconsecutive neighbors. The two shores are connected.
  In the sum of incident intervals over the patch, subtract
  both face intervals of each induced edge, coordinate by
  coordinate. This counts each site on the cycle exactly
  once. There is no rim subtraction across a gap.
* At an interior donor of degree $d$ with $b$ gaps the number $a$
  of special triangular angles defined below satisfies
  $5a\le3(d+b)$. This uses the same cut argument on runs
  of three and four special neighbors.

These facts use the hypothesis on triangles of $Q$ only.
In particular they do not require the high sites to avoid
other short cycles.

## Paying at nontriangular faces

Use type **indices** $0,1,2,3$ in order of piece order
$1,3,7,15$. The four common intervals are
$[1,1],[2,3],[4,7],[6,15]$. Use [the previous label
numbering](../wheel/README.md#labels-and-charges). A vertex
records its four counts of incident types. At interior degrees
four through thirteen, keep only the labels whose sums avoid
$P$, in order by degree then lexicographically. Use wildcard
label 290 at interior degrees at least fourteen and at the
boundary, skipping tests with wildcards in the chosen patch.
Call interior vertices of degrees four through six small.
Donors are interior vertices of degree at least seven and
the boundary. Interior vertices of degree three are considered
separately.

Give every interior vertex charge $d-6$ and each nontriangular
face of length $k$ a budget $2(k-3)$. By Euler the total is
$$
                        -\sum_{x\in B}(d_x-2).
$$
At each triangular angle of an interior donor with counts $n_i$
and type $u$ allocate
$$
  A(u,e)=\frac{d-6}{d}
       +\sigma_u-\frac{\sum_i n_i\sigma_i}{d}
       +(5e-3)\tau .
$$
Here $e=1$ if both other vertices of the triangular face have
label $(4,1,0,0)$, and zero otherwise. At a gap use $A(0,0)$.
The modifiers $\sigma_i,\tau$ are the shifts and extra of
the table divided by 348107760. Omitted entries are zero.
All allocations are nonnegative and $0\le\tau\le1/30$.
A wildcard instead allocates $4/7$ at every angle.

Divide a triangular angle's allocation equally among the
other corners which are small or interior of degree three.
At a gap allow each of the two adjacent vertices along
the face boundary half this allocation if small or interior
of degree three. Leave all unused shares unspent. At the
boundary the triangle on $B$ needs no allocation. Thus the
external supply is at most
$$
                    \frac47\sum_{x\in B}(d_x-1)
                      < \sum_{x\in B}(d_x-2).
$$
An interior wildcard has enough initial charge since $d\ge14$.
At any other interior donor the shifts cancel, and the
special-angle bound implies a possible excess of at most
$3b\tau$ over its initial charge.

Each nontriangular face can reserve $1/2$ at each corner
since $k/2\le2(k-3)$. Use this half unit as follows.

* A small or degree-three corner keeps it.
* A donor uses at most $3\tau\le1/10$ to cover its own
  possible excess, with $\tau=0$ at a wildcard. Pay $1/5$
  to each adjacent small vertex along the face. To an
  adjacent interior degree-three vertex pay $1/4$ instead.
  This last case requires $\tau=0$, checked below.

Finally exchange payments on small-small edges using the
signed table. A flank on a triangular side is four times
the label of its third vertex plus the face type index.
A gap flank is 1164. Each rule specifies the two endpoint
labels in increasing order and the two flanks in increasing
order allowing equality. Add the listed gain to the lower
label and subtract it at the upper, in the same units as
the modifiers. Equal labels and omitted rules transfer
zero. The gap code gives the same flank at either end.

## Checking every recipient

At a degree-three vertex $y$ the installer tests the
neighbor labels by replacing the contribution of the two
specified sites by the detour interval, leaving the others
at their common intervals. In the nonwildcard cases 55
labels remain at $f$ and 13 at either side. For $f$ each
order-seven angle gives at least $1/4$. At each side the
order-seven angle and the gap have allocation at least
$1/2$ each, with $\tau=0$. The wildcard satisfies all
these lower bounds. Thus $y$ receives at least
$$
        2(1/4)+2(1/2+1/4+1/4)+1/2=3 .
$$
The triangular allocations go entirely to $y$ since the
other neighbors are donors. Each side's first quarter
comes from half its gap allocation and its second from
its corner budget. The last half is $y$'s own corner
budget. Thus degree three is covered.

At a small center, [the verifier](check.cpp) enumerates
all cyclic type words with a given label up to rotation,
then **all** subsets of zero positions as gaps with no
consecutive pair, including across the wrap. No further
rotation restriction is applied. All neighbors are small
or donors. The recursion tries all neighbor labels allowed
by the spoke cut and their known incident type counts.
At each existing rim edge it tries all four exterior
types. At a gap it uses a single unused placeholder.
Exterior types on different edges are allowed to vary
independently. Checks involve only distinct known faces
at each neighbor, omitting the nonexistent exterior face
at a gap. The [geometric argument](../irregular/NINE.md#which-patches-give-simple-cycles)
justifies these multiplicities.

The tests are the center with a single neighbor, the center
with two nonconsecutive neighbors, and the center with any
nonempty cyclic run up to the full rim. A proper run is also
tested without the center if no internal gap disconnects
it. Runs not wrapping around index zero are tested as soon
as complete. The final step tests the full wheel and all
remaining runs. A forbidden interval at any stage cannot be
repaired by later assignments.

Stop a branch if even the current lower bound on the final
balance is nonnegative. To compute it, include the center's
own half per gap. With a missing flank use the minimum of
zero and all possible small edge transfers for that label
pair. At donor angles with unknown third corners, omit
special bonuses and use just half the allocation. At a gap
incident with a donor include the half allocation and the
$1/5$ corner payment. For unassigned slots take the minimum
over candidate labels with both flanks unknown. Sum these
minima in `later`. These bounds are independent of the
exterior types. With all labels assigned the balance is
exact. Reaching a legal negative completion throws an error.

All small centers pass. Every transfer was within its
budget. Even with the boundary supply the total was
strictly negative. This contradiction proves the theorem.

## Reproduction

Run at the repository root.

```sh
g++ -std=c++17 -O3 -Wall -Wextra -pedantic research/boundary046/gaps/check.cpp -o /tmp/gaps046
/tmp/gaps046
```

The [table](rules.h) was found by numerical optimization.
The verifier uses signed 64-bit arithmetic for balances and
allocations, checks divisibility before splitting and uses
no solver. Each listed amount has magnitude below one
unit of charge in the scaled representation, the degrees
in the table are at most 14 and the wheel has at most six
positions, so all intermediate charged amounts are below
$10^{13}$ in absolute value. The interval sums and indices
fit in ordinary integers. The replay counts are recorded
in [counts.txt](counts.txt).
