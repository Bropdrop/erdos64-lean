# Search design, prior to enumeration

Fix a Hamiltonian base square 01230. Its lift is a disjoint union of cycles
of lengths 4m with the colours increasing cyclically. If any m is 1, 2, 4 or
8, there is already a simple dyadic cycle. The unordered positive partitions
of 13 avoiding those parts are 13, 10+3, 7+6, 7+3+3 and 5+5+3. If a length-32
cycle is to be left allowed, add 8+5 to this list. Each remaining assignment
consists of a perfect matching between colours 0 and 2 and another between 1
and 3. Every partial matching can be extended at an arbitrary unmatched
vertex x only by choosing an unmatched vertex y of the opposite colour. An
existing simple path of length 3, 7 or 15 between them rejects this proposal,
since the new edge closes the path to a simple 4-, 8- or 16-cycle. No other
structural cuts are necessary. The bare square cycles supply an exhaustive
set of roots even for disconnected covers. No group classification is needed.

A proof tree records the chosen x at each state, then in increasing order
of available y an explicit simple path from x to y or a subtree reached by
adding xy. A path can use one bit per step, since x has degree two and later
steps never backtrack in a subcubic graph. An independent checker need only
reconstruct partial matchings, verify the chosen x, follow each path with a
visited set and count its length, reject any completion and check EOF. Large
witness streams can be generated per shard during replay with hashes kept in
the repository. Checkpoints can split by partition and initial chord choices.
A partial run establishes at most the refuted subtrees, never the remaining
universe.

## Root symmetry and checkpoints

We handle disconnected covers by applying the connected case to one of
their components, across every positive sheet count up to the bound. For
a single square-lift component choose a shortest chord measured by cyclic
distance and name its endpoints 0 and y in the forward direction with
y ≡ 2 mod 4, y ≤ 2d. Thus proposals of smaller cyclic distance can be
omitted. For multiple square-lift components choose one designated component
and a chord from it to another component (one exists by connectedness).
A simultaneous cyclic relabelling of base colours and rotations on the
components place the first endpoint at vertex 0 and the second at position
2 in its own component. Include each possible size of this second component.
If possible, designate a component with unique size to minimize cases.
Each partition and first chord defines one resumable shard. A certificate
node contains the chosen unmatched vertex (one byte), followed by a
little-endian unsigned 16-bit word per eligible partner in increasing order.
Zero announces a child. Positive words encode paths with the top set bit
at the path length and turn choices from the low bit upwards. Child nodes
then follow recursively in increasing partner order.

## Degree 16

Before starting degree 16, choose a square with positive-sign return
permutation. Such a square exists since each edge occurs twice across the
three Hamiltonian squares and reversing a permutation preserves its sign.
Its number of lifted cycles has the parity of d. This leaves exactly seven
partitions at d = 16, covered by eight rooted shards. Use this extra cut
only at d = 16. Regenerate the higher-degree streams on demand from code
and preserve SHA-256 hashes and independent checker counts per root.

## Larger degrees

For d > 16 retain the positive-sign square and additionally allow a C32
conclusion. Part 8 is then immediately excluded. Store four bytes rather
than two per branch to encode simple paths of length 31 by the same rule.
Keep the outer checkpoint structure and independent tree checker.

On the long-path shards, a target component which is free of all chords and
does not contain the chosen x may still rotate by multiples of four. Such
components of the same size can be exchanged while fixing x and every old
chord. Keep only the first y of the required colour among all such targets
of each size. This removes a large duplication on many-component shards.
Rebuild affected checkpoints after introducing this reduction.
