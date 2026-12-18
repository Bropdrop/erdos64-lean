# From one robust return to a spanning sequence

Local checkpoint 006 on `research/ozzy-unrestricted-001`. The base of
the cumulative patch is `961e597cb75ae1d762dbb2788ec79bf07c261990`.
The parent of the new work is `78dec666bfd1d93a50d7519a4b3318f626f1eb4e`.
The [packet inventory](README.md#packet-inventory) covers 048–061.

All graphs are finite and simple. A dyadic cycle has length a power
of two at least four. A dyadic path may also have length two. All
paths and cycles here are simple. The proofs concern arbitrary degrees.

## Hypothetical minimum and conclusions

Use the [packet 048 minimum](../boundary048/shift/README.md).
If an ordinary counterexample exists, there is a nonempty dyadic-free
graph with $D(H)=\sum_v(3-\deg_H v)_+\le2$. Minimize order $n$ among
**all** such graphs and then edge count. As in
[packet 007](../boundary007/rooted/README.md), this $H$ has precisely
two degree-two vertices $x,y$, called terminals. They are nonadjacent
and all their neighbors have degree three. Every other vertex has
degree at least three. We use $n>6$, e.g. by the
[earlier lower bound](../boundary012/parity/MINIMUM.md).
By minimality, every nonempty graph of order at most $n-1$ with
deficit at most two has a dyadic cycle. Nothing about the order-64
search is assumed.

1. **Spanning sequence.** Start with any vertex set $A$ containing
   $x,y$. While it is proper, forbid any one edge, even one with
   both ends outside $A$. There is a dyadic path avoiding that edge
   with distinct ends in $A$ and all interior vertices outside $A$.
   Add its interior to $A$. This always continues to all vertices.
   The forbidden edge can stay fixed or change at each step.
2. **Long first path.** If $x,y$ have no common neighbor, one may
   start from $\{x,y\}$ with an $x,y$ path of length $P\ge8$ a power
   of two, then begin the edge exclusions. No simultaneous long-path
   and first-edge exclusion is asserted. Each simple four-edge
   $x,y$ path, if present, shares its first or its last edge with
   every other such path. In particular there is one end edge
   meeting all four-edge paths when any exist.
3. **Common neighbor.** Otherwise there are a power-length $x,y$
   path of length at least four and an $x,y$ path of length $Q+2$
   for some power $Q\ge8$. The latter closes with the two-edge path
   via the common neighbor to form a $(Q+4)$-cycle in $H$.
   Thus in either case the completion $J=H+xy$ has an odd cycle
   through the prescribed edge of length at least nine, of the form
   $P+1$ in the disjoint case and $Q+3$ in the common case.

The crucial distinction for the original problem is that a path between
the terminals still lacks a second path to close it at the desired
length. In particular the completion edge is artificial. These
conditions do not establish the unrestricted conjecture.

## Proof of the spanning sequence

Let $K=V(H)-A$ be nonempty. Let $m$ be the cut size. The deficit of
$H[K]$ is at least three by minimality and at most $m$, since $K$
has no terminals. Thus $m\ge3$. In $H-e$, write $d$ for the deficit
charged just at $K$ using degrees in the **whole** remaining graph,
and $m'$ for the surviving cut size. Deleting an internal edge costs
at most two and keeps the cut intact. A cut edge costs at most one
and reduces $m$ by one. An edge in $A$ costs nothing. Hence
$$
 d+(3-m')_+\le2 .
$$
The [return lemma](DEVINE.md) applies since $|K|+1\le n-1$.
The forced path has length at least two so adds at least one new
vertex. There is no dependence on how the old set was reached.
A connected component of the remaining vertices can also be specified
for the next interior by applying the argument to just that component.
No edge joins it to any other component.

This reasoning applies locally too. In any graph with no dyadic cycle
and minimum degree at least three, a prescribed set of at most 32
remaining vertices can be exhausted by the same rule assuming
the auxiliary bound $D(33)$ of [Devine](DEVINE.md). More generally
the needed bound is $D(|K|+1)$ at the first step. The smaller-order
comparison in the hypothetical minimum supplies it directly.

## Proof of the long first path

Suppose the neighborhoods are disjoint. Consider two four-edge paths
$$
 x,a,m,b,y \qquad x,c,n',d,y
$$
with $a\ne c$ and $b\ne d$. The four contacts $a,b,c,d$ are
distinct. A shared middle $m=n'$ gives the square $x,a,m,c,x$.
If their interiors are disjoint they give an eight-cycle. The only
remaining possibility, up to exchanging paths, is that $m$ is $c$
or $d$. It is then cubic. Its neighbors $a,b$ and its own terminal
use all three slots, so $n'$ equals $a$ or $b$. The latter middle
is likewise a saturated cubic vertex. In the set of six vertices
$x,y,a,b,c,d$, both terminals and both middles have no outgoing
edge. Each remaining contact has at most one. The complement is
nonempty and has deficit at most two, impossible.

Thus the pairs of first and last edges of four-edge paths all agree
pairwise in some coordinate. If two differ in their first coordinate,
their common last coordinate must occur in every pair. Otherwise the
first coordinate is constant. Forbid this common edge in step 1,
or any edge if there are no four-edge paths. No length two is
possible and length four is blocked, proving the claim. This
improves the [separate first and last prescriptions](../boundary007/rooted/ROUTES.md)
to a length bound under disjoint neighborhoods.

## When the terminals share a neighbor

There is a unique common neighbor $z$ by square exclusion. Write
$u,v,c$ for the other neighbor of $x$, the other neighbor of $y$
and the third neighbor of $z$ respectively. Delete $x,y,z$. The
remaining graph $F$ has deficit at most three, hence exactly three.
It has no leaf, as peeling one would lower the deficit to at most
two while leaving a nonempty graph. Therefore $u,v,c$ are distinct
degree-two vertices. The two repairs in [SPACING.md](SPACING.md#two-independent-repairs)
require only $|F|>3$, $D(F)=3$ and $|F|+1<n$. At the pair $u,v$
they supply lengths $P-2$ and $Q$ in $F$, for powers $P,Q\ge4$.
Appending $xu,vy$ gives lengths $P,Q+2$. The old four-edge route
$u,x,z,y,v$ rules out $Q=4$.

There is one further restriction if all dyadic terminal paths have
length below eight. Necessarily $P=4$. Write the resulting path as
$x,u,m,v,y$. Its middle $m$ is cubic. Indeed identify $x,y$ to one
vertex, simplifying the duplicate incidence to $z$. Only $z$ now
has deficit one. If $m$ were high, deleting $um$ would raise total
deficit by just one. A forced dyadic cycle opens at the merged vertex
to a dyadic terminal path of length at least four avoiding $um$.
It cannot have length four. Any such path using $z$ would give a
square via the other terminal edge at $z$, and without $z$ it needs
a second common neighbor of $u,v$, also a square. Thus the only
unresolved short case in this argument has a hexagon with both
terminals and four cubic vertices.

## Further checks on outside components

* [SPACING.md](SPACING.md) gives a gap of at least nine along a
  longest cycle or a longest path between prescribed ends at any
  pair of distinct degree-two ports of an exterior graph of deficit
  three and order above three. The finite ear extension test raises
  this to twelve, attained locally on a 46-cycle. A terminal-free
  component of that order attached to a longest cycle by exactly
  three edges forces circumference at least 37. A four-port example
  with a longest 28-cycle refutes the direct local extension.
* [RETURN_PACKING.md](RETURN_PACKING.md) counts choices at one
  fixed power length across disjoint regions. On $t\ge5$ old
  positions there are at most $2t-4$ units, counting each region
  with a return once and each whose possible pairs contain an odd
  cycle twice. The paths within one region may intersect. In
  particular each terminal-free three-edge component must contribute
  at least two units across the levels by the deletion lemma.

One concrete remaining task is to control the **order of the ends**
of these paths on an already constructed path. If an outside return
of length $R$ spans a segment of length $2^j-R>0$, their union
is a forbidden cycle. Counting possible pairs and proving lower
bounds on their spacing still allow all such lengths to be missed.

## Verification

[SpanningReturns.lean](SpanningReturns.lean) proves
`OzzyReturn.avoid_one` and `OzzyReturn.spanning`, including the cut
budget and strict growth. [LongReturn.lean](LongReturn.lean) proves
`OzzyReturn.long_terminal` for arbitrary finite vertex sets, with
the degree, size, avoidance and smaller-order hypotheses explicit.
The application to the hypothetical minimum uses the written
reduction. The common-neighbor case and the two outside-component
notes are written or computer-assisted proofs outside Lean.

After the [Lean setup](DEVINE.md#replay) with the Devine modules on
`LEAN_PATH`, let `d` be this directory. The repository entry point
does not include these standalone files.

    python3 scripts/verify_lean.py --fetch-cache
    cd "$d"
    build=$(mktemp -d)
    export LEAN_PATH="$build:$LEAN_PATH"
    lean -o "$build/DevineReturn.olean" DevineReturn.lean
    lean -o "$build/SpanningReturns.olean" SpanningReturns.lean
    lean -o "$build/LongReturn.olean" LongReturn.lean
    printf 'import LongReturn\n#print axioms OzzyReturn.avoid_one\n#print axioms OzzyReturn.spanning\n#print axioms OzzyReturn.long_terminal\n' | lean --stdin
    python3 -I check_growth.py
    python3 -I check_spacing.py
    g++ -O3 -Wall -Wextra -std=c++17 check_gaps.cpp -o "$build/check_gaps"
    "$build/check_gaps"
    python3 -I check_packing.py

[check_growth.py](check_growth.py) tests all 37,771 connected sets
of size 1–9 across four 24-vertex packet 004 bases. There are
282,514 single internal and 350,347 single boundary deletions.
The bases have 16-cycles, but no 4- or 8-cycles, so every tested
set plus one old vertex meets the local cycle exclusion. The program
also tests all ten possible middle overlap patterns of a pair of
four-edge paths with four distinct contacts. Two give forbidden
cycles, four exceed the degree bound and four have the small cut.

Two controls are useful. In the seven-vertex bead of
[packet 007](../boundary007/controls/README.md), $v,w$ have
disjoint neighborhoods and the three four-edge paths
$vabdw,vcabw,vcudw$ have no common edge. No longer dyadic path
fits. The third terminal makes the deficit three. Thus even survival
of every single-edge deletion alone is insufficient. For the second
control take a triangle with a distinct outside leaf at each vertex.
All three inside vertices are cubic. Deleting two triangle edges
leaves just a length-three path between the only two connected
leaves. An arbitrary **second** interior deletion is untenable.

## Continuing the through-64 replay

The [previous audit](DEVINE.md) records the source, stream hashes,
build and partial run. [resume_devine.py](resume_devine.py) resumes
that exact subset on a Linux host with a combined `certificate.zip`
and `cert/` under the selected work directory. For a fresh full-size
extraction, generate the initial checked rows with
`python3 -I "$d/sample_devine.py" "$work/cert" --receipts "$work/receipts.txt"`.
The list-only option cannot create receipts. Here the previous
599 receipts already exist, with the SHA-256 recorded in DEVINE.md.

    work=/workspace/devine64
    python3 -I "$d/resume_devine.py" "$work" --status
    python3 -I "$d/resume_devine.py" "$work" --start
    tail "$work/resume64/log"

Use `--run` for foreground execution instead. An exclusive worker
lock prevents duplicate replays. The script checks the pinned
driver, source, ordinary report and previous receipt hashes. It
streams individual tagged rows into a bounded queue, invoking
the unchanged upstream per-tree reader and checking its full
receipt and hash. Completed rows are recorded by atomic rename
and bound to the same binary hash on restart. The archive and
initial receipt history are trusted local inputs after the prior
integrity and selection checks. A fresh machine should rebuild
the reader from source and run the data checks before replay.
A stopped worker may repeat a partial row after restart. Status
measures accepted trees, not time remaining. No full native run
or formal proof of the search is claimed in this checkpoint.
