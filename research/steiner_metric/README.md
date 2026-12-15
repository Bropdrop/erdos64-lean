# Three-terminal Steiner bound and conditional chain consequences

Research directed by David Boyd (Bropdrop), developed with AI assistance.
15 December 2026. The unrestricted Erdős–Gyárfás conjecture remains open.

The new written theorem is: a connected simple subcubic graph without
C3, C4 or C8, with three distinct terminals of degree at most two,
satisfies N+D >= 2*tau+4. Here D is total deficit from degree three and
tau is the fewest edges in a connected subgraph spanning the terminals.
The statement holds at every order. Trees show its constant is sharp.

- `STEINER_METRIC.md`: full analytic proof, negative control and corrected
  equality analysis. Under the packet-086/090 hypotheses, an intermediate
  block next to the eight-two strip has at least 24 vertices; each complete
  terminal tail has at least 25; the expanded shore has at least 66.
- `CHAIN_COROLLARY.md`: the exact frontier recurrence with the new metric
  bound gives 7*sum|W_i| >= 22m-64 for the conditional chain.
- `REVIEW.md`: independent internal proof review and correction of the
  tempting, invalid degree-two assumption for all intermediate inputs.
- `validation.json` and `verification.json`: verification scope and counts.

These are written proofs and computational checks. No new Lean theorem,
external human peer review or unrestricted counterexample bound is claimed.
The existing Lean audit on main does not certify these new statements.

## Replay

Run from the repository root with Python 3, using only its standard library:

    python3 research/steiner_metric/test_metric.py
    python3 research/steiner_metric/independent_sanity.py
    python3 research/steiner_metric/check_steiner_collisions.py
    python3 research/steiner_metric/verify_frontier_metric.py
    python3 research/independent090/check.py

The two whole-graph generators use different normalizations and different
computations of the exact minimum tree size. Their finite checks overlap;
their triple counts are not a count of unique examples across both runs.
The normalized generator checks 47,106 exhaustive triples through order 7
and 59,048 triples from 2,000 seeded graphs at orders 8–40. The all-labelled
generator checks 484,675 triples through order 7. All checks passed.

## Provenance and remaining target

Base commit: b7519d83b10f8733490226356bf28e1bf7705b52 on
research/eight-block-metric-090. The general analytic theorem is independent
of packet 086. The chain and shore applications depend on its exact local
minimality and cut hypotheses and the packet-090 spectra. Those earlier
global hypotheses are not silently promoted to unconditional facts.

The remaining challenge is to force or replace these structures in every
hypothetical counterexample while preserving actual simple-cycle lengths,
including graphs with vertices of degree above three.
