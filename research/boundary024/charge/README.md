# A weighted count of missing turns at girth ten

**Theorem (computer-assisted).** Let $G$ be a finite simple cubic
graph of girth ten on $n$ vertices, with neither a 16-cycle nor
a 32-cycle. Among the $3n$ unordered pairs of incident edges let
$U$ count those on no ten-cycle. Then
$$
                          2861 U \ge 729 n .
$$
In particular $U>n/4$. No bipartiteness, minimality, bound on
the order or prescribed decomposition is required. The result
uses the [four missing turns on each ten-cycle](../density/README.md)
and an integer certificate. The [earlier count](../../boundary023/README.md)
gave $U\ge n/21$.

A **face** is a simple ten-cycle, counted once up to rotation
and reversal. Use the family of **all** faces. A turn's weight
is the number of faces containing it. A missing turn has weight
zero. The issue in summing the local bound is that a single
missing turn can be counted on many faces at its vertex.

## Three facts about multiplicities

We recall the [forced continuation argument](../../boundary022/general/README.md).
The eight-edge complements of a turn on its faces have a fixed
first edge or a fixed last edge. Indeed, two complements differing
at both ends would make a 16-cycle if internally disjoint. At a
shared internal vertex their prefixes and their suffixes each
contain a cycle in the union of the respective pair, requiring
at least twenty edges in total with multiplicity. And if two
complements differ at one end, every complement must agree at the
other. Thus every covered turn extends in at least one direction
to a fixed three-edge path on all its faces.

Two different faces cannot share six consecutive edges. The
remaining two paths would be different and have combined length
eight. The [five-face bound](../../boundary023/README.md#at-most-five-faces-through-a-turn)
gives at most five faces per turn. We need three further details.

* **Five consecutive edges** are shared by at most two faces.
  There are at most two first steps for the complementary path.
* **Four consecutive edges** are shared by at most three faces.
  Otherwise take four complementary paths of length six. The
  first and last steps have two choices each. They must give all
  four combinations by the six-edge exclusion. Their midpoints
  are distinct by uniqueness of paths shorter than five with
  fixed ends. Pair the midpoints according to the first step.
  Each pair is joined by a four-edge path through the first
  neighbor, since two complements cannot share two initial
  steps. The paths for the two pairs are disjoint by girth.
  The last steps give a different pairing with the same
  properties. Interiors of paths for opposite ends are disjoint
  since any meeting gives a walk between the ends of length at
  most four off the original four-edge path, violating girth.
  Likewise no midpoint lies in such an interior. The four paths
  therefore form a simple 16-cycle.
* Suppose **five faces share a three-edge path**. At each end the
  five split into groups of two and three according to the next
  edge. All three turns there are covered and at least six faces
  pass through the vertex. To prove this use the two depth-three
  trees from the [five-face proof](../../boundary023/README.md#at-most-five-faces-through-a-turn).
  Each face has a middle edge between leaves of the two trees,
  with five leaves used on each side. On each side at least
  one pair of leaves are siblings. No middle edge can have
  siblings at both ends, by the simple 16-cycle in that proof.
  Therefore on neither side can there be two sibling pairs, as
  $4+2>5$. Four leaves in one first branch would already give
  two pairs. This proves the split. Siblings on one side use
  opposite first branches on the other side, by the six-edge
  exclusion. The sibling path, the two middle edges and those
  two branches make a ten-cycle of length $2+2+6$. This
  supplies the third turn at the opposite root, on a new face.

## Local states on a face

Orient a face $A$. At a vertex let $a$ be the weight of its
turn on $A$, and $b,c$ those of the turns combining the outside
edge with the incoming and outgoing edges of $A$, respectively.
Record also two bits saying whether all $a$ faces agree on the
continuation across the incoming and outgoing edges, respectively.
At least one bit is set. For $a=1$ both are set, and for $a\ge4$
both cannot be set by the four-edge bound.

At the next vertex write $d,e,f$ for the three weights in the
same order. On their shared edge arrange the face counts by the
two turns at either end, placing the entry containing $A$ first.
The table has the form
$$
                \begin{pmatrix} h & a-h \\ d-h & c-d+h \end{pmatrix},
                  \qquad a+c=d+e,\qquad h\ge1.
$$
All entries are nonnegative. The outgoing bit here is set exactly
when $a=h$, the incoming bit there exactly when $d=h$.

* The $h$ faces share three edges. If $h<a$, the turn here
  branches across the shared edge. It is forced across the
  preceding edge, so these $h$ faces share four edges. The
  symmetric argument applies to $h<d$. With both inequalities
  they share five edges. The bounds on $h$ are therefore three
  for one inequality and two for both.
* If $h<a=5$, the five faces share a three-edge path ending at
  the next vertex. Hence $h\in\{2,3\}$, $e,f>0$ and $d+e+f\ge6$.
  The reverse rule applies when $h<d=5$.

These necessary conditions give [the checker's](check.py) 396
states and 8,295 transitions, counting different values of $h$
separately. Every face gives a closed sequence of ten transitions.
Its count of zeros among the $b,c$ entries is at least four.
An abstract sequence need not be realizable.

## Integer certificate

The first line of [weights.txt](weights.txt) gives the scale
$D=1029960$ and target $T=262440$, with $T/D=729/2861$. A
`turn` entry gives a signed integer $W(a,b,c)$ symmetric in
the last two arguments. Give each face the sum of these scores
over its ten vertices. The checker tests, for every unordered
triple of weights in $[0,5]$, that
$$
      aW(a,b,c)+bW(b,c,a)+cW(c,a,b)\le D k-T,
$$
where $k$ counts zeros and terms with zero coefficient are omitted.
Thus the sum of scores over all faces is at most $DU-Tn$.

To prove the sum is nonnegative, add the following corrections to
individual faces. At each end of every traversed edge use the
weight $a$ of the face turn at that end, the weight $c$ of the
other turn on the edge at that end, and the table entry $h$ of
this face. For the far end these inputs are $d,e,h$. If $a=h$
or $a=2h$ use zero. Otherwise add
$$
 (a-h)\operatorname{sgn}(a-2h)\,L(a,c,\min(h,a-h)),
$$
where $L$ is the `split` table. For a fixed turn and incident
edge, its $a$ faces divide into groups of sizes $h$ and $a-h$.
The corrections sum to zero because the two nonzero totals
have magnitude $h(a-h)|L|$ and opposite signs. This cancellation
is independent at **both** ends, even if the table lookups coincide.
Any smaller part of a split has index supplied in the certificate.

For each possible starting state with $b=0$, minimize the corrected
score of a closed sequence of ten transitions having at least four
missing turns. Such a start is always available by rotation and
reversal. The dynamic program retains the minimum cost at each
step, state and accumulated zero count truncated at four. Taking a
transition adds its source vertex score, its two end corrections
and the number of zeros among the source $b,c$. Future choices
depend only on the retained state and count. After ten steps
require the initial state and count four. Of the 66 possible starts
65 have such a sequence. The least score is zero. This proves
$0\le DU-Tn$.

The integers were found by linear optimization, adding violated
closed sequences as constraints. Their verification needs no
optimizer, floating-point comparisons or assumption of optimality.
Reproduce the two finite steps from the repository root with

~~~sh
python3 research/boundary024/density/check.py
python3 research/boundary024/charge/check.py
~~~
