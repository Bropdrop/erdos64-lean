# Simultaneous two-step projections

Local checkpoint 004 on `research/ozzy-unrestricted-001`, based on
`961e597cb75ae1d762dbb2788ec79bf07c261990`. The statements below are
necessary conditions and finite tests. The unrestricted conjecture remains open.

## Choice of direction

I would try to force a **simple cycle by joining two paths from different
two-step projections**. The appeal is that the projection argument uses
the whole graph, applies at arbitrary degree and preserves the target
lengths exactly under a clean lift. When a lift collides, long simple
sections can still join sections of another lift. Which sections are
forced together is the central question.

* Packet [048](../boundary048/shift/README.md) gives actual cycles of length
  $P+2r$ under simultaneous deletions. The [terminal result](TERMINAL.md)
  narrows the single-vertex alternatives but does not cancel the shift.
  Packets 049–057 develop restrictions at cuts, turns and links. Their
  hypotheses do not supply a global arrangement of those pieces.
* The [theta-subset argument](https://github.com/Bropdrop/erdos64-lean/tree/d35eefd1cf37673088d00debc54e62b8c2d9af19/research/corridor_subset_obstructions)
  bounds what one cycle covers. A contradiction needs control of all the
  available cycles. The [203](https://github.com/Bropdrop/erdos64-lean/tree/e1eb06b5f3aaa70a7522f0934ca13e74a3908743/research/unequal_protected_balls_203)
  and [440](https://github.com/Bropdrop/erdos64-lean/tree/c5254624bd79e2bc317d13718c7825abfb000862/research/unequal_seventh_layer_440)
  bounds require the specific 46-vertex fragment of packet 067. The latter
  also assumes cubicity. [Mixed-degree examples](https://github.com/Bropdrop/erdos64-lean/blob/165ef1f1e3543958fa788124c3afb914328c7195/research/global_gap_20261215/GLOBAL_REDUCTION.md)
  show why ordinary subgraph minimality and any finite girth threshold alone
  cannot force a cubic subgraph or the needed large cubic shore.
* [Packet 024](../boundary024/minima/README.md) uses a minimal binary support
  in a cubic one-deficit minimum of girth at least five. [Packet 025](../boundary025/projection/README.md)
  analyzes repeated paths under a relative girth condition. Here we keep
  the projections simultaneously, including nonminimal supports, different
  pairings and different dyadic scales. The counting argument uses the
  local codes of [packet 012](../boundary012/parity/PACKING.md).

## What is forced in the minimum

Write $D(G)=\sum_v(3-d_G(v))_+$ and call $2^k$ with $k\ge2$ dyadic.
Assume there is a nonempty finite simple graph with $D\le2$ and no
simple dyadic cycle. Minimize its order $n$, then its number of edges,
and call it $H$. Any counterexample of minimum degree three would give
such a minimum. This auxiliary minimum asks a stronger question.
[Packets 007](../boundary007/rooted/README.md) and
[012](../boundary012/parity/MINIMUM.md) give $n\ge9$, two degree-two
terminals and all other degrees at least three.

A projection consists of a nonempty branch set $S\subseteq V(H)$ and
a simple graph $Q$ on it with $D(Q)\le2$. Each edge $xy$ has a label $z$
adjacent to both $x$ and $y$ in $H$. Distinct edges have distinct labels.
Labels can belong to $S$. Write the two directed incidences as $(z,x)$
and $(z,y)$, directed **from the middle to the branch** irrespective of
the path direction. Since

$$
  3|S|-2\ \le\ 2|E(Q)|\ \le\ 2n,
  \qquad |S|\le\lfloor(2n+2)/3\rfloor<n,
$$

every such $Q$ has a simple dyadic cycle by minimum order. Expand any
one of length $P$ to the cyclic word $x_0,z_0,x_1,z_1,\ldots,x_{P-1},z_{P-1}$.
The branches are distinct and the labels are distinct. The word is simple
in the bipartite double cover. In $H$ it must have a **collision**
$x_i=z_j$, or it gives a simple cycle of length $2P$. This applies to
every dyadic cycle of every projection.

Moreover, no two simple contiguous sections of these words can have
the same two distinct endpoints, meet only at those endpoints, and have
lengths summing to a dyadic number. Reversing one path closes a simple
dyadic cycle. Allow cyclic wraparound, either orientation, sections
of one word, and sections from different projections. The two original
cycle lengths need not agree. Call such a joining a **splice**.

## Directed incidences required to meet the words

Choose at least one expanded dyadic word for **each** labelled projection.
Let $T$ be any set of directed incidences meeting every chosen word and
$t=|T|$. Write $r_z$ for the number of surviving incidences out of $z$
after deleting $T$, and $h$ for the number of vertices of degree at least
four in $H$.

**Theorem.** At arbitrary degree,

$$
 \sum_z \min(2,(3-r_z)_+)\ \ge\ 4,\qquad 2^{t+2+h}\ \ge\ n+3.
$$

If $H$ is subcubic then $2^{t+2}\ge n+3+t$. Only the outgoing loss
inequality is asserted. Swapping the two parts reverses incidences
and need not preserve a given choice of words.

**Proof of the first bound.** Use a row copy and a column copy of each
vertex, with surviving incidences as edges. Four-cycles are impossible.
All four underlying vertices would be distinct since each row touches
both columns and there are no loops. Any doubled graph with branches on
the column side and deficit at most two would give a projection missing
$T$ altogether, contrary to our choice of $T$.

Trim each row to at most three edges and drop empty rows. With $v$
remaining rows, all $n$ columns and $m$ edges,

$$
 m-v=\sum_z(\min(3,r_z)-1)_+=2n-\sum_z\min(2,(3-r_z)_+).
$$

If the loss were at most three, then $m\ge 2n+v-3$. At most $3n$
column pairs have a common row, and $\binom n2>3n$. The second
[orientation test](../boundary012/parity/TWO_DEFICITS.md#the-orientation-test)
now gives a square or a doubled graph in this very orientation, a
contradiction. In particular arbitrary trimming to three at all high
rows, followed by the loss of any one more incidence, still leaves an
entire projection.

**Proof of the exponential bound.** Apply the tuple construction of
[packet 012, inequality (3)](../boundary012/parity/PACKING.md#higher-degrees)
to the **full** incidence graph with $m_0$ edges. We use its equal-image
pairs, without assuming the original map is injective. For clarity, put

$$
 r(d)=\lceil\log_2(d+1)\rceil,\quad \eta(d)=2^{r(d)}-1-d,\quad
 a(3)=4,\quad a(d)=d\ (d\ne3).
$$

At each column take the kernel of a binary matrix whose $d$ columns are
distinct nonzero $r(d)$-vectors including a basis. Its $2^{d-r(d)}$
members have minimum distance at least three. As extra choices use the
$\eta(d)$ cosets whose syndromes are nonzero and absent from the matrix
columns. Each extra choice has distance at least two from each ordinary
choice. At cubic rows take the four even vectors and allow the four odd
ones as extras. At every other row take the unit vectors and allow zero
and all weight-two vectors as extras. The ratio of extra to ordinary
row choices is $\rho(3)=1$ and $\rho(d)=(1+\binom d2)/d$ otherwise.

A tuple uses at most one extra choice across all vertices on both sides.
Its image is the bitwise XOR of the row and column choices on all
incidences. Two distinct tuples in the same fibre differ on a nonempty
set of incidences, identical on the two sides. Any such pair supplies
a projection using only those differences.

* At ordinary columns the difference degree is zero or at least three.
  At ordinary rows it is zero or two. If the exceptions occur at
  distinct places, each active exceptional column has degree at least
  two, and an exceptional row has degree at most three. Remove one
  incidence at each odd row. These removals and exceptional columns
  cost at most two units together, so every active column survives.
* Two extras at one column allow positive degree as low as one there,
  with all rows already even of degree at most two. Two extras at one
  row allow degree up to four there. Delete at most two incidences at
  that row to leave zero or two. All active columns then survive.

Pair the selected columns in each remaining active row. Different
rows cannot repeat a pair by square exclusion. The chosen word of the
resulting projection uses a member of $T$, so the two tuples also
differ on a column bit in $T$. Thus recording those $t$ bits in addition
to the image makes the map injective. Equivalently, every fibre is a
family in which **every pair** gives a projection, and $T$ separates
all members of that family. Counting tuples and dividing by $2^{m_0}$
gives the more precise bound

$$
 2^t\ \ge\
 \left(1+\sum_z\big(\rho(d_z)+\eta(d_z)\big)\right)
 \prod_z\frac{a(d_z)}{2^{r(d_z)}}.
$$

Here $\rho\ge1$, each terminal contributes $\eta(2)=1$, and each
terminal costs a factor $1/2$ in the product. Cubic factors are one
and all higher factors are at least $1/2$. This proves the claim.
This argument only needs one orientation and does not double-count
a reversed word.

In particular, taking one directed incidence from each distinct chosen
word bounds the number of distinct words from below by the same bound
on $t$. The chosen incidence can always be taken at a collision.

**Subcubic sharpening.** Now work after deleting $T$, keeping all $n$
rows and columns. Let $a,b,c,d$ count columns of residual degree
$3,2,1,0$. Select some full columns and some degree-two columns. The
set of odd rows is their binary sum. If the number of chosen degree-two
columns plus the number of odd rows is at most two, any nonempty such
selection gives a projection by dropping one incidence at each odd row.
This is impossible. Consequently the sum of any subset of full columns
with either zero, a single degree-two column, or a unit row vector
uniquely identifies the choices. Equality would give a forbidden
nonempty selection by taking the symmetric difference, unless the
column choices and then the row toggles agree. Hence

$$
 2^a(1+n+b)\le2^n,\qquad k=2+t=b+2c+3d,\qquad n-a=b+c+d.
$$

Raising $2^{n-a}$ to $2^k$ takes $c+2d$ doublings, each increasing
the value by at least two. Thus $2^k\ge 1+n+b+2c+4d\ge1+n+k$.

## An exact family in the subcubic case

Let $A$ be the binary adjacency matrix and let $\sigma(S)$ consist of
$A1_S$ together with the two terminal membership bits. For a nonempty $S$,

$$
  S\text{ supports a projection}\quad\Longleftrightarrow\quad
  |\sigma(S)|\le2.
$$

Indeed each terminal in $S$ costs one unit initially. Each omitted
incidence costs one more, and at least one omission is necessary at
each odd row. Pairing two whenever possible attains equality, since no
row has more than three selected columns and no two rows can repeat a
pair. All choices of the omitted incidence work. If two units remain,
one may also omit a whole pair.

**Difference family.** For each vector $y$ take the whole fibre

$$
 \mathcal F_y=\{S:|\sigma(S)+y|\le1\}.
$$

Every $S$ belongs to $n+3$ fibres counted with their centres. There are
$2^{n+2}$ centres, so some fibre has size at least $\lceil(n+3)/4\rceil$.
Every two distinct members $U,V$ give an admissible support $U\triangle V$,
by linearity and the triangle inequality. For three distinct members the
resulting three supports have empty triple intersection. In particular,
one fixed word cannot witness all three projections, since it needs at
least one branch. More generally, each fixed word occurs on a bipartite
set of pairs, split by membership of any one of its branches. Selecting a
word on every pair requires at least $\lceil\log_2|\mathcal F_y|\rceil$
different words, since their corresponding bits must distinguish all
members.

With $D=0$ and all vertices cubic omit the terminal bits, giving the
bound $n+1$. Translation by a member of a nonempty fibre puts zero in it
without changing the set of pairwise differences. Its new centre has
weight zero or one. Thus all fibres can be tested up to translation by
checking just those centres.

**Disjoint repeated edges.** In the subcubic minimum every expanded
word has an edge used in both incidence directions. At a collision the
two neighbours of the branch occurrence and the two neighbours of the
middle occurrence must overlap, since there are at most three neighbours.
The repeated edge has **both** endpoints in the branch set of the word.

Fix a largest fibre and choose one projection and one word for each
pair of members. Fix one such repeated edge per distinct chosen word.
In the graph of these representative edges take any maximal matching
of size $m$. Its endpoints $B$ cover every representative edge, so for
each pair $U,V$ some member of $B$ lies in $U\triangle V$. Restriction
to the bits in $B$ distinguishes all members of the fibre. Hence

$$
    n+3 \le 4|\mathcal F_y| \le 4\cdot 2^{2m}.
$$

Thus at least $\lceil\log_2((n+3)/4)/2\rceil$ vertex-disjoint edges
are repeated in distinct chosen words. This conclusion allows other
parts of those words to overlap. A degree-four collision could use
four different neighbours, which is why this matching argument is
restricted to the subcubic case.

## Finite tests and negative controls

[Packet 004](../boundary004/base_certificates.json) supplies four labelled
cubic graphs of order 24. Check each graph and each of its 36 single-edge
deletions, 148 labelled cases in total. None contains a square or an
eight-cycle. All contain actual 16-cycles. A deletion gives deficit two,
but its two terminals need not have all the properties of the minimum.

On the four original graphs, enumerate every nonempty support by solving
$Ax=y$ for every vector of weight at most two, including all kernel shifts.
Enumerate every legal pairing, including a possible skipped pair. A
projection survives a deletion exactly when neither direction of the
deleted edge was used. Conversely every projection of the deletion occurs
on the original graph. List all dyadic cycles, identifying rotations and
reversals that preserve branch and label roles.

A **blocked projection** has at least one dyadic cycle and all its dyadic
cycles collide. A **clean lift** comes from one expanded word with no
collision. The first three numeric columns below count labelled projections
on the intact base only. The remaining columns count cases out of 37 per
base. “Within” asks for a splice using only words of one blocked projection,
allowing a word to be used twice. “Cross” asks for a splice from two
different blocked projections.

| Base | Projections | Some clean | Only clean | Within | Cross | q=0 | q=1 | q=2 | q=3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 606 | 288 | 0 | 37 | 37 | 0 | 28 | 9 | 0 |
| 1 | 663 | 543 | 9 | 37 | 37 | 25 | 0 | 12 | 0 |
| 2 | 615 | 389 | 13 | 35 | 37 | 33 | 0 | 0 | 4 |
| 3 | 684 | 279 | 21 | 31 | 37 | 37 | 0 | 0 | 0 |
| Total | 2568 | 1499 | 43 | 140 | 148 | 95 | 28 | 21 | 4 |

Every case has both a clean lift and a blocked projection. All 148 also
have three distinct supports $S,T,S\triangle T$, each realized by some
blocked projection, where two of those projections give a splice. Eight
cases need different projections under the blocked-only restriction.

**One splice.** On base 3 with edge $(0,7)$ removed, two blocked
projections have the following cyclic words, starting at a branch.

    3 18 10 3 17 9 20 10
    4 19 8 1 16 7 14 22 12 5 20 10 18 3 10 18

Their sections from 18 to 20 are

    18 10 3 17 9 20
    18 4 19 8 1 16 7 14 22 12 5 20

The second section wraps around. The lengths are five and eleven, and
the interiors are disjoint. The two words have different lengths.

**What one witness loses.** For each projection retain its list of
colliding words. If any list is empty, record $q=0$ because that
projection guarantees a clean lift. Otherwise ask whether a set of
words with no splice, including no self-splice, meets each list in at
least the smaller of $q$ and the list size. A word may serve multiple
lists. Record the least positive $q$ making this impossible. On 25
cases one word per projection can hide all splices. On four cases even
two suffice to hide them. The cutoff at three is empirical. The first
implementation missed some sections going from larger to smaller
labels. Including both directions changes the one-witness failures
from 28 to 25. The independent check cuts actual 16-cycles, tests both
orientations, and agrees on the entire matrix of possible splices.

**Why retain whole fibres.** On base 0 delete edge $(0,9)$. Take the
following seven vertex sets, encoded as decimal bitmasks with bit $i$
for vertex $i$.

    0  499146  525570  1019912  10213486  10353740  11001162

These attain the numerical guarantee $\lceil27/4\rceil=7$. Each lies
in the fibre centred at the singleton row 2. Their 21 pair differences
give 41 labelled projections and 81 distinct expanded dyadic words.
None lifts cleanly and no two sections splice, even within one word.
This refutes the inference from just the size bound and pairwise
eligibility on these controls. The full fibre has nine members and
gives both types of certificate.

On all 148 cases, **every largest fibre** gives both a clean lift and
a splice between two different supports in its set of differences.
Here the splice uses colliding words but the projections themselves
may also have clean lifts. The two programs agree on 409, 168, 280 and
412 distinct largest fibres containing zero, summed over the 37 cases
for each base. Counting these 1,269 fibres permits translates if they
are different sets containing zero. This finite result does not establish
a universal statement or a reduction of mixed degrees to cubic ones.

## Reproduction and scope

After setting up Lean as in [the checkpoint README](README.md), run at
the repository root

    python3 scripts/verify_lean.py --fetch-cache
    python3 scripts/verify_comparator.py --target parity
    d=research/ozzy-unrestricted-001
    lake env lean "$d/Projection.lean"
    python3 -I "$d/verify_projection.py"
    python3 -I "$d/audit_projection.py"

[Projection.lean](Projection.lean) is separate from the default build.
`clean_lift` requires separation just on the given cycle, whereas
`Erdos64.parity_lift` requires the branch and label images to be disjoint.
`forced_collision` takes the explicit smaller-order comparison at deficit
two. Neither the ordinary `CounterexampleOrderMinimal` nor the one-deficit
minimum supplies that comparison on its own. `splice` takes two injective
sequences with adjacency, endpoint, intersection and length conditions.
`signature_bound` proves the abstract injection used after deletions,
`difference_family` the family bound for a binary additive map with two
extra coordinates, `trace_bound` the injectivity count with extra
directed bits, and `vertex_bound` the final separation inequality for
any set meeting all pair differences. The tuple-to-graph construction,
the matching argument, graph counting arguments,
and finite enumeration completeness have written proofs. The default
comparator checks three existing parity statements separately.

[verify_projection.py](verify_projection.py) uses binary elimination,
projection DFS, an index by unordered endpoints and lengths, and exact
branching on individual words. [audit_projection.py](audit_projection.py)
compares those results with two half-lists of $2^{12}$ subsets, independent
row choices, simple cycles in the subdivided incidence graph and cuts of
actual host cycles. It checks 330, 315, 207 and 228 undirected 16-cycles
respectively, recomputes each deletion's supports, and branches on a
whole outstanding list quota at once. Both scripts use the standard
library and require Python assertions.

## Remaining proof obligation

A sufficient next target is to prove that for some **full** fibre, the
cycles available across its pair differences give a clean lift or two
simple sections with the stated intersection and length conditions.
In the subcubic case one can start with the largest fibres of $\sigma$.
At arbitrary degree use the incidence tuples and their equal-image
fibres, together with all permissible corrections. A large value of $h$
can make the counting bound weak. Different projections can reuse the
same word, and a set of incidences meeting all of them need not be
small. None of the counting results yet forces the required paths.
