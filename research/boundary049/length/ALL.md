# No bounded ordered diagram on rays, for arbitrary arm lengths

**Theorem.** Let $G$ be a connected simple cubic graph which
stays connected after any two vertex deletions. Suppose it has
three disjoint rays with infinitely many [ordered
tripods](README.md#the-diagram-and-the-conclusion), all arm and
intercolumn rail lengths in $[1,B]$. Then $G$ has a finite
simple cycle of length $2^k$ for some $k\ge2$. In fact
**every sufficiently large even length occurs**.

This strengthens [the infinite result](INFINITE.md). There is
no gcd, primitive-root or exact-arm condition. We first break
every possible residual modulus by finite replacements. Then
we extend along the rays to pay for these replacements,
which might have arbitrarily high cost.

## Replacements

In an interval of interior columns carry two disjoint paths
from its left boundary to its right boundary. At each boundary
use the same fixed pair of rails, omitting rail $v$. The
straight option follows both rails. A replacement may use
the interval of the diagram and finitely many external paths
with interiors off the entire diagram. Each path must go
through from left to right, in either pairing. By a change
we mean the *total* length of both paths less the total for
the straight option.

**Claim.** Fix $v$ and an integer $m>2$. Arbitrarily far out
there is a replacement of change nonzero modulo $m$, even
when required to avoid a prescribed finite set of external
vertices.

Suppose instead that beyond some column every change is zero
modulo $m$. In particular all the [four-column controls](COSTS.md#which-local-changes-give-a-small-modulus)
with entering and leaving state $v$ have constant cost modulo
$m$. The double-difference argument gives $2a_i^r=0\bmod m$
on every arm sufficiently far out. The single-gap difference
there also gives
$$
         d_i^r+a_i^r+a_{i+1}^r=h_i\pmod m
$$
independent of $r$ (each arm is its own negative). Give each
rail point the potential $a_i^r$, and each center zero. Each
full arm costs the sum of the potentials at its ends. Each
rail step costs that sum plus $h_i$. On a path the internal
potentials cancel, since twice each is zero.

Form the [external graph](VOLUME.md#the-external-components)
$H$ by deleting diagram edges and the vertices of degree
three in the diagram, retaining the subdivision points and
three initial rail points as leaves. For an arm $A$, call
a subdivision point active if its component in $H$ contains
a leaf outside $A$. After deletion of the prescribed finite
set and all leaves on or before any given prefix (including
the initial points), the active points remain active on
all but finitely many arms. In fact only finitely many
components are touched and they split into finitely many
pieces by local finiteness. Each piece responsible for a
loss has leaves from just one arm. Likewise, components
having leaves solely on one arm remain untouched except
for finitely many arms.

Take a sufficiently late arm $A$ of length $a$ from rail $r$
to its center. Put $t=m/\gcd(2,m)>1$. We know $t\mid a$.
At least one point of $A$ is active by connectivity after
deleting its ends, as in the external graph argument.

Write $\ell$ for the rail end of $A$ and $c$ for its center.
Take $A$ together with the components of $H$ having leaves
only on $A$ and at least one such leaf. Link every active
point of $A$ directly to one auxiliary vertex $*$. The resulting
network has leaves $\ell,c$ and allows the following fan.
For $x$ the very first subdivision point after $\ell$, there
are three paths, disjoint except at $x$, to $\ell,c,*$.

Indeed no two vertices other than $x$ separate it from these
three terminals (deleting terminals is allowed). If one
deleted vertex is $*$, one of the two directions along $A$
survives. Otherwise apply connectivity in $G$ after the two
deletions to reach some diagram vertex outside $A$. We must
first encounter a surviving end of $A$ or an active point
before leaving the network. In the latter case the extra
edge to $*$ suffices. This proves the fan by Menger's theorem.
Even for infinite components one needs only the finite fan
version. Start with a finite path from $x$ to a terminal,
add for each of its vertices other than $x$ a finite path
avoiding it, then for every pair other than $x$ in this
finite union add a path avoiding both. Any two-vertex
separator in the resulting finite graph would have to meet
the first path and one of the paths avoiding that meeting
vertex, which is impossible.

The fan path to $\ell$ has length one, as $\ell$ is a leaf.
Write $R$ for the length to $c$, and truncate the third path
just before $*$, at an active point $z$. The first two paths
give an $\ell$-to-$c$ route replacing the entire arm in a
switch. The switch can always be used between fixed boundary
pairs by restoring the pair at free columns on either side.
Comparing with the ordinary arm gives
$$
                        1+R=a \pmod m.                        \tag{1}
$$

From $z$ take a finite external path to a leaf $w$ on a
different arm or in a rail gap, avoiding the forbidden set
and the prefix. Its interior is disjoint from the fan since
it runs in an external component with leaves outside $A$.
Use the two approaches in
[the separated-ear construction](EARS.md#three-separated-ears-in-one-short-part),
now going from either end of $A$ to $x$ by the fan and then
following its third path to $z$. Here are the details.

* When $w$ is later, on rail $q$ or its arm, keep a rail
  different from $r,q$ straight. Come from the left either
  to $\ell$ or from the remaining rail via $c$. Leave $w$
  to the right via its rail without its center. This works
  also for $w$ in the immediately following gap. Reflect if
  $w$ is earlier.
* If $w$ is on another arm in the same column, use the third
  rail as spectator for the approach from $\ell$. For the
  other approach come from that third rail via $c$ and
  keep $r$ straight instead. The fan path from $c$ avoids
  $\ell$ as required.
* In each margin one switch in a free column suffices to
  restore the boundary pair. Take the prefix excluded from
  the external path long enough for these margins.

In both routings every full rail gap is traversed the same
number of times as in the other routing. The partial path
at $w$ and the part from $x$ to $w$ are unchanged. By
cancellation of potentials the two remaining contributions
at $x$ must agree modulo $m$, giving
$$
                  a+1 = R\pmod m.                            \tag{2}
$$
Together (1) and (2) imply $2=0\bmod m$, a contradiction.
This proves the claim.

## A finite prefix which covers all even residues

Put $Q=2 B!$. For each omitted rail $v$ use the claim for
each odd prime dividing $Q$, and also for four if $4\mid Q$. Obtain $Q$ disjoint intervals of one
common change modulo $Q$ for each such requirement, by
repetition and pigeonholing. All intervals for all requirements
can be taken successively farther out, with the previous
external vertices forbidden at each step. All fit strictly
inside a finite prefix ending at some column $s$.

For any fixed $v$ keep the prefix straight apart from chosen
replacements for $v$. Their changes generate a subgroup of
$\mathbb Z/Q$ containing all even residues by the gcd test.
Every such residue is attained by a subset because there
are $Q$ copies per generator. The net length change in any
selection is bounded in absolute value by a constant $D$,
possibly very large but independent of the future endpoint.

## Extending to the target length

Fix the first column and vary the last column $j>s+5$. Let
$M_j$ be the minimum ordinary cycle cost in
[the state formula](COSTS.md#a-cycle-for-every-sequence-of-states)
with the first $s$ gap states all equal, leaving their common
value free. These minima tend to infinity with successive
differences at most $6B$ in absolute value, by truncation
or extension at the right end.

Choose a common state $v$ for which a completely straight
cycle to $j$ is even. Such a pair exists by parity of the
three center-to-center distances. Requiring this $v$ costs
only a bounded amount above $M_j$, since we may rewrite
the fixed prefix. We can achieve even parity within another
$6B$ of this constrained minimum. Indeed all state costs
are separable modulo two, so if parity needs changing,
changing just one suffix gap toward the straight cycle
suffices. Now use the prefix to obtain any prescribed even
residue modulo $Q$. The resulting reference cost is within
a fixed constant of $M_j$.

Apply the [interval lemma's proof](COSTS.md#an-interval-lemma)
with $q=Q$ using only controls strictly beyond column $s+1$.
There are linearly many disjoint controls and some value of
$e_u\in[1,B]$ occurs on at least a $1/B$ fraction, with
$2e_u\mid Q$. Each choice remains a simple cycle since
the replacements give two disjoint through paths, joined
by caps at the two extremes. The cost with the controls
minimized lies between $M_j-D$ (undo the replacements)
and the reference cost. Thus the same progression and
batching argument gives every integer of the prescribed
residue in
$$
                    [M_j+C, M_j+j/40]
$$
for all large $j$, with a fixed $C$. Indeed the controls
number at least $(j-s-O(1))/10$, the finitely many seed
and leftover batches have bounded cost, and those remaining
extend the progression by at least $j/30$ for large $j$.

Take any sufficiently large power $P$ of two and stop at
the first $j$ with $M_j\ge P-C-6B$. Then $C\le P-M_j\le
C+6B$ and $j$ is large, so we attain $P$ by using its even
residue. In fact **every sufficiently large even length**
is attained. This completes the proof.

The ordered rays and bounded actual lengths are substantive
hypotheses. The result applies to [the one-ended cubic
limits](../../boundary048/topology/README.md#what-the-local-result-forces-together)
if those hypotheses can be arranged. An unbounded sequence of
finite complete bipartite minors alone does not supply them.

A [second proof](SPARSE.md) needs just one often repeated
nonzero change and also allows unbounded lengths.
