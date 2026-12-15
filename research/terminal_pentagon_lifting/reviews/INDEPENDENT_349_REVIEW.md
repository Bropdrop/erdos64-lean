# Independent review of the (3,4,9) boundary exclusion

15 December 2026. Review by the pentagon-structure agent, separate from the
author of `neighbors/STEINER_349_EXCLUSION.md`. Written mathematical
review and replay of the supplied checker; not a Lean check or external
peer review.

**Assessment: PASS under the stated preceding equality-shape reduction.**

The argument requires a minimum terminal-connecting tree of 16 edges and
arms (3,4,9), obtained from the preceding packet at N+D=36 and D<=7. It does
not assume this tree is isometric. Its shortcut observation is valid: an
external h-edge path between different arms lets one delete either initial
arm segment, retain every terminal, and reconnect; minimality bounds each
contact depth by h.

The two-edge contact exclusions are complete. On A-B and A-C, the possible
depth sums give C4 or terminal-path lengths outside H. On B-C, the displayed
A-to-B path has length 9+j-i, necessarily 8,9 or 10. All paths have disjoint
tree segments and an outside interior, so they are simple even when other
edges are present.

The count x=19-D_T is exact because the tree is induced and outside contacts
are not repeated. Substitution in N+D=36 gives y+D_X+D_Y=0. Hence every
outside vertex lies in X, has one tree neighbor and two X neighbors, and
the X graph is 2-regular. Its order is x=19-D>=12.

I checked every row of the three-edge-contact table algebraically. Minimality
allows only depth differences at most three on one arm and depths at most
three across arms. The three displayed terminal path lengths then give
exactly A1-B2, A2-B1, B1-B4, B1-C3 and C-arm differences two or three. The
non-C portion consists only of trees and isolated vertices; its attachment
to the C portion is a single edge. Thus every cycle in the possible-contact
graph uses only the nine C sites. Injectivity of the contact map forces
|X|<=9, contradicting |X|>=12.

The supplied `check_shape_349.py` was replayed successfully: all 120
two-edge-ear cases are rejected; exactly 17 three-edge-ear cases survive;
the cycle-support core consists of C1,...,C9. This replay is supporting
evidence, not an independent implementation of the checker.

Since N+D is even and the preceding packet gives N+D>=36, excluding equality
establishes N+D>=38. The homogeneous D=6 and D=5 applications are therefore
N>=32 and N>=33, and the conditional B12-10 two-tail shore bound is 78.
These applications retain the prior spectrum and bypass hypotheses and
do not establish an unrestricted counterexample reduction.
