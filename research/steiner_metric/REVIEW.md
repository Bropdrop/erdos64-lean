# Independent review of the three-terminal Steiner bound

15 December 2026. Reviewer: the independent mathematical investigation agent.

## Accepted scope

I independently read every step of `STEINER_METRIC.md`. I accept the written
proof that, for a connected simple subcubic graph B with no C3, C4, or C8 and
three distinct terminals of degree at most two,

    |V(B)| + D(B) >= 2 tau + 4 >= 2 ceil(s/2) + 4,

where tau is the minimum size of a tree connecting the terminals and s is
their sum of pairwise graph distances. This is mathematical review, not a
Lean kernel check or external peer review.

The delicate steps survive the following adversarial checks:

* Chord and two-contact shortenings delete no terminal: the deleted vertices
  are internal vertices of one arm. A contact at an arm endpoint retains that
  endpoint and its terminal tail.
* A three-contact outside vertex meets three positive arms, so the center is
  not a terminal. Replacing the initial tripod by the three-edge outside star
  is legitimate; the only non-shortening depth pattern creates C4.
* The two-pairs-on-three-arms replacement in Section 3 connects the three tails
  at their depth-two vertices with five edges in place of six. In its other
  case the displayed C8 has eight distinct vertices.
* In the exchange, b1 is nonterminal because b2 exists. The new tree has the
  same tau edges and all three terminals. Apart from x's optional third
  neighbor z, no original outside vertex gains a new tree neighbor. The
  original repeated vertex y loses b1 and cannot be adjacent to x, since that
  creates C4. Applying the contact lemma to the new tree leaves precisely
  v=a3 or v=c1 for a new contact; both listed C8 witnesses are valid.
* The final parity improvement is valid: N+D=4N-2|E(B)| is even. Thus the
  intermediate odd lower bound 2 tau+3 implies 2 tau+4.

## Independent finite sanity check

`independent_sanity.py` does not use the proof author's local contact-pattern
enumeration or packet090 templates. It generates all labelled simple graphs
through order seven, pruning only maximum degree three and the creation of
C3/C4. At these orders C8 is automatically absent. For every connected graph
and every triple of degree-at-most-two vertices, it enumerates connected
vertex sets and computes the exact minimum Steiner-tree edge count.

| Order | Connected graphs | Eligible triples | Equality triples | Cyclic graphs |
|---:|---:|---:|---:|---:|
| 3 | 3 | 3 | 3 | 0 |
| 4 | 16 | 52 | 28 | 0 |
| 5 | 132 | 960 | 300 | 12 |
| 6 | 1,590 | 19,560 | 3,360 | 420 |
| 7 | 25,770 | 464,100 | 41,160 | 11,700 |
| Total | 27,511 | 484,675 | 44,851 | 12,132 |

Every inequality passed. These counts are labelled graphs, not isomorphism
classes. This check is supporting evidence, not the proof of the all-order
theorem. No optional larger enumeration was run.

## Packet090 application checked

Conditional on the exact spectra and chain hypotheses in packets086/090:

* An adjacent intermediate block has deficit six and distinct input terminals
  of degree at most two, giving N>=22 from the theorem alone.
* An entire terminal tail of the expanded shore is connected because a shore
  of a minimum three-edge cut in the three-edge-connected core is connected.
  It contains two marked subdivision ports. Its boundary is the three chain
  edges plus the two external port incidences, hence its deficit is five.
* Chain cuts are matchings and no marked edge crosses them, so their three
  input terminals are distinct degree-two vertices even after subdivision.
* The no-long-bypass result excludes an edge jumping across the whole
  sixteen-vertex strip. The two tails and the strip partition the shore.

Consequently the proof's bounds 22, 23, and 62 follow under their stated
conditional hypotheses. They are not lower bounds for every counterexample
to the unrestricted conjecture.

## Coordinating review addendum: corrected equality application

The initial equality-case review assumed that all input terminals of an
intermediate block have internal degree exactly two. That is too strong:
a vertex carrying both an input and an output has internal degree one.
This shortcut is not used in the preserved proof.

The theorem author repaired the order-22 argument using the three remaining
degree deficits on the Steiner arms. The coordinating researcher checked
that correction: the closest attachment offsets sum to at most three,
forcing a total terminal-distance sum at most 21 through C9; an arm with
no attachment consumes all three deficits and makes another terminal pair
have distance at most six. Both contradict the required distances 8,9,7.
The full argument is in Section 8 of STEINER_METRIC.md.

For an entire tail, the terminals do have degree exactly two. The original
C10/two-C5 equality exclusion is valid there. Parity therefore strengthens
the conditional conclusions to intermediate block order at least 24, each
whole tail at least 25, and expanded shore order at least 66. These are
written analytic refinements, not new Lean results or universal bounds on
arbitrary counterexamples.
