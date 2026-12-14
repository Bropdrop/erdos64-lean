# Short balanced circuits when squares are allowed

Use the [face hypotheses and signed intersection graph](../README.md),
allowing $H$ to have girth as low as **four**. In this addendum
the ambient simple graph $G$ has no girth or degree restriction.
We prove the dyadic conclusion when the shortest balanced cycle
$C$ of $H$ has length $4\le m\le7$.

A chord of $C$ requires at least three edges in either arc of
$C$ by triangle exclusion. Thus $m\ge6$ if a chord is present.
There is at most one chord by the two-shortcut argument of the
main proof. We first treat cycles with no chord.

## Chordless patterns

At a face of $C$, its two shared edges on $C$ can be joined
within that face by an arc of length $d_i\in\{1,3\}$ or
$8-d_i$. Starting with the short choices, let $b_i$ record
whether consecutive contacts have to be joined by their shared
edge. With $x_i=1$ for a change to the long choice, the simple
cycle given by the [lift](../README.md#a-simple-lift-with-length-divisible-by-eight)
has length
$$
 L=\sum_i ((1-x_i)d_i+x_i(8-d_i))
     + \sum_i (b_i\mathbin{\rm xor}x_i\mathbin{\rm xor}x_{i+1})
$$
with indices modulo $m$. The lift is even since $C$ is balanced,
so $m+\sum_i b_i$ is even. These lengths are at least four
and at most 56.

[The finite check](check.py) tries every tuple of short lengths
and initial junction bits satisfying that parity, then every
binary tuple of switches. This includes all label choices without
assuming their realizability. The last column counts patterns
where no switch tuple directly yields a power of two.

| $m$ | Even patterns | Remaining |
| ---: | ---: | ---: |
| 4 | 128 | 8 |
| 5 | 512 | 16 |
| 6 | 2,048 | 1 |
| 7 | 8,192 | 0 |

For **every** remaining pattern, every one of the three other
shared edges on **each** face occurs on some lift of length **24**.
The long choice includes at least two, and the short choice
includes one precisely when $d_i=3$. The checker requires every
long choice and every such short choice to occur at the specified
face for at least one tuple giving length 24. The tuple may depend
on the edge. Thus any one of these edges whose outside face has
no other neighbor on $C$ permits a simple 32-cycle. Replace just
that edge by the complementary nine-edge path of its outside face.

For the eight remaining square patterns the check also gives
$$
                  d_0=d_2,\qquad d_1=d_3,\qquad
                  \min_i d_i=1.                              \tag{1}
$$

## A balanced square forces the conclusion

Suppose $G$ has no dyadic cycle and $H$ has a balanced square.
The argument just made applies to **every** balanced square of
$H$, since triangle exclusion makes each chordless. Every outside
neighbor at any corner must touch a second corner, necessarily
opposite by triangle exclusion. Thus opposite corners have
identical open neighborhoods.

Take opposite corners $A,B$ of one balanced square and let
$X$ be their five common neighbors. At least three vertices of
$X$ give two-edge paths from $A$ to $B$ of the same label sum
modulo two. Any two of these paths form a balanced square.
Hence those three vertices have the same set $Y$ of five neighbors.
For every $Z\in Y$ distinct from $A$, the vertices $A,Z$ have
at least three common neighbors. Two give paths of the same label
sum, so $A,Z$ are themselves opposite corners of a balanced
square. Thus every member of $Y$ has neighborhood $X$, and these
two sets give a component $K_{5,5}$.

For each pair of vertices of $Y$, again choose at least three
members of $X$ giving two-edge paths of the same parity. At all
three the short length for that pair is the same by (1), applied
to each two paths. If this length were three, (1) would require
short length one at either end of the pair for **every** two
of these three intermediate vertices. In the cyclic order of
the five shared edges on that face, three positions cannot be
pairwise consecutive. Hence at least three members of $X$ give
short length one for each pair of $Y$.

Over all ten pairs of $Y$ this gives at most twenty occurrences
of short length three. Yet at each of the five members of $X$
exactly five pairs of $Y$ have nonconsecutive positions and hence
short length three. This gives 25 occurrences, a contradiction.

## Chordless orders five and six

For either order, a two-edge connector between given ends on
$C$ differs in parity from both arcs between its ends. Indeed
the shorter arc together with the connector has length less
than $m$ and must be unbalanced. Thus there cannot be two such
connectors with the same ends, as they would give a balanced
square. At order five each corner has just two possible other
ends, by triangle exclusion. At least one of its three outside
neighbors therefore permits a detour.

At order six the possible ends from a given corner are at
distance two or three. A connector to the opposite corner cannot
coexist with one to a corner at distance two. Their interiors
are distinct, since the two other ends are adjacent. Replace
the two arcs leaving the common corner in opposite directions,
of lengths three and two respectively, by these connectors.
This changes parity twice and gives a shorter balanced cycle.
Hence again at most two outside neighbors at a corner can be
unusable. In both orders the length-24 lift with the remaining
edge gives the required detour. Chordless order seven was
settled directly by the table.

## A chord at order six or seven

The chord differs in parity from both arcs between its ends,
and the same holds for a two-edge connector since the shorter
arc has at most three edges. If they have a common end or their
ends do not alternate, replacing their two disjoint arc interiors
gives a shorter balanced cycle. Indeed the arcs removed have
lengths at least three and two, and we insert lengths one and two.
They cannot have both ends in common by triangle exclusion.

For alternating ends the two balanced cycles using the chord
and the connector have lengths summing to $m+6$. This excludes
order seven. At order six both must have length six, so the
opposite gap sums are three. Label the chord ends 0 and 3 in
cyclic order starting at 0. The connector must therefore have
ends $1,5$ or $2,4$. For each of these pairs there is at most
one connector since two would give a balanced square.

Use the main four-switch argument after fixing one end of
the chord to avoid the shared edge there. This yields a simple
lift of length $L$ divisible by eight. There are at least
$L/2-m$ shared edges internal to the chosen arcs. At most one
is the chord edge. Two-edge connectors cost at most four more
at order six and none at order seven. At $L=24$ this leaves at
least one eligible detour. At $L=40,48,56$ it leaves at least
nine. Among six eligible outside faces there are three pairwise
nonadjacent ones by triangle exclusion and the six-vertex Ramsey
bound in the main proof. Thus up to three independent increases
of eight are available, sufficient to reach 64. Every remaining
multiple of eight in the range is already dyadic.

Run the small pattern enumeration from the repository root with

~~~sh
python3 research/boundary026/squares/check.py
~~~
