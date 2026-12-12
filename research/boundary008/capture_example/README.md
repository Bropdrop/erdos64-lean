# Joint capture distinguishes an actual four-edge pool

Here is a finite simple graph of order 53 with 39 vertices of degree two
and 14 of degree three. It is 2-connected, has girth five and avoids
every power-of-two cycle. **For the specified four-edge pool**, all
singletons, all pairs and the full selection have gap witnesses.
The distinct layer, linear rank, support matching and union-bound tests
below pass. Nevertheless joint capture fails.

The graph has minimum degree two. It models the combinatorial tests on a
fixed matching. It is neither a minimum counterexample nor a terminal
graph of type R or C. There is no assertion that the older tests would
pass on every restriction to a smaller pool.

## Construction

Use vertices $A_i,B_i,u_i,v_i$ for $i=0,1,2$, with indices modulo three.
Install paths of the indicated edge lengths. Give every path fresh
interior vertices. The two paths in the last two columns are internally
disjoint.

| $i$ | $A_i$ to $A_{i+1}$ | $B_i$ to $B_{i+1}$ | $A_i$ to $u_i$ | $B_i$ to $v_i$ | $u_i$ to $v_i$ | $u_i$ to $v_i$ |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 1 | 2 | 2 | 3 | 1 | 9 |
| 1 | 2 | 4 | 1 | 1 | 1 | 6 |
| 2 | 7 | 8 | 1 | 2 | 1 | 5 |

On the eight-edge path from $B_2$ to $B_0$, add a three-edge path
between the vertices at distances 1 and 3 along it from $B_2$. This
extra path has two fresh interior vertices. Take the switches $e_i=u_iv_i$
for $i=0,1,2$ and $e_3$ the middle edge of the extra path.
These four edges are pairwise vertex-disjoint.

## Exact list of possible witnesses

For a simple cycle of length $n\ge4$ let $g$ be $n$ minus its lower
dyadic power, $L$ the set of switches on the cycle, and $D$ those
that are chords. A selection $S$ activates this witness precisely if
$|L\cap S|=g>0$ and $D\cap S=\varnothing$. Such a cycle captures
the switches in $L\cup D$, even those absent from $S$.

Out of the 79 simple cycles, exactly the following five satisfy
$0<g\le |L|$. The entries in the sets are switch indices.

| $n$ | $g$ | $L$ | $D$ |
|---:|---:|---|---|
| 5 | 1 | 3 | empty |
| 17 | 1 | 0 | 1 |
| 17 | 1 | 1 | 2 |
| 33 | 1 | 2 | 0 |
| 34 | 2 | 2, 3 | 0 |

Here are details for checking this table arithmetically. Three cycles
are the short and long paths between $u_i,v_i$ used together, of lengths
10, 7 and 6. The extra path gives a local pentagon. The top circuit
has length 10 and the bottom circuit has lengths 14 and 15.

Every remaining cycle uses exactly two of the three connections between
the top and bottom circuits. Indeed each connection can be used at most
once, and the total is even. It chooses a pair of indices $i,i+1$,
one of two paths from $u_j$ to $v_j$ at each chosen index $j$, and
one route each between the two upper ends and the two lower ends.
The latter lengths, including the access paths to the circuits, are

| $i$ | Upper choices | Lower choices |
|---|---|---|
| 0 | 4, 12 | 6, 16, 17* |
| 1 | 4, 10 | 7, 13, 14* |
| 2 | 10, 6 | 13, 14*, 11 |

The star marks use of the extra path. These choices give
$3\cdot 2^2\cdot 2\cdot 3=72$ cycles. Sum the two route lengths and
the two chosen paths from the construction table. Each chosen index
contributes to $L$ for its direct edge or to $D$ for its long path.
Switch 3 belongs to $L$ only for a starred choice and is never a chord.
The third index on the circuits has neither $u$ nor $v$ on the cycle.
This gives the five rows above, and no length is dyadic.

## Separating the tests

With $x_i$ the selection indicator, the middle three rows fire for
$x_i=1,x_{i+1}=0$, respectively. On three bits this occurs exactly once
if they are nonconstant, and never otherwise. The last row can fire only
when the fourth row already fires. The pentagon fires exactly at $x_3=1$.

Thus **no selection captures all four switches**, since at most two of
$0,1,2$ are captured together. Among nonempty selections only
$\{0,1,2\}$ has no witness. The origin and this triple are the only
uncovered points. In particular the chord test matters.

For comparison, take the four selections
$$
 \{0\},\quad \{0,1\},\quad \{1,2,3\},\quad \{0,1,2,3\}.
$$
Their witnesses can be chosen to have normalized rows
$\mathbf1_L/g$ equal to the four successive unit vectors. Thus the
[distinct layer requirement](../../boundary006/global/README.md) holds,
with a full-rank matrix over every field and a perfect matching of rows
to their support columns. The total numbers of active cycle incidences on
layers 1 through 4 are $4,10,7,1$, at least the layer sizes $4,6,4,1$.
Consequently even a union bound on each layer separately misses the hole,
as do all mixtures of uniform layer distributions.

### Four is the minimum pool size for this separation

Suppose that no selection captures every switch. For each witness $w$
let $f_w$ be its zero-one activity indicator. In the expansion of
$\prod_w(1-f_w)$ every nonempty product is either identically zero
or has simultaneously active witnesses. In the latter case some
switch is absent from all their capture sets, so toggling it preserves
the product. Thus the alternating sum over selections vanishes term by
term, including the constant term for a nonempty pool. Equivalently
the uncovered sets have equally many even and odd members. This is
the cancellation argument of [JointWitness.lean](../../../Erdos64/JointWitness.lean).

The origin is uncovered, so there must be an uncovered odd selection.
With all singletons and the full selection covered this requires at
least four switches. The example is sharp in that parameter and in
having only one nonempty uncovered set. No minimal order claim is made.

## Reproduction

Run `python3 research/boundary008/capture_example/verify.py` from the
repository root. The [standard-library checker](verify.py) verifies the
degree sequence, connectivity after each vertex deletion and matching
conditions. It enumerates every simple cycle by extending paths from
their least vertex and retaining one orientation at each closure. It
then checks the table, all 15 nonempty selections, the specified
unit-vector representatives and the layer incidence counts. This is
a finite check outside the Lean audit.
