# Packet 012 · When does the graph supply compatible choices?

A dyadic cycle is a simple cycle of length $2^k$ for $k\ge2$.
Write a given length as $mM$ with $m$ odd and $M=2^s$.
Uniform doubling cannot lower $m$. This packet identifies where
there is enough freedom to change the odd part, and how a
hypothetical failure would have to restrict the available changes.

## Lean results

[The independent statements](../../DescentChallenge.lean) give
the precise hypotheses of the nine results compared with
[the solution](../../DescentSolution.lean). The [arithmetic proof](ARITHMETIC.md)
explains the three subset-sum results. The graph results apply to
simple graphs on a type, without a degree or finiteness restriction.

* [DetourRing](../../Erdos64/DetourRing.lean) specifies a cyclic list
  of paths with fixed junctions. A vertex before the last vertex
  of a path must have that path's index as its tag. The last
  vertex belongs to the next path. Thus choices from different
  indices cannot repeat a vertex before the final return. Each
  choice is a positive length simple path and the sum of the
  shorter lengths is at least three. The proof obtains a Mathlib
  simple cycle of the exact selected length.
* [Descent](../../Erdos64/OddDescent.lean) allows strict shortenings
  $d_i$ divisible by weights $u_i$ that are powers of two. If
  $\sum u_i\ge M$, some choice gives a simple cycle of length
  $qM$ with $1\le q<m$. For $m=3$ it is dyadic.
* [Signed changes](../../Erdos64/SignedDetours.lean) use weights
  $u_i$ equal to the largest power of two dividing each nonzero
  change. With $u_i\le M$ and total at least $2M-1$, some
  selection of weight below $2M$ gives a cycle length divisible
  by $2M$. Starting at $3M$, if increases are at most $3u_i$,
  the result is dyadic or has length $6M$. The latter is excluded
  by choosing a longest cycle of odd part three. A separate test
  starts at any length and uses total weight $M-1$ and a sum of
  longer lengths strictly below $3M$.

## Graph arguments outside Lean

1. [Arc coverage](COVERAGE.md) turns overlap into a choice of
   simultaneous shortenings. On a $3M$-cycle, chord arcs with
   power-of-two savings that miss at most two vertices suffice.
   Three missed vertices can fail without a degree restriction.
   [Using both crossing chords](CROSSING.md) gives the
   [sharp bound](CROSSING_LOG.md) $2M+2s-12$ for the coverage
   of arcs saving powers of two of at least four, when $M\ge8$
   and $m\ge3$ is the minimum odd part in the graph.
2. [Forcing from actual contacts](FORCING.md) combines these
   methods with [certified path lengths](contacts/README.md).
   If each vertex of a $3M$-cycle has a chord of span two through
   nine or one more than a power of two, a dyadic cycle exists.
   The result includes a lower bound on the number of exceptional
   vertices on every cycle of minimum odd part in a failure.
3. [Linked twelve-cycles](block/README.md) allow triangles in the
   graph of blocks and some parallel links. In particular a
   spanning twelve-cycle factor at girth at least twelve and total
   deficit at most one forces a dyadic cycle.
4. [Incidence selection](parity/TWO_DEFICITS.md) allows total
   deficit at most two in the smaller graph. In a
   [minimum with this allowance](parity/MINIMUM.md), no one
   vertex and no two edges meet all odd cycles. This holds for
   arbitrary degrees. [Packing](parity/PACKING.md) and
   [rotations of a longest path](bridges/README.md) give
   additional obstructions. This minimum is taken across a
   larger class than the one-deficit minimum.
5. [A probabilistic construction](parity/RANDOM.md) rules out
   forcing suitable local detours around the only short cycle
   from cubicity, edge connectivity and avoidance of dyadic lengths
   up to any fixed cutoff alone. The examples contain a longer
   dyadic cycle.

Run the following from the repository root with Python 3 and a
C++17 compiler.

    python3 evidence/replay_boundary012.py --output /tmp/boundary012.json

The replay regenerates all 35 short-chord certificates, the
twelve-cycle calculations and the binary line enumeration. The
written coverage arguments explain which configurations they
exhaust. The replay records commands, exit codes, outputs and
source hashes. The [verification archive](../../verification/research013/README.md)
separates this evidence from the Lean proofs. None of these results
settles the general conjecture.
