# Deleting edges after a simultaneous contraction

The [Lean proof](../../Erdos64/EvenDeletion.lean) establishes survival in
any spanning subgraph retaining the matching and satisfying the quotient
deficit bound. The capacity formula and applications below are written. It tests
the **even** witnesses directly and allows arbitrary degrees. It can
also give a contradiction if the chosen matching itself still has gap
witnesses. In that case the second operation is essential.

## A simultaneous transversal test

Use a finite nonempty dyadic-free simple graph $F$ and one nonempty
admissible matching $M$. Assume the resulting simple quotient $Q$
has deficit at most one and fewer vertices than the one-exception
minimum $B$. This applies to $F=B$ itself and to every qualifying
extension in the [preselection theorem](ports/README.md).

Index the nonmatching edges by their original endpoints. They are
in bijection with the quotient edges, by the triangle and 4-cycle
exclusions. For each gap witness $W$ let $L(W)=E(W)\setminus M$.
If $Z$ is a set of nonmatching edges, let $z(v)$ count its incidences
at class $v$ of $Q$.

**Theorem.** No $Z$ satisfying
$$
 \sum_{v\in Q} \max\{0,3-\deg_Q(v)+z(v)\}\le1                    \tag{1}
$$
can meet every $L(W)$. Indeed $Q-Z$ would still be a nonempty smaller
graph with deficit at most one. A dyadic simple cycle in it expands
through the matching to a gap witness missing $Z$, by the same
distinct-class argument as in [the preselection proof](ports/README.md).
Conversely each gap witness missing $Z$ contracts to a dyadic cycle
in $Q-Z$. Its selected edges identify consecutive vertices only,
since selected chords are forbidden. Rotating the enumeration to
end on a nonmatching edge gives the linear convention in Lean.

This tests one set against all scales. With $M$ a cut only even-gap
witnesses enter. For example let $H$ be the classes of degree at
least four, and let $L_H(W)$ consist of the edges of $L(W)$ between
classes of $H$. Any matching in $Q[H]$ satisfies (1). Consequently
no matching can meet all $L_H(W)$. A concrete sufficient condition
for contradiction is an ordering $W_1,\ldots,W_t$ of all witnesses
(up to cyclic shift and reversal) in which the matching number of
$L_H(W_i)$ exceeds $2(i-1)$ for each $i$. Choose one edge per row
greedily. The endpoints already chosen can spoil at most $2(i-1)$
members of a matching in the next row. This sufficient condition
can be weak when many cycles share a few edges, in which case one
can hit many rows with a single edge. If $Q$ has minimum degree at
least three, one more incidence beyond the free capacities is allowed.

There is also a version **before** choosing the auxiliary switches.
If the same forbidden edges $Z$ are disjoint from the whole pool $U$,
and (1) holds for the quotient at the preselection $A$, then all
extensions inside $U$ must have witnesses missing $Z$. Indeed the
remaining contractions in $Q_A-Z$ still have no duplicate external
adjacencies, since this was already true for contracting the entire
pool in $F$. Endpoints have degree at least two since deficit is at
most one. Replacing degrees $a,b$ by $a+b-2$ cannot increase deficit
in this range. Consequently the joint and row tests can discard
**all** cycles meeting $Z$ in advance. This changes no switch support.

## A concrete restriction at even boundaries

Suppose $B$ has an induced even cycle $D$ of cubic vertices with
pairwise distinct outside neighbors of degree at least three.
Its boundary $M$ is an admissible matching cut. In $Q$ each boundary
class has degree at least four, so either alternating perfect
matching of the edges of $D$ can be deleted. The other alternating
matching is all that remains of $D$.

For **each** of the two surviving pairings there must be a nonempty
subset of its pairs and a system of disjoint exterior paths on
their outside neighbors, pairing those neighbors so that the two
pairings together are connected. If $j$ pairs are chosen and the
exterior paths have total length $b$, then
$$
 b+j=P,\qquad 0<2j<P
$$
for a dyadic $P$. Indeed the forced simple quotient cycle must use
a surviving edge of $D$, since the exterior graph is dyadic-free.
The surviving edges are disjoint. Removing the used ones gives the
paths, all in the exterior, and lifting uses exactly $2j$ spokes.
The upper endpoint $2j=P$ would give a forbidden $2P$-cycle.
Conversely such paths give an actual witness. All other contracted
classes on the paths are visited only on their outside vertex.
Thus these tests retain simplicity even when the paths pass other
outside neighbors.

In particular for a hexagon with these hypotheses the only options
for **each** pairing are $j=1,2,3$ and $b=P-j$. This is a test of
compatible paths. Independent choices of lengths of intersecting
paths do not suffice. Together with [simultaneous marking](ports/MARKING.md)
this narrows the residual problem but does not rule out the required
systems.
