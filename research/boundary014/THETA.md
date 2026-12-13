# Removing the common odd divisor

Take the [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
of order $n$ and an optimized packing of $b$ cycles as in
[the interval theorem](WINDOWS.md). We combine it with the
[dyadic link theorem](forest/README.md).

**Dichotomy.** Either $n<51\,591\,159\,360 b$ or there is a
single length $L\in\{1,2,4,8\}$ and a nonempty simple graph $Q$
of minimum degree at least three on distinct blocks, with edges
represented by vertex-disjoint links of length $L$, having all of
the following properties.

1. Every simple cycle of $Q$ lifts with arbitrary independent arc
   choices. Its shortest and longest lifts have lengths $A,U$
   with $U>2A$. For at least one such cycle the number of links is
   itself a power of two.
2. Within this same system of compatible turns there are three
   simple cycles in the original graph with lengths $x,y,z$ satisfying
   $$
                             x+y-z=2L .
   $$
   Hence $\gcd(x,y,z)$ is a power of two, possibly one. **No odd
   divisor larger than one can obstruct every lifted length.**

This constant is large. The first alternative means a linear
number of disjoint bounded-length cycles, as in the counting
argument of [the interval theorem](WINDOWS.md). The second
alternative excludes the obstruction in the three-edge subdivision
example in that theorem.

## Proof

If the first alternative fails, apply the dyadic link theorem to
the optimized packing. It gives a common $L$ on at least
$n/157\,290\,120\ge328b$ links. One can use the strict inequality
from the pseudoforest bound $n\le17|A_{\rm blocks}|-3$ in that
proof to get more than $328b$. Alternatively, in the interval
construction the probability for each end is strictly greater
than $1/6$. With $R=2,q=1$ and $L\le8$ the construction leaves
at least $(328-5L)b/4\ge72b$ distinct block pairs before choosing
the intervals, so the expected number of surviving edges is
strictly greater than $2b$. Peel to minimum degree three and use
order minimality on this smaller graph $Q$. This proves part 1.

Take a longest path in $Q$. Its final vertex $u$ has at least
three neighbors on the path. Choose any three in order, with
middle neighbor $v$. The edge $uv$ and the routes to $v$ via
the earlier and later neighbors give three internally disjoint
paths from $u$ to $v$. Label them $0,1,2$, with path zero the
single edge. The two segments used on the longest path run in
opposite directions out of $v$, and neither visits $u$.

Expand the paths using arbitrary fixed turns at internal blocks.
This gives three mutually vertex-disjoint paths of lengths
$l_0=L,l_1,l_2$ between distinct contacts on the blocks $u,v$.
At each of $u,v$ use the two arcs from contact 0 to contacts 1
and 2 that avoid the third contact. They have disjoint interiors
and meet exactly at contact 0. Write $a_i$ for the sum over the
two blocks of these arcs to contact $i$, for $i=1,2$.

Take the cycle through paths 0 and 1 and then the cycle through
paths 0 and 2. They share precisely path 0. Removing it from
both leaves two simple paths with common ends and disjoint
interiors. Their union is the third simple cycle, using paths 1
and 2 and passing through contact 0 on both end blocks. Its arcs
are allowed, since a contact need not use its incident link.
The actual lengths are
$$
             x=L+l_1+a_1,\qquad y=L+l_2+a_2,\qquad
             z=l_1+l_2+a_1+a_2 .
$$
This proves the identity. It applies for **every** choice of the
internal turns, with the same choices used in the three formulas.
In particular the gcd of all lift lengths divides $2L$.

## Exact remaining limitation

The number $2L$ is a signed combination of lengths. The common path
would have to be used twice to interpret that combination as a
traversal. This gives no simple cycle of that length.

Even three genuine simple cycles forming such a theta need not
include a dyadic one. Use three internally disjoint paths of lengths
$1,5,9$ between two vertices with no other edges. Their cycles
have lengths $6,10,14$, with $6+10-14=2$. Every cycle uses two
whole paths, so this list is exhaustive. This local control has
degree-two vertices and makes no assertion about a minimum.

To finish along this route one needs to exclude **simultaneous**
avoidance in the three families under their shared changes, or
another reason that some lifted cycle hits a power exactly. One
must also handle packings with many short blocks.
