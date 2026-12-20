# Sharp circumference bounds at three and four attachments

Let C be a longest cycle of a finite simple graph with no simple cycle
of length a power of two at least four. Let K be a 2-connected subgraph
disjoint from C and of order greater than three. Call its vertices of
degree two **in K** ports. Suppose each port has an edge to C and we
can choose one such edge per port with all rim ends distinct.

| Number of ports | Order of K | Lower bound on the length of C |
|---:|---:|---:|
| 3 | at least 4 | **43** |
| 4 | 6 | **28** |
| 4 | 7 | **42** |
| 4 | at least 8 | **44** |

The first three bounds are attained under these local hypotheses.
For four ports and order at least ten, every gap between successive
chosen rim ends is at least eleven. That order threshold is sharp.
There is no maximum degree condition. The hypotheses allow other
edges from K or chords of C. All lengths count edges.

## Application to the two-deficit minimum

Use the [hypothetical minimum](CHECKPOINT.md). Every proper nonempty
induced subgraph has total positive deficit from degree three at least
three. A terminal-free component K outside a longest cycle with three
attaching edges has deficit at most three, hence exactly three.
For order above three it has no leaf, since peeling one would lower
the deficit, so has three ports and all three edges are needed by
different ports. The rim ends are distinct. Otherwise adjoining one
rim vertex with two or more incidences gives a proper subgraph with
deficit at most two. The component is 2-connected. If z were a cut
vertex take a component of K minus z containing at most one port.
If z has only one neighbor there, this component has deficit at most
two. Otherwise retain z with the component to get the same contradiction.

Thus the three-edge case of [SPACING.md](SPACING.md) improves from
37 to 43. The four-port bounds apply, for example, to a 2-connected
terminal-free component with exactly four attaching edges, four
degree-two ports and distinct rim ends. They do not handle arbitrary
four-edge cuts with repeated rim ends or cut vertices. Nothing here
forces such a component to exist.

## Local comparison and finite proof

For any two ports let d be the length of either rim arc between the
chosen ends. Every simple path of length p between the ports in K gives
a detour of length p+2. Replacing either rim arc, or closing along it,
shows

    p + 2 ≤ d,     p + 2 + d is not a power of two.

These restrictions persist on all subgraphs containing the ports.
Testing them may overlook cycles using two disjoint detours, which
are checked explicitly on the surviving small four-port regions.

Start from a cycle in K through two specified ports s,t, which exists
by 2-connectivity. It cannot be a triangle. Deleting the third vertex
would strand the two degree-two vertices away from the rest of K.
The two arc lengths i,j can be taken in nondecreasing order by
orienting that cycle. In the code s has label 0 and t has label i.

An ear joins distinct old vertices with new edges and fresh interior.
One edge is allowed at a missing adjacency. All current graphs stay
2-connected since adding such an ear preserves connection after any
one vertex deletion. If an old vertex still needs an incidence,
an ear starts there. A missing incidence to an old vertex works
directly. For an edge to a new vertex use connectivity of K minus
the start, stopping at first return to the old graph.
If all s,t paths have length at most k, every ear has length at
most k−2. Indeed its ends are distinct from the saturated ports s,t.
Two disjoint paths from s,t to the ends in some order exist in the
current graph by Menger's theorem. They have positive length, so
concatenating with the ear proves the bound.

The program enumerates every allowed pair of ends and ear length.
One numbering of its interior suffices, as no earlier choice has
used those vertices. An ear creates a dyadic cycle if and only if
its length plus some old simple path length between the ends is a
power of two. All path spectra are computed by DFS adding an unused
neighbor at each step. For endpoints present before an ear, a failed maximum-length test
stays failed when the proposed ear is lengthened, since a path using it
traverses it in full. When introducing the third port on an ear, only
overlength between the two original ports can trigger that pruning. A failed dyadic test alone never licenses skipping longer ears.

### Three ports

Assume circumference at most 42. Sort the three successive rim gaps
as a ≤ b ≤ c, each at least three, so a ≤ 14. Let s,t face gap a.
Then k = 12 suffices for all s,t paths. Try all initial cycles with
i,j ≤ 12. The third port is either on that cycle or is internal to
an ear of it. The latter follows from two disjoint connections from
the third port to distinct cycle vertices by the fan lemma. Try every
such ear of length 2 through 10 and every internal position.

Once all ports are present, test whether any of the 1,283 triples
with nonpower sum at most 42 satisfies both arc restrictions above
for **all** lengths of all three pairs. Both assignments of b,c
are allowed. It suffices to impose the upper bound p+2 ≤ d for the
successive gap only, since ignoring a bound just enlarges the search.
Both the gap and its complement are used in the dyadic test.

Every other vertex still of degree two needs an ear. Select one with
fewest surviving options and branch over all of them. An empty list
rules out the branch. No such degree-two vertex left would be an
unresolved graph and fails the run. The completed search visited
158,144 nodes including 6,923 initial graphs. The largest order at a
recursive visit was 39. Thus no completion exists, without an assumed order cutoff.

### Four ports

Choose two consecutive rim ends with smallest gap g, facing s,t.
If g ≥ 11 the circumference is at least 44. Otherwise g ≥ 3.
Gap three is impossible as all s,t paths would have length at most
one. For g from 4 to 10 use k = g−2. Test the gap comparison at
s,t, initially without the other two ports specified.

Besides s,t at most two vertices may remain degree two. Among current
degree-two vertices not already committed as ports, sort by available
ear count and then label. Whenever more remain than the available
port budget, branch on the first vertex in this list that gains an
edge. Earlier vertices are committed as final ports in that branch.
Try every ear at the chosen vertex avoiding the committed vertices.
If the list already fits the budget, record the graph and try **all**
further ears avoiding committed ports. This covers completions where
even a currently high vertex gains edges. The run fails if a graph
fitting the budget has order at least ten.

| g | Nodes | Largest order | Recorded rows |
|---:|---:|---:|---:|
| 4 | 0 | — | 0 |
| 5 | 2 | 6 | 0 |
| 6 | 11 | 7 | 4 |
| 7 | 55 | 11 | 17 |
| 8 | 55 | 11 | 17 |
| 9 | 1,796 | 21 | 9 |
| 10 | 38,417 | 25 | 18 |

There are 40,336 nodes. The 65 recorded rows all have exactly four
ports and order 6 through 9. Order below six is impossible also
directly. Order four gives a square. At order five the remaining
vertex has degree four by parity and removing it disconnects the graph.

For each row enumerate every nonpower circumference below the
claimed bound and at least 4g. Put s,t at positions 0,g in rim order.
Try both orders of the remaining ports, at all positions leaving
all three remaining gaps at least g. Of 12,776 placements, six survive
the local comparison on all six port pairs. In each of these, build
the entire rim with all four attachments. When inserting each edge
enumerate every simple path between its ends in the previous graph.
This counts every cycle at insertion of its last edge. All six
placements then fail by a dyadic cycle or a cycle longer than the rim.

## Controls and replay

The script checks 2-connectivity, port degrees and the complete
cycle test for the following examples. Edges and port orders are
in the function `controls` of [check_port_rims.py](check_port_rims.py).

| Order of K | Rim length | Attachment positions |
|---:|---:|---|
| 7 | 43 | 0, 14, 28 |
| 6 | 28 | 0, 7, 14, 21 |
| 7 | 42 | 0, 7, 20, 27 |
| 9 | 58 | 0, 10, 22, 39 |

These examples have many degree-two rim vertices. They are controls
for the local theorem only. Sharpness at order at least eight for
the four-port circumference bound is open here.

    build=$(mktemp -d)
    g++ -O3 -std=c++17 -Wall -Wextra -pedantic check_ports.cpp -o "$build/ports"
    python3 -I check_port_rims.py "$build/ports"

The [ear search](check_ports.cpp) aborts on an unresolved graph,
label exhaustion or depth exhaustion. Counts include repeated
isomorphic rows. This is a written and native computational argument
outside Lean, independent of the order-64 certificate.
