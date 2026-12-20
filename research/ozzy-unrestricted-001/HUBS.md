# Nine hubs suffice to force a short dyadic cycle

**Computer-assisted obstruction.** Let G be a finite simple graph of order
greater than 64 and minimum degree at least three. If deleting at most
nine vertices leaves maximum degree at most two, then G contains a simple
cycle of length 4, 8, 16 or 32. The deleted vertices can have arbitrary
degrees, edges between them and may include cut vertices. In fact only
the vertices outside the chosen set need degree at least three in G.

This includes a cycle or a collection of paths and cycles of arbitrary
lengths supplied with spokes into at most nine hubs. In particular it
includes the case where the degree-above-three vertices form a dominating
set of size at most nine. It gives no obstruction when the remaining
graph must have a vertex of degree at least three. It is separate from
Devine's through-64 certificate and is outside Lean.

The proof uses the [equal-length projection](../boundary037/hubs/README.md)
and a variant of the [parity method](../boundary011/POLYNOMIAL.md)
where an entire pentagon supplies a choice among five paths.

## Two finite facts on nine labels

Use graphs on nine labels with edges of weight one or two. An unordered
pair may carry both weights, at most once each. Forbid simple cycles of
weight 4, 8 or 16, including any choice among parallel edges.

1. A simple graph on at most nine labels with no 4- or 8-cycle has at most
   12 edges. If nonempty it has total deficit from degree three at least
   three, where each vertex contributes max(0, 3 minus its degree).
2. With e edges of weight one, the maxima for the number of weight-two
   edges are as follows.

| e | Weight-one graphs visited | Maximum weight-two edges |
|---:|---:|---:|
| 8 | 1,602 | 8 |
| 9 | 3,275 | 7 |
| 10 | 4,173 | 6 |
| 11 | 2,518 | 4 |
| 12 | 443 | 1 |

[check_hubs.cpp](check_hubs.cpp) generates the weight-one graph by
upper-triangular rows. Put a maximum-degree vertex first. At row a
partition the still unprocessed vertices by their neighbors in earlier
rows. Within each consecutive class put neighbors of a before
nonneighbors. These choices are always possible by permuting vertices
inside the classes, preserving all earlier rows. No ordering by degree
is needed beyond the first vertex. The search tests every allowed bit
and rejects a new edge closing a simple path of length 3 or 7. Test
deficit on vertices incident to edges, padding smaller supports with
isolates. An edgeless nonempty graph trivially has deficit at least three.

For each surviving graph with at least eight edges, try all unordered
pairs as additional weight-two edges. Reject a pair when an existing
simple path between its ends has weight 2, 6 or 14. This test captures
each forbidden cycle when inserting its last edge. The path search
extends to unused vertices only. Above weight 6 it can stop if even two
per unused vertex cannot reach 14. A rejected pair stays rejected as
edges are added. Branch on the last chosen pair in the candidate list,
retaining earlier candidates. Stop when even adding all remaining
candidates would not improve the running maximum for that e. There
were 13,179 weight-one graphs visited in total, including repeated
isomorphism types, and 3,621,432 visits in the mixed search.

    build=$(mktemp -d)
    g++ -O3 -std=c++17 -Wall -Wextra -pedantic check_hubs.cpp -o "$build/check_hubs"
    "$build/check_hubs"

## Projections and a pentagon bonus

Suppose the four lengths are absent. Pad the deleted set H to exactly
nine vertices. Write F = G − H and m for its order. Every vertex of F
has a neighbor in H. Fix one such label per vertex. Any triple of
consecutive vertices in a path or cycle of F joins the labels at its
ends by a path of length four. The labels are distinct, since equal
ones would make a square.

Take r vertex-disjoint triples in F, using one in each of the p
pentagon components. Project each triple to an edge on its two end
labels. Two repetitions would lift to an 8-cycle. A simple cycle of
length 4 or 8 would lift to a simple cycle of length 16 or 32 since the
interiors are disjoint outside H. Thus r ≤ 12. We claim also

    r + p ≤ 15.

For each triple outside the pentagons take a row with two choices,
empty or its edge. For each pentagon take one row with six choices,
empty or the projected edge for any of its five cyclic triples. Count
the five choices separately even if two give the same edge. Each label
occurs evenly often as an endpoint across these five choices, since
each pentagon site is an endpoint twice. Every simultaneous choice
still gives a simple graph without 4- or 8-cycles.

Use arithmetic modulo two. Let x(i,v) be the indicator that row i
chooses an edge incident to label v. For seven labels take the factors

    1 + sum_i x(i,v) + sum_{i<j} x(i,v) x(j,v).

For the eighth take just 1 plus the linear sum. Omit the ninth. If the
product is one then each active ordinary label has degree at least
three, as its factor vanishes at degrees one and two. The eighth has
even degree. The ninth is unrestricted. A nonempty selection would
have deficit at most two on its active labels, except possibly if the
ninth has degree one and the eighth degree two. In that case remove
the ninth and its edge. Its neighbor had degree at least two, so the
remaining graph is nonempty and now has deficit at most two. Both
cases contradict finite fact 1.

The product therefore sums to one over all row choices, from the
all-empty choice alone. Its degree is at most 15. A monomial missing
a row contributes zero to the sum, since that row has an even number
of choices. A monomial involving just one occurrence from a pentagon
row also sums to zero by the endpoint parity. Hence a contributing
monomial needs degree at least (r − p) + 2p, proving the claim.

## Counting the remaining vertices

Let e count vertices of F of degree at most one in F, including each
isolated vertex once. Each has two distinct neighbors in H, giving an
edge of weight one by a path of length two. Choose one pair per such
vertex. Repetition makes a square, so the same projection argument
gives e ≤ 12 by finite fact 1.

An interval of k vertices supplies floor(k/3) disjoint triples. For a
cycle other than a pentagon, k ≤ (11/3) floor(k/3). Indeed lengths 4
and 8 are excluded, and for a quotient of at least three the remainder
at most two gives this inequality directly. A pentagon costs an extra
4/3. For a path, the remainder costs at most its number of vertices
counted in e. Thus packing each component separately gives

    m ≤ e + (11r + 4p)/3 ≤ e + (7r + 60)/3.

If e ≤ 7, then r ≤ 12 gives m ≤ 55.

For e ≥ 8, remove the e vertices before packing triples. Each original
path now costs at most twice its contribution to e in removed vertices
and unpacked remainder. No cycle changes. Denote the new triple count
by t. The same parity bound applies to t and p. The new projections of
weight two are internally disjoint from all paths of weight one, so
any simple cycle in the combined graph of weight 4, 8 or 16 would lift
to a simple cycle of length 8, 16 or 32. Finite fact 2 now gives

    m ≤ 2e + (11t + 4p)/3 ≤ 2e + (7t + 60)/3.

For e = 8, 9, 10, 11, 12 the respective integer upper bounds are
54, 54, 54, 51, 46. Again m ≤ 55. Thus the total order is at most
55 + 9 = 64, a contradiction.
