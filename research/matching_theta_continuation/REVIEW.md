# Consolidated proof and verification review

15 December 2026. This is an internal AI-assisted mathematical review, not
external peer review or a new Lean compilation.

## Reviewed positive theorem

The root investigator derived the theta-region density argument and its
13/36 global consequence. A separate investigator independently checked the
port spectra, unlimited arithmetic, the Yeo reduction, the component count,
the cubic incidence identity, and the degree-deficit extension. The root then
read the complete final THETA_REGIONS.md and independent review.

The argument preserves these points:

- Only simple macrocycles support independent passage choices; parallel-edge
  two-cycles are handled explicitly.
- The exceptional B-only cycles are edge-disjoint, not necessarily
  vertex-disjoint. Their fixed transition rule justifies the count.
- The local-color bound is derived from the named published Yeo theorem,
  including its bridge and original-vertex cases after subdivision.
- Component counts include isolates and can increase after edge deletion.
- The exact regional port equation is 2q+beta+D_T=5t.
- The 13/36 corollary assumes triangle-free cubic structure and avoidance
  at every dyadic scale; it does not assume global minimum order.
- The subcubic form retains the separate theta deficit D_T.
- No better 5/26 matching coefficient or sharpness of 13/36 is claimed.

## Reviewed finite-cap sharpness

The sharpness investigator supplied both arbitrary-cap families and an
explicit 6,526-vertex control. A separate investigator and the root reviewed
the unlimited finite-cover proof and the cycle-projection argument.

The permutation construction is used through a finite group's regular
action, so a nonidentity voltage cannot close at any fibre. The macro
projection of a host cycle is a closed trail and may revisit gadgets;
its distinct exterior edges nevertheless contain a macro cycle. This gives
the required length lower bounds without an invalid simplicity assumption.

The root replayed the explicit-control verifier. Its macro girth was checked
from every macrovertex. The host's short-cycle exclusions are derived from
the proved projection inequality, not claimed to be exhaustive host-cycle
enumeration. A matching and equal-size vertex cover prove optimality in F.
The explicit C32 confirms that this control is not a conjecture counterexample.

## Reviewed matching controls

The matching investigator proved the chord-splitting identities and the
maximum-F-matching controls. The root and a separate investigator reviewed
them. The root replayed the standard-library checks and independently read
the small shared-cycle controls.

The review explicitly checked that q1+q2=P does not force both descendants
to be dyadic when one is dyadic. The two-dyadic case is exactly the balanced
split. The maximum-matching controls retain positive degree deficit P+1;
they do not satisfy the minimum-degree-three hypothesis.

## Follow-up: concurrent mixed lifting and five-port saturation

After the core packet was preserved at
`577ea127e170286d5536cc108c4cff518350b8f1`, the concurrent packet at
`c5c210f7c86ba3adb361657514d30c31d016a30c` was read and independently
reviewed. Its Section 4 supplies the mixed pentagon/theta theorem used in
[MIXED_RESIDUAL_PORTS.md](pairs/MIXED_RESIDUAL_PORTS.md). The finite-base
part of that theorem is computer-assisted; the separate
[mixed-lifting review](pairs/MIXED_LIFTING_REVIEW.md) records its replay.
The concurrent source files remain separately preserved.

The coordinating reviewer and a second investigator independently checked
the new five-port argument. A residual {3,5,6} theta turn forces quotient
degree five. At degree four, a theta on a dyadic quotient cycle has exactly
one {4,5,7} doubled pair and uses the complementary {4,5,7} singleton pair.
The unused singleton is the length-two branch's middle port. The conclusion
is conditional on occurrence on that cycle; other doubled blocks can occur
elsewhere. The local checker was replayed by the coordinating reviewer.

The concurrent packet's uniform positive additive edge and outside-vertex
bounds require a nonempty graph, as its proof uses n>=4. Our component-
sensitive regional/global statement already covers the empty graph. The
two packets also use different passage-type letters; the follow-up states
its labels explicitly. Neither a universal spanning partition nor a
reduction of arbitrary counterexamples to cubic graphs is established.

## Replayed checks

| Program | Root replay result | Scope |
| --- | --- | --- |
| pairs/verify_theta_passage_arithmetic.py | PASS | Ten exact spectra, 48 small bases, 12,337 corroboration profiles through k=40. |
| sharpness/verify_sharp_control.py | PASS | Actual 2,008-vertex macrograph, girth 12, cubic 6,526-vertex host, maximum matching 1,255, explicit C32. |
| global_descent/verify_matching_controls.py | PASS | Chord controls P=8,16,32; maximum-matching controls with 2,117 nonempty subsets. |
| pairs/verify_shared_cycles.py | PASS | Three complete small graphs and all 13 pair/triple subset obligations. |
| pairs/verify_mixed_residual_ports.py | PASS | Ten theta spectra, 21 digon profiles, all 26 local bundle partitions and seven permitted partitions. |

All programs use only the Python standard library. Their receipts and graph
data are included. The finite searches support the written claims within
their exact recorded scope. The unlimited conclusions rest on the written
proofs and their named dependency, not extrapolation from finite checks.

Earlier proof files and certificates are preserved through the parent
commit; they were not reaudited or rebuilt in this continuation. The complete
Erdős–Gyárfás conjecture remains unresolved.
