# Grouped ten-cycles and lengths modulo twice an integer

Work on `research/odd-descent` resumes at
[93793e8](https://github.com/Bropdrop/erdos64-lean/commit/93793e88abce6040347cb26a1207aced9f96eb41).
[RECORD.json](RECORD.json) lists input revisions, commands, exits
and SHA-256 digests. The full conjecture remains unresolved.

## Kernel checks

At [19535ff](https://github.com/Bropdrop/erdos64-lean/commit/19535ff73ea032702a9a9a036929625b0c9a7712)
the [Lean build and declaration audit](result.json) passed on
110 proof modules with 2,770 declarations, including 1,430
private declarations. [Hosted verification](https://github.com/Bropdrop/erdos64-lean/actions/runs/49135286223)
also passed. The 173 formal source digests agree across this
commit and the graph and status revisions. All 19 local
comparisons ran with sandbox isolation enabled and passed.

The new theorem is [Erdos64.odd_joins_residues](../../Erdos64/JoinResidues.lean).
For $n>0$, take $m$ binary choices $x_0,\ldots,x_{m-1}$ with
boundary bits $x_{-1}=0$ and $x_m=r$. Give each join $0\le j\le m$
an odd natural width $w_j$ and arbitrary bit $b_j$. The two
natural arc lengths $d_j(0),d_j(1)$ have equal parity at each
position $j<m$. Define
$$
 L(x)=\sum_{j<m} d_j(x_j)
      +\sum_{j=0}^m w_j (b_j\mathbin{\rm xor} x_{j-1}
                              \mathbin{\rm xor} x_j).
$$
Suppose a set of at least $n-1$ pairwise nonconsecutive indices
in $1,\ldots,m-1$ has $\gcd(n,w_j)=1$ at every member. For any
natural target $t$ of the parity of $L(0)$ there is a choice
with $L(x)\equiv t\pmod{2n}$.

The [audit](axiom-audit.log) gives the exact Lean signature and
reports `propext`, `Classical.choice` and `Quot.sound`. All
audited declarations use at most these foundations. The
[comparator](residues-comparator-result.json) compares both
`Erdos64.odd_join` and `Erdos64.joined_length` as well as the
theorem in the [independent statement](../../ResiduesChallenge.lean)
and [solution](../../ResiduesSolution.lean). The deliberate
placeholder belongs to the statement only. The [log](residues-comparator.log)
records kernel acceptance by Lean default, NanoDa and con-ron.

## Written proofs with external checks

The [graph commit](https://github.com/Bropdrop/erdos64-lean/commit/ff34704ed1ed3c0e802eabae7a07e39bf2673dd2)
contains [packet 030](../../research/boundary030/README.md).
In a nonempty finite simple cubic graph of girth ten suppose
all ten-cycles cover each edge one to three times and at each
vertex miss some turn. If the graph joining ten-cycles with
exactly a three-edge path in common has maximum degree one,
there is a simple cycle of power-of-two length. The
[selection count](../../research/boundary030/selection/count.md)
also applies without that maximum degree bound, giving
$n+70\le24(U(S)+E(S))$ in each component in a failure.

The [replay](boundary030.json) records 17 tests and four direct
compiler commands. The drivers also compile helpers in temporary
directories. The 106 input hashes include the earlier packets
028 and 029. Each proof specifies its universe and coverage.
In particular, for the second set of double links the surviving
two links have opposite signs. A triangle with one doubled
side thus always has an eligible choice of that side, including
when the third block is flexible. The doubled-side calculation
precedes the 40-cycle reduction from 119 to 30 representatives.
The last square calculation uses six traversed spare marks
against five possible obstructions to lift from 56 to 64.
The graph proof depends on these external calculations and
the written arguments. Its hypotheses and conclusion have
not been checked by the residue comparator.

[Preservation](preservation.log), [004](replay004.json),
[022](five.log), [023](five-face.log), [024](boundary024.json),
[025](boundary025.json), [026](boundary026.json),
[027](boundary027.json), [028](boundary028.json) and
[029](boundary029.json) also passed. These checks retain their
original scopes and external assumptions.

Use `python3 verification/research030/check_records.py` to check
the archived digests, exits and inventories. Use the commands in
the record for fresh runs. The status revision is
[32f849e](https://github.com/Bropdrop/erdos64-lean/commit/32f849e1e3b9150dc56d80f2a15887a1b746845c).
