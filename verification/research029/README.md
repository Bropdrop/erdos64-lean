# Isolated contacts and the six-choice theorem

This work continues `research/odd-descent` from
[24a167c](https://github.com/Bropdrop/erdos64-lean/commit/24a167c630fc94c1fc81041a65745a988672a309).
[RECORD.json](RECORD.json) gives the revisions, commands, exit
codes and SHA-256 digests. The general conjecture remains open.

## Formal verification

At [32dbb21](https://github.com/Bropdrop/erdos64-lean/commit/32dbb2124f6c40dcc2dd0603413b9be91a9c0276)
the [build and audit](result.json) checked 2,731 declarations,
including 1,394 private declarations, in 109 proof modules.
The [hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49128179989)
also passed. All 18 sandbox comparisons succeeded. The 169 formal
input digests agree at the graph and documentation revisions.

[Erdos64.odd_joins_six](../../Erdos64/OddJoins.lean) assumes seven
odd natural widths $w_0,\ldots,w_6$, seven Boolean twists $b_i$,
six functions $d_i$ from Booleans to naturals with each pair of
values of equal parity, and a natural target $t$. Write
$x_0=x_7=0$. Then for any $t$ of the parity of
$\sum_{i=1}^6 d_i(0)+\sum_{i=0}^6 b_i$, there are six bits such
that
$$
 \sum_{i=1}^6 d_i(x_i) +
 \sum_{i=0}^6 w_i (b_i\mathbin{\rm xor}x_i\mathbin{\rm xor}x_{i+1})
 \equiv t \pmod 8 .
$$
The [audit](axiom-audit.log) prints the full signature and reports
`propext`, `Classical.choice` and `Quot.sound`. No audited
declaration exceeds these foundations. The
[comparison](joins-comparator-result.json) checks both the theorem
and the definition `Erdos64.odd_join` between the
[independent specification](../../JoinsChallenge.lean) and the
[solution](../../JoinsSolution.lean). Independent placeholders
are excluded from solution dependencies. The [kernel log](joins-comparator.log)
records acceptance by Lean default, NanoDa and con-ron.

## Written mathematics and external computations

The [graph revision](https://github.com/Bropdrop/erdos64-lean/commit/d6f4b60b4da293e3a564375d65123c943e26582e)
includes [the proof](../../research/boundary029/README.md).
Assume a nonempty finite simple cubic graph of girth ten, all
edges on ten-cycles, with at least one turn unused by those
cycles at each vertex. In the absence of simple dyadic cycles,
each component needs an isolated double edge. With at most three
ten-cycles on each edge, ten such edges and an isolated pair of
three-edge intersection partners are necessary in each component.

The [replay](boundary029.json) records 15 checks and two compiler
invocations. In particular, the circuit search tested 18,644,512
even patterns of orders five through eight and reproduced the
[tiling table](../../research/boundary029/lifts/counts.txt).
The five-face calculation found no extension for 52 partner
requests. The six-face test excluded 24 simultaneous placements.
The calculations rely on the written coverage and simplicity
arguments. The Lean theorem above concerns the arithmetic only.

[Preservation](preservation.log), [004](replay004.json),
[022](five.log), [023](five-face.log), [024](boundary024.json),
[025](boundary025.json), [026](boundary026.json),
[027](boundary027.json) and [028](boundary028.json) also passed.

Run `python3 verification/research029/check_records.py` to check
the archived digests and reported outcomes. Run the commands in
the record to repeat the computations. The archive follows
the documentation revision `2d22d74`.
