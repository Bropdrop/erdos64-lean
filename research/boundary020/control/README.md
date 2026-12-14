# Two assigned positions per hub do not suffice

The [shared-hub theorem](../HUBS.md) requires that every chosen hub
touch **two different blocks**. Requiring two assigned positions
at each hub, even exactly two, is weaker. Here are connected examples
showing the distinction. They also give controls for the missing
positions question. These examples have vertices of degree two and
are not counterexamples to Erdős 64.

## A ring of pairs

For $s=19\cdot 2^k$, $k\ge0$, take $s$ pairs of pentagons $A_i,B_i$.
Number the positions around each pentagon 0 through 4. Use a new
vertex as a hub for each of the following unordered pairs of positions,
joining it just to the two positions indicated. Indices are cyclic
modulo $s$.

* In each pentagon join positions 0 and 1 through a private hub.
* In each pair join $A_i(2)$ to $B_i(3)$ and $A_i(3)$ to $B_i(2)$
  through two different hubs.
* Join $B_i(4)$ to $A_{i+1}(4)$ through one hub.

There are no other edges. Every position has degree three and every
hub degree two. On each pentagon three positions go to hubs shared
with other blocks. The other two are on the same private hub. Even
the graph on pentagons using only links between blocks is connected
and bridgeless.

**No simple cycle has dyadic length.** A cycle using a link
between consecutive pairs must use all $s$ such links. Indeed the
cut of each pair (including its internal hubs) consists of two edges
and a cycle uses an even number of them. A hub of degree two cannot
be traversed partway. Within each pair the cycle then uses a simple
path from $A_i(4)$ to $B_i(4)$. It must cross between the two
pentagons an odd number of times, hence exactly once since there
are only two links between them.

One turn in this pair is near and one far because positions 2
and 3 have been interchanged by the links. Count one outgoing
two-edge link at each turn. The near turn between 4 and 3 contributes
3, 6 or 7 edges. The far turn between 4 and 2 contributes 4, 5 or 6.
In each case only the longer arc can use the private detour, adding
one. Therefore the total per pair ranges from 7 through 13. All
these totals are attainable independently. The full cycle length
lies in
$$
      [7s,13s]=[133\cdot 2^k,247\cdot 2^k]
          \subset (128\cdot 2^k,256\cdot 2^k).
$$

A cycle avoiding the links between pairs lies within one pair.
Inside a pentagon with its private hub the only lengths are 3, 5
and 6. A cycle crossing between the two pentagons uses both links
and turns between 2 and 3 at each. Its lengths are the sums of two
terms from $\{3,6,7\}$, none dyadic. This exhausts simple cycles.

## Removing private hubs

Alternatively remove **all** the private hubs and use
$s=5\cdot2^k$. Positions 0 and 1 are now unassigned. Every
remaining hub touches two blocks. The same proof works with 3 or
6 for the near turn, 4 or 5 for the far one. Each pair contributes
between 7 and 11 and the resulting interval is strictly between
$32\cdot2^k$ and $64\cdot2^k$. The local cycles are a subset of
those above. Thus allowing two consecutive missing positions in
every block can fail, with parallel links allowed. This example
does not decide the case of one missing position per block.

## Replay

Run `python3 research/boundary020/control/check.py`. The checker
constructs both graphs for $k=0$, checks the incidences and degrees,
and independently enumerates all simple cycles and terminal paths
in one pair by a visited-vertex traversal. It adds all attainable
lengths around the ring by exact sumsets. The cut argument above
gives completeness and proves the infinite families.
