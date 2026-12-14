# Neighbors forced at small marked faces

Use the [normalized plane core](../plane/README.md) and its simple
dual. An interior dual vertex represents a primal face avoiding the
root. Call an interior vertex of degree at most six small. The
primal core has no triangles, so these degrees are four through six.

**Theorem.** Every small vertex has a neighbor that is not small
unless its label is one of
$$
  01111:0,\quad 00011:2,\quad 00001:0,\quad 00001:1,\quad
  00000:0,\quad 000111:0.
$$
In particular every interior square and every interior hexagon of
singletons has at least one boundary neighbor or a neighbor of degree
at least seven. Digits $0,1,2,3$ denote orders $1,3,7,15$ respectively,
including hubs as singletons. A label lists the digits in sorted
order followed by the number of marked edges. Here are more precise
lower bounds on the number of neighbors that are not small, certified
by [small.cpp](small.cpp).

| Lower bound | Labels |
| --- | --- |
| 6 | `112222:3` |
| 5 | `12222:0` `11111:0` `012222:1` |
| 3 | `1112:1` `0112:0` `12222:1` `02222:0` `01112:2` `00112:1` `111222:0` `111222:1` `111111:3` `012222:2` `011111:1` `002222:0` `002222:1` `001112:3` |
| 2 | `0022:1` `00112:0` `00022:2` `00012:0` `011222:0` `011111:2` `001111:0` `000112:2` `000022:3` `000012:0` `000012:1` `000002:0` |
| 1 | `0011:1` `0001:0` `11111:1` `001111:1` `000112:1` `000001:1` `000000:0` |

The six exceptions receive the trivial bound zero. We make no
assertion that any of the labels is realizable in a counterexample.

## Patches that give simple cycles

Take the wheel at a small dual vertex $s$. Every dual triangle
is facial by the three-edge cut property. The neighbors therefore
induce a rim with an edge missing at each gap, a nontriangular
angle at $s$. Gaps cannot be consecutive since hubs are independent.
A gap face contains only its two corresponding rim vertices and
$s$ on this wheel, since its boundary is induced. No two
nonconsecutive rim vertices can share a nontriangular face.
Indeed closing their two spokes through that face gives the
[mixed separation](README.md#three-faces-and-two-denials).
Here both sides contain at least two vertices of the primal face
of $s$, so the deficit bound of three on a proper nonsingleton
off the root contradicts (2) of the normalization outright.
By face intersection a nontriangular face away from $s$ can thus
meet the rim only at a single vertex or an existing rim edge, if at all.

Use any of these sets of **small** vertices.

* The center with any subset of the rim, possibly empty.
* A nonempty proper run on the rim, without a gap between successive
  terms of the run and omitting the center.

Each set has a cut giving a single simple primal cycle avoiding the
root. The [wheel cut proof](../../boundary046/irregular/NINE.md#which-patches-give-simple-cycles)
applies also to the arbitrary subset here. Indeed if the center is
included, fill each selected triangle at the center. This gives
one disk or a union of fans and spokes meeting only at $s$.
Without the center the patch is a path. Neither separates the sphere.
Surviving vertices on each face are connected along its boundary
when present, since a gap face cannot lose just its two rim vertices
in the allowed proper runs. Thus a curve in the complement of the
patch can be routed in the graph along surviving face boundaries,
making the other shore connected as well. The cut is nonempty
since the root gives unselected boundary vertices. It is minimal
by connectivity of both shores, so the crossed primal edges form
one simple cycle by face parity and Jordan separation.

## Accounting for marks

For a selected vertex $f$ write $c_i$ for its count of digit $i$
and $k$ for its mark count. Start with its facial interval
$$
 T_f=\sum_i c_i P_i-(k,k),\qquad
 (P_0,P_1,P_2,P_3)=((1,1),(2,3),(4,7),(6,15)).
$$
Sum over selected vertices and subtract, at each edge internal
to the selection with incident face digits $i,j$ and mark bit $m$,
$$
                    P_i+P_j-(2m,m).
$$
Write the resulting endpoints as $l,h$. In the unmarked part each
primal vertex on the boundary is counted once and all others zero.
Indeed selected corners at a dual face are empty, the whole face or
a single proper interval, and we subtract one occurrence per selected
boundary edge of that face. The mark contribution at an internal edge
cancels on the lower side and charges one loss on the upper side.
This pays for all internal denials by the
[internal edge bound](../plane/ADJACENT.md#what-can-be-reserved-on-a-larger-patch).
The formula gives the full guaranteed interval $[l,h]$ for singletons
and adjacent pairs by the facial and pair tests.

For larger selections put
$$
      Q_f=c_1+c_2+c_3-\max(0,k-2c_2-2c_3).
$$
An exterior request requires a visited nonsingleton site with a mark
on an edge incident to **no** selected face. Every such site lies
on some selected face. On face $f$, at most $2(c_2+c_3)$ marked
edges can touch sites of order seven or fifteen. All other marks
require distinct order-three sites because each has only one
possible mark. Those sites cannot make exterior requests.
Consequently at most $Q_f$ sites of $f$ can make such requests.
Each makes at most one, so summing is safe even with repeated sites.
The [lift rule](../plane/README.md#counting-the-actual-lifts)
guarantees every length in
$$
                    [l,\max(l,h-\sum_f Q_f)] .
$$
In particular $l$ remains attainable even with an overestimate of
losses. Any tested interval meeting $4,8,16,32,64$ rejects a patch.

## Enumeration and replay

Generate all degree-four through degree-six labels with
$0\le k\le\min(d,c_1+2c_2+2c_3)$ passing the facial interval test.
The upper bound holds because every mark touches a nonsingleton.
There are 43 labels. At a center with proposed positive bound $r$
try all cases with at most $r-1$ neighbors of unknown label, covering
every possible violation.

* `U[i]` denotes the digit at the center angle from neighbor $i$ to
  $i+1$ cyclically. Enumerate permutations of the center multiset,
  starting at a least cyclic rotation. Enumerate all spoke mark
  masks with the given total and all gap masks. A gap requires
  digit zero. All marked edges need a nonzero endpoint digit and
  at most one mark is allowed at any center corner of digit one.
* `W[i]` is either unknown or one of the 43 labels compatible with
  the spoke endpoints, spoke mark and pair test. For each existing
  rim edge $i,i+1$ try all digits `V[i]` on its other face and both
  mark bits. A boundary vertex may be unknown, and any appearance
  of the primal root can be coded by zero with incident edges
  unmarked. At each known neighbor check that the known digit and
  mark counts fit. The two spoke endpoints and the additional
  endpoints at the existing incident rim edges are distinct, as
  they occupy successive positions on a simple primal face of
  length at least four.
* Test the patches as soon as their required data are known.
  Patches using an unknown vertex are skipped. For a proper subset
  of $n$ rim vertices, $n-1$ induced rim edges is equivalent to
  a connected run, since the induced graph is a forest of paths.
  The final step assigns the wrapping edge, or its gap, before
  testing sets containing both the first and last neighbors.

Unknown labels are unrestricted, so forgetting them cannot omit a
violating configuration. The finite rejection tree is regenerated
by the following commands from the repository root.

~~~text
g++ -std=c++17 -O3 research/boundary047/angles/small.cpp -o /tmp/eg47-small
/tmp/eg47-small
~~~

The checker prints all labels and bounds, then the summary `checked 43 labels, 606846 nodes`. Nodes count calls of `extend`.
The final three lines check the [distance bound](DISTANCE.md).
The complete output is in [counts.txt](counts.txt).
