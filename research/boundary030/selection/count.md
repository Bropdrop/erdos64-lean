# A global inequality for isolated pairs, paths and cycles

Retain the [selection theorem's hypotheses](README.md) and work
in one connected component. Write $F_i$ also for the number of
faces of degree $i$ in $H$, the graph of exact three-edge
intersections. Let

* $T$ count the components of $H$ consisting of one edge,
* $r,s$ count longer path components of odd and even length
  respectively, lengths measured in edges,
* $q$ count odd cycle components,
* $e$ count isolated double contacts joining faces of two
  different one-edge components.

The following bound is necessary in a failure.
$$
 \boxed{ F_0 + 2r + 3s + e/2 + 8
                  \ \le\ 3F_1/2 + F_2 + q . }
$$
In particular, if $H$ consists of isolated vertices and isolated
pairs, the number of ordinary pieces $O=F_0$ and theta pieces $T$
must satisfy $O+e/2\le3T-8$. Here $e$ counts links between two
peripheral marks, including each such link in a multiple link.

## Choosing the representatives simultaneously

Each isolated pair of faces is a [theta piece](../../boundary029/pieces/README.md),
with a unique narrow face at its center. Draw an arrow from this
piece to another theta piece if the narrow face belongs to the
second piece. There is at most one outgoing arrow. Distinct
directed triangles are therefore vertex-disjoint.

Select all $F_0$ faces and one representative of each isolated
pair. At each directed triangle label the two choices at each
piece by a bit, one for the face targeted by the incoming arrow,
zero for the other face. Choose uniformly among the four triples
with even bit sum, independently for different triangles. Choose
the remaining representatives independently with equal probability.
Every representative choice is fair and every two choices in
distinct pieces are independent, including within a triangle.

On each path of length at least two select both endpoints, skip
their neighbors and take a largest independent set in the
remaining internal path. On every cycle take a largest independent
set. This defines an independent family $S$ in $H$.

By the [triangle classification](../../boundary029/small/README.md#the-other-wide-faces-on-a-triangle),
a balanced triangle in the intersection graph of $S$ would have
three $F_1$ faces. Each must use its center to meet the next
face at a narrow run, and the other wide partner at each such
center is also of type $F_1$. Thus all three faces would be in
distinct isolated pairs, and the arrows would make a directed
triangle with all three incoming targets selected. The even
bit condition prevents this event everywhere at once.

## Counting contacts, including the unused ones

Let $Z(S)$ be the number of contacts entirely missed by this
selection. Each contact has zero, one or two selected faces, and
the contacts with two count the edges of $J$ exactly once. If
$M$ counts all contacts and $i(f)$ is the degree in $H$, then
$$
       |E(J)|-2|S|=\sum_{f\in S}(3-i(f))-M+Z(S).
$$
By the [contact count](../../boundary028/triple/README.md#counting-the-two-kinds-of-contacts)
the numbers of contacts of sizes two and three are respectively
$5(2F_0+F_1)/4$ and $(F_1+2F_2)/2$. Thus
$M=5F_0/2+7F_1/4+F_2$. By the
[isolated double bound](../../boundary029/README.md#ten-isolated-double-edges)
$2F_0+F_1\ge8$, so there are at least $F_0+F_1/2\ge4$ selected
faces. The selection theorem bounds the left side by $-4$.

The selected weight $\sum_{f\in S}(3-i(f))$ is
$$
            3F_0+F_1+F_2/2+r+3s/2-q/2 .
$$
Indeed each isolated pair contributes two. A path of length
$2k+1\ge3$ contributes $4+(k-1)$ against the baseline
$2+k$, and a path of length $2k\ge2$ contributes $4+(k-1)$
against $2+k-1/2$. Even cycles give half their order and odd
cycles half their order minus one half. Substitution gives
$$
             F_0 + 2r + 3s + 2Z(S) + 8
                    \le 3F_1/2 + F_2 + q .
$$
This holds for **every** choice described above. Finally each
of the $e$ indicated contacts is missed with probability one
quarter by pairwise independence. Taking expectations gives
the boxed bound. No independence between the different missed
contact events is needed.

## A further gain from a matching

Group the $T$ pieces into blocks of three on the directed triangles
above and singleton blocks elsewhere. For each of the $e$ indicated
contacts joining different blocks, add an edge between those blocks.
Take a matching of size $h$ in this multigraph. **The term $e/2$
in the boxed inequality can be increased to $(e+h)/2$.**

Indeed the two blocks of a matched edge start with independent
random choices. Couple them by conditioning on the two indicated
peripheral marks having equal omission bits. This is an event
of probability one half. It leaves each whole block's marginal
distribution unchanged, since either bit is fair. Perform this
independently on disjoint matched pairs. Within a block all pairs
of representative bits are still independent. Between the two
coupled blocks the only pieces whose bits become dependent are
the two specified pieces, by pairwise independence inside either
block. Across different coupled pairs the samples are independent.
No directed triangle with all three targets selected is introduced.

The matched contact now has probability one half of being missed
instead of one quarter. If there is a second peripheral link
between the same two pieces, the [double-link table](../../boundary029/pieces/README.md#classification)
requires it to use the opposite rail at **both** ends. Thus its
omission bits are equal as well. No other contact counted in $e$
loses probability. Consequently the expected $Z(S)$ is at least
$(e+h)/4$, proving the increase. For example, if $e'$ edges join
different blocks, a greedy maximal matching gives $h\ge e'/35$,
since the block degrees are at most 18.

## The global selection inequality in this family

For the selection of **all** faces let $E$ be the sum of edge
multiplicity in excess of two, and let $n$ be the order of
this connected component. Every three-face contact contributes
one to $E$ and has four vertices. The other contacts have two
vertices each and the contacts partition the vertices. Therefore
$$
             E=F_1/2+F_2,\qquad n=5F_0+9F_1/2+4F_2 .
$$
Substitute the improved bound and use $3q\le F_2$ to obtain
$$
 n+40+10r+15s+5(e+h)/2
 \le 12F_1+9F_2+5q \le 24E-40F_2/3 .
$$
Thus [the general bound](../../boundary028/pruning.md) $n\le152E$
under full coverage improves to **$n\le24E-40$** per component
under the additional multiplicity and missing-turn hypotheses.

In fact for **every** selection $S$ of ten-cycles one has
$$
 \boxed{n+40\le24\big(U(S)+E(S)\big)}.
$$
Here $U(S)$ is the number of uncovered edges and $E(S)$ the
total excess above two in that selection. Each omitted face
of type $F_i$ uncovers its $5-i$ private edges. These are
disjoint over the omissions. The same face can remove at most
$5-i$ units of the original excess, since there is at most one
such unit per incident contact. Thus $U(S)\ge E-E(S)$ and the
bound follows. In particular taking all faces minimizes
$U(S)+E(S)$, explaining why simply optimizing that objective
cannot rule out every remaining contact pattern.

## What the grouping theorem adds

Using the [ring restriction](../chains/README.md) gives $7q\le F_2$.
But we can also keep the full penalty for paths. Under the same
hypotheses the [grouping theorem](../README.md) implies that at
least one component of $H$ contains a degree-two face. Consequently
$$
 n+40+10r+15s+5(e+h)/2+15F_2-5q \le 24(U(S)+E(S))
$$
implies the stronger universal bound per component
$$
                  \boxed{ n+70 \le 24(U(S)+E(S)) }.
$$
Indeed the contribution to $10r+15s+15F_2-5q$ of a path on
three faces is 30, that of a longer path is at least 40, and
a ring contributes at least 100. No other component contributes
negatively. This deduction uses the grouping theorem only after
its independent proof, so no selection bound is needed in it.

## Why allowing both slot parities matters

On each $F_i$ face all runs start at one parity in its cyclic
edge order. Singleton runs use that parity, while the middle
edges of wide runs have the opposite parity. A selection
satisfying [the three-slot theorem](../../boundary027/README.md)
cannot use two wide partners. As there are at most two wide
centers on a face, all its shared edges would have to be
singleton runs there. Thus **every** selected meeting would
have to be an isolated double contact.

Here is an unbounded family illustrating the difference.
Take a 7-regular bipartite graph with seven edge colors, one
edge of each color at every vertex, and girth greater than 20.
Use the [finite group construction](../../boundary028/incidence/control.md#the-incidence-graph)
with seven involutions in place of three and arbitrary cutoff
at least 20. Replace each vertex by a theta with lengths
$3,7,7$, with the two long rails called red and blue. The
center mark $C$ is the middle edge of the short path. The
three marks on each long path are its edges 2,4,6 in order.
For each colored edge identify the two marks in its row
in either direction, keeping all other vertices distinct.

| Color | Left | Right |
|---|---|---|
| 0 | $C$ | $R_1$ |
| 1 | $R_1$ | $C$ |
| 2 | $R_2$ | $B_1$ |
| 3 | $B_1$ | $R_2$ |
| 4 | $R_3$ | $R_3$ |
| 5 | $B_2$ | $B_2$ |
| 6 | $B_3$ | $B_3$ |

The result is simple and cubic. Marks have disjoint endpoints
of degree two and cover all degree-two vertices. Each mark is
matched to just one other, and two pieces are matched at most
once. An edge other than the identified mark cannot repeat,
since the two pieces would have to share both endpoints.
The short cycles of length at most ten are exactly the two
constituent faces per theta. Indeed among the pieces visited
by such a cycle there are at most twenty, since each edge is
in at most two pieces. They induce a connected tree by girth.
If there is more than one piece, each leaf that contributes
edges outside its attaching mark must contribute a path
between the ends of that mark avoiding it, of length at least
nine by the theta's girth. To make the leaf argument precise,
choose a minimal set of pieces covering the cycle's edges.
It is connected since successive edges have a common vertex
and pieces meeting in a vertex share a mark. Every leaf now
contributes such a path, and two leaves are too expensive.
Within a single piece the only cycle lengths are 10 and 14.

Every red face has a singleton contact at the incoming center
of a neighbor. Thus only its other two singleton contacts can
be used in an alternating selection. Without red faces each
blue face also has just two usable contacts. No alternating
selection with three shared slots exists. Yet choosing **all
red faces** gives the three meetings in colors 0,1,4 at each
piece, with no triangles by girth. The hypotheses on edge
counts and missing turns hold by the stated contact construction.
The selection theorem gives a simple dyadic cycle by contradiction.
