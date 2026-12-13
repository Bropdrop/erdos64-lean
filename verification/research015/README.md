# Positive density and short-cycle checks

The [source revision](https://github.com/Bropdrop/erdos64-lean/commit/dac817845790734544d45f9f7f74b9c2ba0d5ac4)
on research/odd-descent extends
[5314baf](https://github.com/Bropdrop/erdos64-lean/commit/5314bafa8bc1f0fee12039ccf501ec7de44afcf6).
[Packet 015](../../research/boundary015/README.md) states the
results, hypotheses, coverage and remaining proposition.
[The replay](boundary015.json) records Python commands, logs,
return codes and 23 SHA-256 source hashes. [The record](RECORD.json)
binds the replay to the commit. Run from the repository root.

    python3 evidence/replay_boundary015.py --output /tmp/boundary015.json
    cmp verification/research015/boundary015.json /tmp/boundary015.json
    python3 evidence/replay_boundary014.py --output /tmp/boundary014.json
    cmp verification/research014/boundary014.json /tmp/boundary014.json
    python3 verification/research013/check_records.py

All five checks exited zero. The new finite checks reproduce the
forest state bounds and eliminate all ordered lists of five regular
positions. The mixed-block check tested 3,215 longer words, 133
shorter closures and 28 comparison rings. The pivot checks cover
ordinary heptagon and nonagon contacts and the separate parallel
nonagon cases. The [push](https://github.com/Bropdrop/erdos64-lean/actions/runs/49062893214)
and [pull request](https://github.com/Bropdrop/erdos64-lean/actions/runs/49062897254)
replayed both packets successfully.

The density, local boundary, tree, matching, separator and lifting
proofs are written mathematics. Their general conclusions were
not checked in Lean. There are no new Lean declarations or added
axioms. All 135 source hashes in the earlier
[audit](../research013/README.md) were rechecked. Its 2,476 audited
declarations and ten independent targets have their existing scope.
The exact-power argument uses elementary concentration, a local
lemma calculation, and the local consequences use integral max-flow
and the stated finite checks. The graph reductions assume a
hypothetical one-deficit minimum. The general conjecture and the
complementary short-cycle obstruction remain unresolved.
