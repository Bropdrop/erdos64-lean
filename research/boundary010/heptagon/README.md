# A four-step schedule for heptagons

**Theorem.** Let a finite graph contain a nonempty family of vertex-disjoint
7-cycles called blocks. Suppose one can select edges between these
blocks so that

* at most one selected edge joins each pair of blocks,
* each corner is incident with exactly one selected edge, with the
  possible exception of a single corner that has none.

Then the graph contains a simple cycle of length $2^k$ with $k\ge 2$.

In particular this holds for cubic graphs of girth at least seven with
a spanning 7-cycle factor. More generally it holds with girth at least
seven, maximum degree at most three, a spanning 7-cycle factor and
total degree deficit at most one. Indeed girth excludes chords. If
two blocks had two links, the shorter arcs between the two contacts
on each side would give a cycle of length at most eight. This either
violates the girth bound, gives a dyadic cycle, or has length seven.
In the last case the two arc lengths sum to five and hence are two
and three. Replacing the three-edge arc by its four-edge complement
gives length eight. Thus under the assumption of no dyadic cycle,
the links satisfy the hypotheses.

The theorem is an ordinary mathematical proof. The small tables
below can be checked by multiplying polynomials with nonnegative
integer coefficients. There is no dependence on a list of graphs or
on a classification result.

## Local choices and a longest path

Form the simple quotient of the selected edges, with one vertex per
block. At any turn, the incoming and outgoing corners are distinct.
Write $d\in\{1,2,3\}$ for their distance around the heptagon.
Using either arc and counting one outgoing link gives the weights

| $d$ | weights | extra steps from using the longer arc |
|---|---|---|
| 1 | 2, 7 | 5 |
| 2 | 3, 6 | 3 |
| 3 | 4, 5 | 1 |

Every independent choice of weights on a simple quotient cycle
gives a simple cycle of the resulting sum in the original graph.
Each block on it contributes just one simple arc, with the selected
links joining their endpoints in cyclic order. The blocks have
disjoint vertex sets.

Choose a longest simple quotient path $v_0,\ldots,v_t$ starting in
the block with the missing link if it exists, otherwise anywhere.
Require the distance at each internal position $i$ to be $D_i$, with

$$
 (D_0,D_1,D_2,D_3)=(1,3,2,2),\qquad D_{i+4}=D_i.
$$

An edge can always be taken initially. At $v_t$ take the two links
at distance $D_t$ from its incoming corner. Neither goes to the
predecessor, and the two targets are different. Both targets belong
to the path by maximality. Each exit to $v_s$ gives a simple quotient
cycle of length $n=t-s+1\ge 3$. Its prescribed turns are
$D_{s+1},\ldots,D_t$. Its one other turn at $v_s$ has some distance
$d\in\{1,2,3\}$.

## All suffixes of length at least nine lift

Let $\delta$ be the total of the $n$ distances minus $2n$.
Every four successive prescribed distances sum to eight.
The deviations from two are $-1,1,0,0$ in order, so the prescribed
part has deviation at most one. Thus $\delta\le 2$, and if
$n\equiv 1\pmod 4$ then $\delta\le 1$.

The shortest and longest lifts have lengths
$L=3n+\delta$ and $U=6n-\delta$. Every integer in that interval is
attained. Indeed at least two complete periods occur in the
prescribed part, so two increments of one give the range $[0,2]$.
The available increments of three then each extend the range by
three without gaps. There are at least four of these, so all
increments of five can now be added without gaps as well.

If the interval missed every power of two, the largest power $P<L$
would satisfy $U<2P$. For $\delta\le 0$ this is impossible. For
$\delta=1$ the only possibility is $P=3n$, and for $\delta=2$
it is $P=3n$ or $3n+1$. The first is divisible by three. The
second can be divisible by four only when $n\equiv1\pmod4$,
where $\delta=2$ is impossible. Since $P\ge4$ this finishes the
large lengths.

## The two exceptional exits

Here are the short cases. A word lists the prescribed distances in
sorted order, with multiplicity. To verify any entry, start with
$\{0\}$ and for each digit $r$ replace the set $S$ by
$(S+1+r)\cup(S+8-r)$, including the final digit $d$. Each number
shown belongs to the resulting set. A dash is a case left open by
this step. All rows arise by taking the $n-1$ consecutive prescribed
distances ending at one of the four possible phases.

| $n$ | prescribed word | $d=1$ | $d=2$ | $d=3$ |
|---|---|---|---|---|
| 3 | 12 | — | 8 | — |
| 3 | 13 | 8 | — | 16 |
| 3 | 22 | 8 | — | 16 |
| 3 | 23 | — | 16 | 16 |
| 4 | 122, 123, 223 | 16 | 16 | 16 |
| 5 | 1223 | — | 16 | 16 |
| 6 | 11223 | 16 | 32 | 32 |
| 6 | 12223, 12233 | 32 | 32 | 32 |
| 7 | 112223, 112233, 122223, 122233 | 32 | 32 | 32 |
| 8 | 1122223, 1122233, 1222233 | 32 | 32 | 32 |

If both exits fail then one has length three and the other five.
Consider the simple square
$v_{t-4},v_{t-3},v_{t-2},v_t,v_{t-4}$. Its first distance is one
by the length-five failure. The second remains $D_{t-3}$. For
the third, let $d_3$ be the closing distance of the failed
length-three suffix. With the forward path contact taken as zero on
the heptagon, the backward contact and exit contact are at
$\pm D_{t-2}$ and $\pm d_3$ respectively. Hence their distance
$j$ is one of the distances from zero to $D_{t-2}\pm d_3$ modulo
seven, with zero excluded because contacts are distinct. The last
distance $h$ is the distance from zero to $2D_t$ modulo seven.

| $t\bmod 4$ | $d_3$ | $D_{t-3}$ | possible $j$ | $h$ |
|---|---|---|---|---|
| 0 | 1, 3 | 3 | 1, 2, 3 | 2 |
| 1 | 2 | 2 | 3 | 1 |
| 2 | 1 | 2 | 2 | 3 |
| 3 | 2 | 1 | 1, 2 | 3 |

The square's sorted word is therefore one of $1113,1123,1223,1233$.
They all lift to sixteen, using weights $(2,2,7,5)$,
$(2,7,3,4)$, $(2,3,6,5)$ and $(2,6,4,4)$ respectively.
This completes the proof.

## Scope

For sufficiently long blocks a different [subset-sum argument](SCATTERED.md)
handles mixed lengths and allows multiple links between two blocks
under an explicit condition on their distribution.

Arbitrary links in a 7-cycle factor need not satisfy the two
selection conditions. For example, distances two and two for a pair
of parallel links give the lengths six, nine and twelve by the two
arcs on each side. Thus the simple quotient cannot be inferred
solely from excluding dyadic cycles by that local argument.
