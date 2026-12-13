# When neighboring ten-cycles cannot all attain four

This work continues from `d9be06a8fdafd9961f4b8db2bbb3e36aebea8b7e`.
Erdős 64 is still open. All paths and cycles used as witnesses
are simple. A dyadic cycle has length a power of two at least four.

## A local contradiction and a global count

In a finite simple cubic graph of girth ten avoiding 16- and
32-cycles, call each ten-cycle a face. Count a turn, an unordered
pair of incident edges, as missing if no face contains it. Put
$U$ equal to the number missing in the graph of order $n$.

1. **Every face is within two steps of one with at least five
   missing turns centered on it.** A step moves between two faces
   that intersect. The [census](census/README.md) starts from the
   earlier lower bound of four. The 214 possible local descriptions
   for equality require four different centers. Insisting on equality
   at nearby faces [leaves 66 cases](adjacent/README.md) after two
   rounds. Each has a vertex on a neighboring face whose third edge
   cannot lie on any face. This puts two missing turns at that
   vertex, a contradiction.
2. **$46U\ge15n$.** The [integer proof](charge/README.md) counts
   which entries in a table of face multiplicities can increase
   on passing to a cubic extension. It improves $2861U\ge729n$
   and is valid for arbitrary order. No minimality is used in
   either result. Both are computer-assisted.

In the cubic branch of a [one-deficit minimum](../../docs/TERMINAL_SELECTION.md)
at this girth, all $U$ turns $x,v,y$ require simple exterior
$x,y$ paths of lengths $P-1$ and $Q$ for powers $P,Q\ge16$
by [deletion and repair](../boundary022/README.md). There must be
at least $\lceil5n/46\rceil$ different centers. The [two-pair
alternative](../boundary024/surgery/README.md) applies on at least
$\lceil15n/92\rceil$ edges, since each missing turn uses two
edges and each edge receives at most four such uses.

## How much compatibility is forced?

* [Repair of a whole star](surgery/README.md) works at every vertex
  of a cubic one-deficit minimum of girth at least ten. It forces
  a four-edge path common to both witness types or one of four
  specified cycle configurations. In the absence of two ten-cycles
  meeting just in an incident edge and its endpoints, at least two
  distinct cycles through the center have lengths $Q+2\ge18$.
* [The return intersection theorem](overlap/PREFIX.md) concerns a
  subcubic graph of girth ten avoiding lengths 16, 32 and 64, with
  every vertex on a chosen face cubic. Suppose all twenty exterior
  turns on the face can be served by pairs of returns along common
  intervals, closing to 17 and either 10 or 18. Then some returns
  at four distinct endpoints meet outside the face, or returns at
  just one common endpoint meet again after they diverge. Both
  conclusions concern different intervals. Requiring cleanly
  separated returns everywhere is inconsistent at these scales.
* [The control family](control/README.md) passes **all 384**
  two-pair repairs on its cubic-cubic edges, with the powers
  required for some repairs arbitrarily large. Every missing turn
  has both witnesses at a common power. The examples have
  $P+Q+1$ vertices of degree two, for arbitrary powers
  $64\le P<Q$. They refute a local inference without the full
  minimum-degree condition.
* [Projection and selection](projection/README.md) classify the
  possible repeated paths in a doubled 16-cycle in girth ten.
  There are at most three, each requiring a different short odd
  cycle. The support of a binary adjacency solution can be chosen
  to exclude a prescribed odd cycle from every projected interval.
  This forces length at least 32 in some smaller two-step graph
  when there is at most one 11-, 13- or 15-cycle in the host in
  total. A simple projection at the larger scale is still needed.

## A theorem checked in Lean

[`Erdos64.joint_exit`](../../Erdos64/JointExit.lean) strengthens
[the all-pairs result](../boundary024/exits/README.md) by removing
the girth hypothesis. Let $G$ be a finite simple graph with
minimum degree at least three, no dyadic cycle, and
`OneDeficitBound (Fintype.card V)`. This last hypothesis requires
a dyadic cycle in **every** smaller nonempty finite simple graph
of total degree deficit at most one. For every two distinct
vertices there are simple paths between them of lengths $2^k,2^l$
with $k\ge2,l\ge1$ that differ both in their first edges and
in their last edges.

Remove both endpoints. Two common neighbors would have given
a square, so there is at most one. Join a fresh vertex to the
surviving neighbors, omitting one specified contact if there
is no common neighbor. At most one unit of degree deficit remains
and the fresh vertex has at least three neighbors, even when the
old endpoints were adjacent. Open the forced cycle at the new
vertex. Its two contacts cannot both come from either original
endpoint, since restoring just that endpoint would give a dyadic
cycle. Thus the opened path attaches to the two different
endpoints, avoiding any common neighbor as a contact. When a
common neighbor exists use the two-step path through it as the
other path. Otherwise vary the omission. If a second path changes
the first edge only and a third changes the last edge only,
these two paths differ at both ends.

The [independent specification](../../ExitChallenge.lean) and
[solution](../../ExitSolution.lean) have their own comparison.
The other results in this packet are written proofs and external
finite checks. Run at the repository root

~~~sh
python3 scripts/verify_lean.py --fetch-cache
python3 scripts/verify_comparator.py --target exit
python3 evidence/replay_boundary024.py
python3 evidence/replay_boundary025.py
~~~

The joint conditions still allow longer powers, repeated meetings,
and faces with five or more misses. No upper bound below $15n/46$
for the number of missing turns in a minimum is proved here.
