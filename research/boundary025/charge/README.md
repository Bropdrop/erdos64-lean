# A lower bound from the possible extensions of a ten-cycle

**Theorem (computer-assisted).** Let $G$ be a finite simple cubic
graph of girth ten without 16- or 32-cycles. Let $n$ be its order
and let $U$ count pairs of incident edges lying together on no
ten-cycle. Then
$$
                            46U\ge 15n .
$$
This improves [the previous bound](../../boundary024/charge/README.md)
of $729n/2861$. We use the [new census](../census/README.md)
for faces with exactly four misses. The radius-two conclusion of
that census is independent of this calculation.

## Which counts can still increase?

Call each simple ten-cycle a face and count it once up to reversal
and rotation. A turn's multiplicity is the number of faces using it.
Use [the previous multiplicity lemmas and states](../../boundary024/charge/README.md#three-facts-about-multiplicities).
In particular every multiplicity is at most five, and faces through
a turn agree on the extension at one end or both.

On an oriented face the three multiplicities at a vertex are
$a$ on the face turn and $b,c$ for turns using the third edge
with the incoming, outgoing edges respectively. Two bits record
agreement across the incoming and outgoing edges. For the next
vertex use $d,e,f$. Counts of faces on the shared edge, by
their choices of turn at the two ends, give the matrix
$$
        M=\begin{pmatrix}h&a-h\\ d-h&c-d+h\end{pmatrix},
        \qquad a+c=d+e.
$$
The top left cell contains the given face. The two bits at this
edge assert $h=a$ and $h=d$. We check the previous bounds on
the sizes of shared groups for **every nonzero cell**. Indeed
by interchanging the rows or columns we may apply them starting
from any face counted in that cell. The unused turns of weights
$b,f$ stay the same. This leaves 6,485 transitions between 396
states, counting different choices of $h$ separately.

The vertices of any face are centers of at least four missing
turns by [packet 024](../../boundary024/density/README.md). For
a face attaining four, use a faithful core from the census.
Count the visible faces containing each relevant path. Counting
by its vertex set works since a face has no chord. At each
position record $a,b,c,h,M_{22}$ in that core, where $M_{22}$
is the bottom right entry. The resulting ten rows form a profile.
There are 22 distinct profiles among the 214 cores.

For the host graph, the zero status of $b,c$ and of $M_{22}$
is exact. The first two are the requests and the last tests
a one-edge contact. Every true matrix entry dominates its
visible count. A strict increase requires a new face through
that edge. Its shared interval must be permitted by the
[extension search](../census/README.md#extra-faces-through-the-root).
For an interval of length $k$, each of its $k$ edges selects a
cell. The row is the outside turn exactly on the first edge,
the column is the outside turn exactly on the last. The verifier
allows a larger count only in a cell reached in this manner.
It takes the union of permissions across cores with identical
profiles, which can only add possibilities.

## Summing scores

In [weights.txt](weights.txt) the first two integers are the
scale $D$ and target $T$, with $T/D=15/46$. For a turn on the
face assign score $W(a,b,c)$ from `turn`, sorting the last two
arguments. For every unordered triple $(x,y,z)$ with entries
between zero and five the verifier checks
$$
 xW(x,y,z)+yW(y,x,z)+zW(z,x,y)\le Dm-T ,
$$
where $m$ counts zero entries and zero terms are omitted. The
total score over all faces is therefore at most $DU-Tn$.

Use two corrections at **each end** of each traversed edge. Let
$x$ be the local turn multiplicity, $y$ the other multiplicity
on that edge, $h$ the cell size for this face and $t$ the
smaller of the two multiplicities at the opposite end.

* When $h<x$ and $2h\ne x$, add
  $(x-h)\operatorname{sgn}(x-2h)L(x,y,\min(h,x-h))$
  using `split`. The two groups of sizes $h,x-h$ for the same
  local turn contribute opposite totals.
* When $y>0$ and $x\ne y$, add
  $y\operatorname{sgn}(y-x)E(\min(x,y),\max(x,y),t)$ using
  `edge`. There are $x$ contributions with this sign and
  coefficient $y$, and $y$ with the opposite sign and
  coefficient $x$. The index $t$ is fixed at this edge.

All other corrections vanish. Thus the grand total is unchanged.
Reversal exchanges the two ends and the incoming and outgoing
roles, preserving the sum for a face.

## Verifying each face score

The [integer checker](verify.py) minimizes corrected scores over
closed sequences of ten transitions. A step charges the source
turn and both corrections at both ends of the edge. For a fixed
start and step, retaining the least cost at each current state
and required count suffices since subsequent possibilities
depend only on these data.

* For at least five misses orient and rotate to start with $b=0$.
  Accumulate zeros in $b,c$ truncated at five. Accept only a
  return to the initial state with count five. Sixty starts
  permit such a sequence.
* For exactly four use each profile, imposing its matrix and
  extension constraints at each step. Start at a position with
  fewest available source states. Test all of those states,
  keeping the cyclic order of the profile.

Both minima are zero. Hence $0\le DU-Tn$, as required. The
weights were obtained by numerical optimization and rational
linear algebra. Neither optimality nor floating-point arithmetic
is used to verify the result.

~~~sh
python3 research/boundary025/census/run.py
python3 research/boundary025/charge/verify.py research/boundary025/census/cores.txt research/boundary025/census/extensions.txt
~~~
