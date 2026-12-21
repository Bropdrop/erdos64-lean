# Packet 042 covers through 34 sheets

**Computer-assisted conclusion, pending review.** Every permutation cover
of the pinned Packet 042 control on 1 through 34 sheets contains a simple
cycle of length 32, 64, 128 or 256. This includes the 3,498- and
3,604-vertex cases. No connectivity or group hypothesis is imposed.

The [exact theta](../CONTROL_THETA16.md) gives either a 32-cycle from
a parallel pair or a simple cubic bipartite graph on 2d branch vertices.
A simple cycle in the latter expands by a factor of 16. The argument
below supplies the finite input required by
[through34](../ControlTheta16.lean). It uses two new searches from
scratch, with an additional check against [Yihan Zhuge's deposited
proof streams](https://zenodo.org/records/21981786). This settles only
the indicated cover family and degree range.

## Finite input and the case without a 6-cycle

Take one connected component of a nonempty simple cubic bipartite graph
of order at most 68. Both sides have the same size v ≤ 34 by counting
edges. Call their vertices points and lines. A line has three points.
In the absence of a 4-cycle any two points share at most one line.
Assume there is no 4-, 8- or 16-cycle.

Suppose first that there is no 6-cycle either. The nonbacktracking
tree to distance four from any point embeds injectively. A repeated
vertex on one path or a collision of two different paths would give
a cycle of length at most eight. Its levels have sizes 1, 3, 6, 12, 24.
Thus there are 31 tree points and 15 tree lines. The 24 frontier points
are divided into three branches of eight, one for each first line.
In each branch its two depth-two children each have four frontier
descendants.

There are v − 15 lines outside the tree. They can only meet frontier
points or the v − 31 outside points, since the other points are full.
At most 3(v − 31) such lines meet outside points. At least

    v − 15 − 3(v − 31) = 78 − 2v ≥ 10

meet only frontier points. Call their set S. No line in S can use
two points of the same branch. Their tree path has length at most six,
so that line would close a 4-, 6- or 8-cycle. Each line in S therefore
uses one point of each branch.

Consider just two branches. In each, assign a bit to a line of S by
which depth-two child contains its chosen point. Each bit value occurs
at most eight times in a branch, since the four frontier descendants
each have two spare incidences. Choose two lines differing in the first
bit. If they agree in the second bit, choose a third line with the
opposite second bit. It differs from at least one of the first two
in the first bit as well. This gives two lines differing in both bits.
In each branch the two chosen points are at tree distance six via
the branch root. Adding the two incidences gives an eight-edge path
between the two outside lines. Its interior lies wholly in that branch.
The two paths form a simple 16-cycle, a contradiction.

This replaces the external girth-10 cage result used in the deposit.
[NoSix.lean](NoSix.lean) checks the counting and simple-cycle construction
given the two branches, cardinality inequality and bit capacities.
The extraction of those data from the graph is the written argument above.

## Exhaustion in the presence of a 6-cycle

Use the triangle normalization and labeling framework of [Julius
Tranquilli](https://github.com/jtranq/erdos-gyarfas-cubic-bipartite/tree/67adc92d31d5d1edfbd0a7b845dc232e31c412cd)
and [Yihan Zhuge](https://doi.org/10.5281/zenodo.21981786).
The three cycle points may be labeled 0,1,2. Pair uniqueness forces
three distinct outside points in the three lines 013, 124, 025.
The third line at 0 can contain only 4 among the other labeled points.
Hence its two possible normalized forms are 046 and 067.

Maintain a partial labeling of any target component. At each step
process the least introduced point p of degree below three. All lower
points are saturated. A missing line through p must have form p,q,r
with p < q < r. For a fixed p the remaining lines use disjoint pairs
of other points. If any of their partners are already labeled, choose
the line using the least such label. Otherwise choose any remaining
line. Give new partners the next consecutive labels on first occurrence.
This gives increasing q at fixed p. Newly labeled partners cannot
occur in another line through p, so no future choice disrupts the order.
At the root p = 1 the preinstalled line 124 precedes all remaining
choices because 0,2,3,4 have already occurred with 1. Later processing
moves to a fresh minimum with no preinstalled line of that minimum.

For m introduced points the possibilities are two old labels, one old
label and m, or m and m+1. The [independent enumerator](audit.cpp)
scans precisely these cases. Saturated points and repeated pairs cannot
belong to the target branch. A new line with a simple old incidence
path of 6 or 14 edges between any two of its points would close an
8- or 16-cycle. The path search keeps separate visited masks for
points and lines, and records reachable endpoints at three and seven
point-to-point steps. Every rejection has a concrete simple path.
The original verifier uses supplied witnesses instead of this path search.

All introduced points becoming saturated is checked before the line
limit and terminates the proof with an error if a completion is found.
Remaining unintroduced points at such a state cannot be connected
to the component. A target of side v has exactly v lines, so a cap
at least v cannot cut off its branch. These facts also justify using
the streams for smaller sizes and disconnected graphs componentwise.

### Results

| Side cap | Root | States | Proposals | Repeated pairs | C8 | C16 | Completions |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 33 | 046 | 12,377 | 1,417,878 | 86,955 | 737,586 | 580,961 | 0 |
| 33 | 067 | 126,017 | 14,700,719 | 858,762 | 9,284,478 | 4,431,463 | 0 |
| 34 | 046 | 23,143 | 2,972,750 | 180,011 | 1,424,785 | 1,344,812 | 0 |
| 34 | 067 | 202,602 | 25,227,209 | 1,432,521 | 15,207,779 | 8,384,308 | 0 |

In each row the remaining proposals equal states minus one. The two
caps were run separately with no proof files. Both cap-34 roots also
matched every recorded decision, witness, header count and stream end.
The maximum point count reached the specified cap in all four runs.
The maximum line counts in row order were 22, 23, 23 and 24. The reader
requires the exact 34/1 and 34/2 headers with both cycle flags enabled.
It checks distinct line indices and every consecutive intersection,
including both incidences with the proposed line, for distinct points.

As a positive control disabling both longer-cycle tests at cap seven
on root 046 admits exactly one Fano completion. For the negative
controls both readers must reject all seven mutations of orbit 1.
These change the cap to 35, repeat a C8 line or a C16 line, replace an
expansion tag, alter the header state count, truncate 17 bytes or append
a byte. [replay.py](replay.py) checks the diagnostics and exit codes.

## Archive audit and replay

Zhuge's version 1.0.0 archive is 3,539,077 bytes. The public Zenodo
download matched MD5 `f20ff7c299ccd75968f9eeb96982c8d8` and has SHA-256
`b522b84b2b3326d156e2f00238f4f1f6290ff87102c419f1399684cd948603de`.

**The unmodified archive fails its own preflight.** Of 46 manifest
entries 45 match, including the verifier source and both streams.
Only `build/verify_cert_v34` differs. Its actual SHA-256 is
`de9d5c9a73f79235cf812b71dbdca0498f3ac459efb30f85fcdb1dc3cd868367`.
The expected digest
`dbdb643bad3d3da435a42c62d4305afe0bce765b1dc3a4ec4c224e48524fe2f4`
matches the included `binaries/verify_cert_v34`. In a temporary copy
the replay confirms the failure, copies that duplicate into the build
slot, then runs the unmodified `bash VERIFY_ARTIFACT.sh`. It passes all
46 checks and recompiles before execution. No shipped executable is run.
The source, certificate streams, script and manifest are unchanged.

From the repository root, run the following using Python 3.10+, Bash,
g++ with C++17, gzip and GNU coreutils. Only the first two Python calls
are needed for the fresh searches and base check. The ZIP and payload
commands are alternatives.

```sh
p=research/ozzy-unrestricted-001
python3 -I "$p/check_control_theta.py"
python3 -I "$p/cap34/replay.py"
python3 -I "$p/cap34/replay.py" /path/to/erdos-gyarfas-cubic-bipartite-70-bound-1.0.0.zip
python3 -I "$p/cap34/replay.py" /path/to/payload
lake build ThetaParallel
lake env lean "$p/ControlTheta16.lean"
lake env lean "$p/cap34/NoSix.lean"
```

The optional evidence payload holds only the pinned verifier source,
two compressed streams and license notices. It compiles the same reader
directly and runs both readers and all controls. The complete archive
is necessary to reproduce the preflight discrepancy. For a separate
undefined-behavior check compile `audit.cpp` with `-O2 -std=c++17
-fsanitize=undefined -fno-sanitize-recover=all` and run modes `positive`,
`33` and `34 orbit1.bin orbit2.bin` using the decompressed streams.

## Scope of verification

The [Ducoffe–Dumitru order-66 receipt](https://github.com/bogdan27182/eg-paper/blob/21c1fb441d51df9822b70211258907bae52ad82d/results/bipartite/E3_n66.json)
records 202,884.81 seconds. [Section 5.7](https://arxiv.org/html/2609.28594v1#S5.SS7)
explains that a solver rerun is required. We did not rerun that search
and use no claim from it in the proof.

The native enumeration and the written reductions remain outside Lean.
The full finite bound is an explicit premise of the kernel-checked
cover transfer. The two native readers share a mathematical schedule
and have different implementations. This audit has no conclusion for
arbitrary 35-sheet covers, other bases without the requisite subdivision
or the unrestricted Erdős–Gyárfás conjecture.
