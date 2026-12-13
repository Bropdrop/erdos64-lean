# A sharp threshold for one straight circuit

In the [four-position system](README.md) on a simple graph of links,
take **one** prescribed straight circuit that visits a pentagon
twice. If the circuit has at most 16 links then the host contains
a simple dyadic cycle. Only the links of that circuit and the
pentagons it touches are needed. Conversely 17 links need not
suffice in isolation.

Together with the [switching theorem](README.md), **every failure
of the four-position theorem would require a circuit of at least
17 links visiting a pentagon twice**. It suffices to have a single
shorter repeated circuit, regardless of the lengths of all others.
In particular the dyadic conclusion holds whenever all prescribed
circuits have length at most 16, with no further restrictions on
their intersections.

## Coverage of the finite step

Each visited block occurs once or twice. If no two repeated blocks
occur in alternating order, the [pendant ring proof](PENDANT.md)
already gives the lower bound 17 in a failure. Otherwise use
[words.py](words.py). This is an external exhaustive arithmetic
check on projected circuits, independent of any graph database.

1. Write the $n$ successive blocks in cyclic order, omitting the
   final return. Each of the two gaps between visits to a repeated
   block has at least three links. A shorter gap would give a
   loop or parallel edges in the simple link graph, since no link
   is used twice. Thus $6\le n\le16$. Rotate to put a shortest
   such gap at indices $0,d$ with $3\le d\le\lfloor n/2\rfloor$.
   Ties are harmless. Label each block by the index of its first
   occurrence. We do not identify reversals.
2. Start with separate positions merged only at $0,d$. In increasing
   order, leave each unused index $i$ single or merge it with any
   unused $j>i$ whose two circular gaps are at least $d$. Reject a
   merge if the two vertices already share a neighbor. This would
   give duplicate links and further identifications cannot undo
   the defect. Conversely a duplicate edge must be detected when
   its last pair of endpoints is merged. This enumerates all
   necessary words. Retain those with two pairs $i<k<j<l$ where
   $i,j$ and $k,l$ are paired.
3. At a block visited once the turn within this system is straight.
   At a block visited twice each visit uses its own pair $12$ or
   $34$. Record a bit for each visit indicating which incident
   link occupies the preferred position 2 or 3. Side 0 is incoming
   and side 1 outgoing in the cyclic word. For bits $s,t$ in order
   of visits the code is $2s+t$. A turn between the visits is near
   exactly when it uses the two preferred sides. Swapping the names
   of the two pairs changes none of the tests.
4. A subinterval from a block to itself with no other repetition
   is straight in its interior. Its closing turn must be near,
   since one far turn forces a dyadic cycle. This fixes the two
   bits at that block. Check both orientations, including intervals
   wrapping around zero. Conflicting requirements preclude failure.
5. Enumerate simple rings on the links of the word, keeping each
   ring with its minimum vertex first and the smaller of its two
   neighbors second. The depth-first traversal forbids any second
   visit before closure. At each change of pair record the code
   required for a near turn. The number $f$ of unmet requirements
   is exactly the number of far turns. For each ring of order $m$
   test every total
   $3m+f+3x+y$ for $0\le x\le m-f$, $0\le y\le f$.
   Such a total is realized by a simple cycle in the original host
   by the [independent arc choices](../chains/README.md). If a
   witness is already fixed by the assigned bits, the rest are
   immaterial. Otherwise check all four choices at every unfixed
   repeated block, jointly across every ring.

The 36 rows indexed by $(n,d)$ contain 439,900 words including
438,998 alternating words. No alternating word with an assignment
avoids every witness. Run `python3 research/boundary020/four/words.py`
for all rows or append `--length 16 --gap 3` for one row. The
[packet replay](../../../evidence/replay_boundary020.py) archives
the counts and code hashes. No cutoff on the size of the host
graph enters this local theorem.

## Why a single circuit cannot force more

In the link graph take a five-cycle and attach two six-cycles,
one at each of two nonadjacent vertices of the five-cycle.
Use a fresh pentagon for each vertex and a fresh two-edge path
for each link. At a shared vertex assign positions $14$ to the
center and $23$ to the leaf. At each unshared vertex use $12$.
The prescribed pairing joins the three rings into a single
straight circuit of 17 links, repeating both shared pentagons.

A simple host cycle that uses links projects to a connected
even subgraph since each used link has a degree-two middle vertex.
It must take each of the three rings wholly or not at all by
evenness, starting with the leaves. When both a leaf and the
center are used, the shared pentagon must join the two ring
paths crosswise. Pairing $13,24$ is impossible with disjoint
arcs, while $14,23$ keeps the leaf separate. Thus $12,34$ is
forced, using both short edges. There are five possibilities.

* No links gives length five.
* A single leaf gives a multiple of three.
* The center alone gives lengths between 17 and 28.
* The center with one leaf gives lengths between 34 and 59.
* Both leaves with the center give only multiples of three.

The [direct check](seventeen.py) constructs the 92-vertex host
and lists all simple cycle lengths by depth-first traversal with
minimum start and ordered end neighbors. This graph has **58
vertices of degree two**. Its 13 singly visited pentagons each
use only two positions. It is a sharp control for a single circuit,
not a counterexample to the fully occupied four-position system
or the Erdős–Gyárfás conjecture.
