# A local criterion for short cycles in K₄ covers

## Result

Normalize a nonempty reversible K₄ cover on the star at 0. Write
$p,q,r$ for the resulting permutations on 12, 13, 23, respectively.
Composition is right to left. Suppose
$p^2=q^2=r^2=1$.
If $t=rqp$ **has even one orbit of size two**, or if $t=1$,
the cover contains a simple cycle of length 4, 8 or 16. In particular this
holds if $t^2=1$. The condition on a single orbit allows nonsolvable
monodromy, as the examples below show. No connectedness assumption is needed.

The [Lean proof](../../../Erdos64/InvolutionCover.lean) gives the local
criterion as `Erdos64.StarHexagon.shortCycle`. It applies this criterion
to normalized covers in `Erdos64.K4Cover.exists_short_cycle_of_twoCycle`
and `Erdos64.K4Cover.exists_short_cycle_of_involutions`. The identity
case is `Erdos64.StarEmbedding.identityProduct`. All use Mathlib simple
cycles. The group interpretation below is a mathematical deduction, and
the two examples use a separate Python check.

The labels here are triangular transports. If the input uses maps
$\sigma_{ij}$, set $s_0=1$, $s_i=\sigma_{0i}$ for $i\ne0$, and
use $s_j^{-1}\sigma_{ij}s_i$ on each oriented edge. Sending a displayed
vertex $(i,x)$ to $(i,s_i x)$ preserves adjacency by this formula and
is injective. In particular the cycles below are in the original graph.

## Proof by a six-step sheet sequence

If $t=1$, then $qp=r^{-1}=r$ has square one. This is the square
transport along 02130, because $p^{-1}=p$. Any fixed point gives a
simple C4, and a two-point orbit gives a simple C8 by going around twice.
Indeed the visits to each color are images of the two distinct starts
under the same bijection. This square argument applies to any base square.

Otherwise start at a point moved and then returned by $t$. Write the
six sheet transitions, **without** colors for the moment, as

```text
a --p--> b --q--> c --r--> d --p--> e --q--> f --r--> a .
```

Opposite entries are distinct. We have $a\ne d$, and applying $p$
then $q$ gives $b\ne e$ and $c\ne f$. Each transition can be
used from either sheet in either orientation of the corresponding
non-star edge because the labels square to one. In fact only these six
local pairs need this property. The proof uses no other sheet transitions.

Shifting the sequence by one step replaces the labels by $q,r,p$.
Relabeling the new colors 1, 2, 3 as the old 3, 1, 2 effects that change.
Thus we may rotate the displayed sequence when checking coincidences.

1. If two entries at distance two agree, take $a=c$. Then
   $(0,a),(2,a),(1,b),(3,a)$ form a C4, including the edge back to
   the first vertex. The colors are distinct.
2. Call a step stationary if its endpoints agree. Adjacent stationary
   steps give case 1. For two stationary steps at distance two, rotate
   to $a=b$ and $c=d$. The following is a C8.

   ```text
   (0,a) (2,a) (1,a) (3,d) (2,d) (0,d) (1,d) (3,a)
   ```

   Here $p$ fixes $a$, $r$ fixes $d$, and $q$ interchanges
   $a,d$. The closing star edge is present. Each color sees exactly
   the distinct sheets $a,d$.
3. For opposite stationary steps take $a=b$ and $d=e$. Now use

   ```text
   (0,a) (1,a) (3,c) (2,d) (0,d) (1,d) (3,f) (2,a)
   ```

   The successive non-star steps are $q,r,q,r$, and the final edge
   is a star edge. Distinctness at color 3 uses $c\ne f$, and
   distinctness at each other color uses $a\ne d$.
4. Otherwise there is at most one stationary step. Rotate it, if present,
   to the last position. The following is a C16.

   ```text
   (0,a) (1,a) (2,b) (0,b) (1,b) (3,c) (0,c) (2,c)
   (3,d) (0,d) (1,d) (2,e) (0,e) (1,e) (3,f) (2,a)
   ```

   The non-star steps follow the displayed six transitions, the last
   in orientation 32. The closing edge is 20. The sheet lists at colors
   0, 1, 2, 3 are respectively $abcde$, $abde$, $bcea$, $cdf$.
   These have no repetitions. Equalities at distances two and three have already
   been excluded, and the only possible equal adjacent pair $f=a$
   never appears together in a list.

Every table omits the repeated final vertex. This proves the result even
inside any graph with such an injectively embedded star and the specified
six local pairs.

## Generalized dihedral monodromy

Suppose the generated monodromy group $M$ is abelian or has an abelian
subgroup $A$ of index two such that every element outside $A$ has
square one. The latter includes every generalized dihedral group
$A \rtimes C_2$ with inversion action. The argument works for any
permutation action, including several orbits and nontrivial stabilizers.

* The abelian theorem handles abelian $M$. If $p,q,r\in A$, they
  generate an abelian group, so that theorem again applies.
* If both cosets occur among $p,q,r$, one of the square transports
  $rp, r^{-1}q, qp^{-1}$ lies outside $A$. This follows by taking
  their images modulo the index-two subgroup. Its square is one, so a
  C4 or C8 follows by the square argument.
* If all three lie outside $A$, then $p,q,r,rqp$ all have square
  one. The six-step proof applies.

Conversely, if $p,q,r,rqp$ all square to one, let $u=qp,v=rp$.
Then $pup=u^{-1},pvp=v^{-1}$ and $rqp=v u^{-1}p$.
Thus $(rqp)^2=v u^{-1} v^{-1} u=1$ implies that $u,v$ commute.
Their subgroup is abelian and $p$ acts on it by inversion. The generated
group is therefore abelian or generalized dihedral. Allowing a single
two-point orbit of $rqp$ instead of this global identity is a genuine
extension.

As with any simple cycle in the induced K₄ cover, the existing uniform
subdivision transfer expands these lengths to 16, 32, 64 when all paths
have length four and the recorded disjointness conditions hold. No
claim is made that arbitrary cubic graphs admit this representation.

## Two connected 13-sheet examples outside the affine class

Use sheets in the integers modulo 13, identity star edges,
$p(x)=-x$, and $q(x)=1-x$. The translation $s=qp$ is a 13-cycle.
Every sheet at color 0 is reachable by lifting the base square 02130
repeatedly, and the star reaches all other colors. Each example is thus
connected. In the two rows the images of 0 through 12 under $r$ are

```text
A   3  8  7  0  4 11 10  2  1 12  6  5  9
S   3  8  9  0  7  6  5  4  1  2 10 11 12
```

* **A** has monodromy the full alternating group. All three generators
  are even. Here $t$ has cycles $(0~8~12~3~4~11~9~6~2)(1~7)(5~10)$.
  Put $D=t^9$. The square of $D(s^2 D s^{-2})$ is the 3-cycle
  $(1~12~7)$. Conjugating by $rp$ sends its support to
  $\{8,9,10\}$. Translation and inversion give both orientations of
  every consecutive 3-cycle. These generate the alternating group since
  an even permutation is a product of pairs of adjacent transpositions,
  and each pair $s_i s_j$, with $s_i=(i~i+1)$ and $i<j$, telescopes
  as $(s_i s_{i+1})(s_{i+1}s_{i+2})\cdots(s_{j-1}s_j)$.
* **S** has monodromy the full symmetric group. The cycles of $t$ have
  lengths 2, 3, 7, 1. Its 21st power is $(4~6)$. The translates of
  this transposition exchange pairs at distance two modulo 13. They
  include all consecutive transpositions in the ordering
  $0,2,4,\ldots,24\pmod{13}$, which generate the symmetric group.

Both groups are nonsolvable. Both covers avoid C4 and C8, yet have a C16
as in the theorem. Run
`python3 research/boundary005/generalized_dihedral/check_examples.py`.
The checker verifies each permutation identity, constructs all 52 vertices
and their three neighbors, and enumerates all simple paths extendible to
a 4- or 8-cycle. Requiring the first vertex to be the least removes only
cyclic rotations. Each retained path of the target order is tested for a
closing edge. The C16 is checked directly including the last edge.
The two inputs are individual witnesses. There is no enumeration claim
about all triples generating either group.

## Interpolation on a cycle of sheets

Here is a second use of matched pairs. It applies in any K₄ cover, even
when the three normalized labels are not globally involutive. The proof
in this section and the detour rules below are mathematical arguments
outside the Lean module.

Take a cycle of $k\ge3$ distinct sheets $s_0,\ldots,s_{k-1}$ in which
each consecutive pair, including the last and first, is interchanged by
one of the normalized permutations $p,q,r$. Mark each such step with its
outer color pair $E_i$ in $\{12,13,23\}$, where step $i$ goes from sheet
$s_i$ to sheet $s_{i+1}$, using cyclic indices. The edges immediately
before and after a sheet have distinct marks. Otherwise one permutation
would send that sheet to two distinct neighbors.

**Interpolation lemma.** The original cover has simple cycles of every
length $3k-2m$ with $0\le m\le\lfloor k/2\rfloor$. In particular, for
even $k$ all even lengths in $[2k,3k]$ occur. A second range of attainable
values of $m$ is given below.

At sheet $s_i$ name the common color of $E_{i-1},E_i$ by $A_i$, and
write $B_i$ for the other color of $E_{i-1}$ and $C_i$ for the other
color of $E_i$. For each step use a freely chosen bit $x_i$. Leave
sheet $s_i$ at color $A_i$ if $x_i=1$, and at $C_i$ otherwise. Arrive
at $s_{i+1}$ at the other color of $E_i$. Both choices are available by
the transposition hypothesis, including when a step traverses the base
edge in decreasing color order.

Let $y_i=1$ mean that step $i-1$ arrives at $A_i$, with $y_i=0$ for
arrival at $B_i$. Exactly one value $a_i$ of $x_{i-1}$ yields $y_i=1$.
In fact $a_i=0$ when $A_{i-1}=A_i$ and $a_i=1$ otherwise. Connect
the incoming to the outgoing vertex at each sheet. If they coincide,
use that single vertex, a **direct join**. Otherwise use the two star
edges through color zero. A direct join occurs precisely when

$$
x_i=1 \quad\text{and}\quad x_{i-1}=a_i .
$$

For $m$ direct joins the length is $k+2(k-m)$. Each sheet uses a
single vertex or a path with three distinct vertices, and the different
sheets are disjoint. The last transition and the join at $s_0$ close
the cycle. The inverse star labeling described above gives a simple
cycle of the same length in the input graph.

To realize the claimed range, take all bits zero for $m=0$. If all
$a_i=1$, take one run of $m+1$ ones and leave at least one zero.
Exactly the positions after the first in the run give direct joins.
This works up to $m=k-2$, including $\lfloor k/2\rfloor$ for $k\ge3$.

Otherwise rotate to $a_0=0$ and fix $x_{k-1}=0$. Scan indices 0 through
$k-2$. Whenever $x_{i-1}=a_i$, put $x_i=1$ and count a join. Otherwise
put $x_i=a_{i+1}$, which makes the next index eligible if it is still
in the scan. Index zero is eligible, and there are no two successive
ineligible indices. Thus the $k-1$ positions give at least
$\lceil(k-1)/2\rceil=\lfloor k/2\rfloor$ joins. Stopping at the desired
count and leaving every later bit zero creates no further join, including
at the wraparound. This proves the lemma.

**Additional range.** Let $h$ be the number of zeros among the $a_i$.
If $h>0$, the same rotation allows all $m$ from zero through $k-h$.
Use a run of ones starting at zero, followed by zeros, with $x_{k-1}=0$.
The first bit gives a join and each further bit in the run gives one
exactly when its $a_i=1$. At run length $k-1$, at most one of the
$k-h$ positions with $a_i=1$ has been missed. Increasing the run length
by one changes the count by zero or one, proving the additional range.
When $h=0$ the previous bound $k-2$ applies instead.

## Detours at one sheet

Abbreviate $A_i,B_i,C_i$ by $A,B,C$. The unused outer label at that
sheet is $BC$. In the next table suppose it either interchanges the
current sheet with a fresh sheet outside the cycle, or fixes the current
sheet. A prime indicates the vertex of that color on the fresh sheet.
The parenthesized changes are measured in edges relative to the basic
connector in column three.

| $x_i$ | $y_i$ | Basic | Fresh sheet | Fixed sheet |
|---|---|---|---|---|
| 0 | 0 | B 0 C | B C′ 0′ B′ C (+2) | B C (−1) |
| 0 | 1 | A 0 C | A 0 B C′ 0′ B′ C (+4) | A 0 B C (+1) |
| 1 | 0 | B 0 A | B C′ 0′ B′ C 0 A (+4) | B C 0 A (+1) |
| 1 | 1 | A | use basic | use basic |

In each nontrivial fresh-sheet replacement, the two cross edges are
$B C'$ and $B' C$, and $C',0',B'$ lie on the star of the fresh sheet.
A fixed-sheet replacement uses the edge $BC$ on the current sheet.
All printed vertices in each connector are distinct, with precisely
the same initial and terminal vertices as in the basic connector.
Consequently these changes may be made independently and added, provided
the chosen fresh sheets are distinct from one another and outside the
sheet cycle. This condition matters when two different sheets on the
cycle have the same outside neighbor. A chord joining two sheets already
in use does not supply a fresh sheet.

The interval $[2k,3k]$ alone is insufficient. For instance $k=10$
gives the even lengths 20 through 30, missing both 16 and 32. Also an
odd $k$ gives only odd lengths from the basic interpolation. Additional
structure is needed to force a dyadic length.

For a finite regression test run
`python3 research/boundary005/generalized_dihedral/check_interpolation.py`.
It enumerates all 2,040 proper cyclic mark words of lengths 3 through 10.
For the two interpolation constructions it checks the vertex lists,
including closure and simplicity, first with basic connectors, then
with every available connector replaced using a stationary edge or a
distinct fresh sheet. The lemma above proves the unbounded statement.

The script also tests the [involutive cover theorem](../../../docs/INVOLUTIONS.md)
at the step where the orientations must leave enough distinct outside
sheets to reach the exact target. For $k=10,18,20$ it checks all
$2^k$ possible bit lists $(a_i)$ with the worst-case loss of available
positions. These tests check the local constructions. The unbounded
theorem relies on the proof in that document.
