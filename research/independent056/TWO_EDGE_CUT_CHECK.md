# Two-edge-cut parity checkpoint for rooted routing certificates

**Status:** Elementary parity lemma and a mandatory negative check
against overaggressive cut pruning. This note audits the
ten-mark claim reported in Astra's 2026-12-14 session; it is
**not** an independent validation of that unfinished census.

Let `H` be a finite loopless multigraph with a two-edge cut

    delta(U) = {e1, e2}.

For any even subgraph `F`, the degree sum on `U` gives

    |F intersection delta(U)| = 0 (mod 2).

Consequently it uses either **both** cut edges or **neither**.
If `F` is connected and contains a required marked vertex on
both sides, it **must use both** edges.

In any circuit decomposition of `F`, the two cut edges
belong to the **same** circuit. Indeed each circuit uses
an even number of edges from the cut, and there are only two.

Thus a certificate search or reduction must not reject a
root prescription merely because *two selected edges cross
the same two-edge cut*. That pattern is often a necessary
through-route, not a forbidden configuration.

A valid reduction across the cut must preserve a state
describing (a) both unused, or (b) a single through-passage
using both cut edges with prescribed endpoints, together
with any internally confined circuits. Merely contracting
one shore and retaining a coarse cut-size inequality may
lose the passage and falsely reject a usable prescription.

This check is independent of the packet-051 eight-mark
theorem. It does not prove that all ten-mark prescribed
routing instances work, nor establish the completeness
of a reduced hypergraph enumeration. Its purpose is to
guard the reported repaired exclusion rule.
