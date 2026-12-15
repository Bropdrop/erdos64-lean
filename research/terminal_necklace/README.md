# Finite decision theorem for two-terminal necklaces

Research directed by David Boyd (Bropdrop), developed with AI assistance.
15 December 2026. This work does not solve Erdős #64 or supply a graph
counterexample. It settles the search over copy counts for a fixed exact
terminal path spectrum.

`NECKLACE_TRANSFER.md` proves that a ring of t copies of an eligible
two-terminal graph has exact crossing-cycle spectrum tS. It gives a complete
finite decision procedure for whether any t>=3 avoids every power of two.
The proof includes the boundary max(S)=2min(S), using finite semigroup gaps
and repeating power residues. A separate mixed edge/identified-vertex
construction uses degree-four joins and strengthens the necessary path
period condition to gcd of differences equal to one.

## Use the decision procedure

From the repository root:

    python3 research/terminal_necklace/decide_necklace.py 3 5 6
    python3 research/terminal_necklace/decide_necklace.py 3 4 6
    python3 research/terminal_necklace/decide_necklace.py 4 7 9

The inputs are abstract integer spectra S (terminal path lengths plus one),
not graph descriptions. The first gives a failing copy count 5, the second
certifies that all counts at least 3 hit a dyadic length, and the third
gives a failing count 3. Graph existence and the degree conditions must be
established separately before any output could yield a #64 counterexample.

`necklace.py` contains reusable arithmetic routines. `verify_necklace.py`
checks all 2,047 nonempty subsets of {2,...,12} against exact sumsets,
including 58 boundary cases and 126 mixed-join residue witnesses. It also
checks actual triangle/pentagon graph controls whose degree deficits
correctly prevent their being classified as counterexamples.

    python3 research/terminal_necklace/verify_necklace.py
    python3 research/terminal_necklace/check_base_deletions.py

The second command separately checks all 144 single-edge deletions from the
four preserved 24-vertex cubic bases. Each still has a C16. It does not
exhaust two-terminal graphs of that order or prove the stronger two-deficit
conjecture. The original base data is reused without modification.

## Status and provenance

Written theorem and executable exact arithmetic, internally reviewed; no
new Lean formalization or external human peer review. Base commit:
b7519d83b10f8733490226356bf28e1bf7705b52. The graph construction and finite
arithmetic decision proof do not depend on the conditional shore-chain
arguments in earlier packets. The finite base deletion check uses the
preserved boundary004 data only as candidate graphs.
