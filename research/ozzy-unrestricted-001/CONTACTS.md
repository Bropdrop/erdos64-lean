# Ordered pairs of nearby contacts on a longest cycle

Let C be a longest cycle of length n in a finite simple graph containing
no simple cycle of length 4, 8, 16, ... . Orient C. Label some vertices
by exterior regions. A vertex may have several labels. Require that
between any two distinct occurrences of the same label there is a
simple path of length at least g outside C except at its ends, using
no rim edges. Here g is a common positive integer. Paths of different
labels with four distinct ends must be disjoint. For example, take
one label per component off C, at all vertices incident to it, with
g = 2. Chords can be included as additional individual labels if
g = 1. This does not assume a special cut, cubicity, or minimality.

Let d be g when g is a power of two (including 1), and g−1 otherwise.
Suppose d < n. Write m(i) for the number of labels at site i, q for
the number of labels, and h for the sum of the m(i). Indices wrap
around the rim.

**Theorem.** Each ordered pair of labels occurs at most once at
positive forward distance at most d. No such pair is diagonal. Hence

    sum over i and 1 ≤ r ≤ d of m(i) m(i+r) ≤ q(q−1).

If every site has a label, this gives d h ≤ q(q−1). For example, in a
minimum-degree-three counterexample all sites are labelled by components
or chords, and h ≥ n. If C is chordless then 2n ≤ 2h ≤ q(q−1) with the
component labels alone. If in addition every component meets at least
three distinct rim vertices, then q ≥ 7. If each is 2-connected of
order above three with exactly three degree-two vertices, each attached
at a different site, and these contacts cover C, use just these three
contacts per component. The local six-edge path bound in
[SPACING.md](SPACING.md) gives g = 8 including the attachments, so
q ≥ 25. These are necessary conditions. There is no bound here on q
independent of the graph.

## Proof

Two occurrences of the same label have both intervening arc lengths
at least g, by replacing either arc. At equality with g a power of two
the replacement path has length exactly g, and together with that arc
it gives a cycle of length 2g. For g = 1 an edge parallel to a rim edge
is impossible by simplicity. Thus the spacing is strictly greater than d.

Suppose the same ordered pair occurs on two different forward arcs
a to b and c to e, each of length at most d. Their starts must be
distinct since otherwise the ends violate spacing. Likewise the ends
are distinct. No start lies on the other arc, by spacing of the starts.
Thus the cyclic order is a,b,c,e with four distinct vertices. Put
h₀ = |ab| + |ce| for the sum of the two forward arc lengths. Join a
to c and b to e by the two exterior paths of total length t ≥ 2g.

* Take a to c outside, reverse the rim arc b to c, go from b to e
  outside, and follow the rim from e to a. This is one simple cycle
  of length n−h₀+t, so t ≤ h₀.
* Take the rim from a to b, go outside from b to e, reverse the rim
  arc c to e, and return outside from c to a. This gives a simple
  cycle of length h₀+t.

Now 2g ≤ t ≤ h₀ ≤ 2d ≤ 2g. Equality requires d = g, hence g is a
power of two. The second cycle has length 4g, a contradiction.
Counting ordered pairs proves the theorem.

The direction matters. On a 14-cycle add separate length-two paths
between 0 and 7, and between 1 and 6. The two labels occur in opposite
orders at distance one. The complete spectrum is 6, 7, 9, 11, 14.
The power condition at equality also matters. On a 12-cycle add
length-three paths between 0 and 6, and between 3 and 9. There are two
equal ordered pairs at distance three, with cycle spectrum 9, 12.

## Scope of verification

[ContactPairs.lean](ContactPairs.lean) compiles separately using the
repository toolchain. It realizes four supplied segments as an actual
simple cycle given distinct arrivals. It proves the exchange inequality,
the power obstruction and the cardinality bound for any family of
arcs given distinct endpoint labels and the two circuit witnesses for a
repeat. Extracting those witnesses from the geometry and applying the
bounds to exterior components are written arguments above.

From the repository root after the standard build run

    lake env lean research/ozzy-unrestricted-001/ContactPairs.lean
    python3 -I research/ozzy-unrestricted-001/check_contacts.py

The independent test examines all 382,633 fixed-rim labelled cases on
3 through 7 vertices (omitting a rim of length 4), including disconnected
graphs. The extra edges are arbitrary. In 3,407 cases the fixed rim is
longest and the graph has no forbidden cycle. The test counts 2,579
ordered pairs at cutoff one with chords and 5,072 at cutoff two without
chord labels. Four larger examples check the need for maximality, the
equality obstruction and the two limitations above. The census does
not assume the conjecture.
