# Prescribed routing through eight marks

**Theorem.** In a finite loopless multigraph choose between two
and eight marked vertices, including one root of degree four or
five. All other marks have degree four and all unmarked vertices
have degree at most three. Suppose every cut separating marks has
size at least four. Require every cut separating the root from **all**
other marks to have size at least the root degree. At the
root select any two or four incidences and any perfect matching
of the selected incidences. There is one closed trail through
every mark using exactly those root incidences, with the matched
turns. The numbers of unmarked vertices and parallel edges
are unrestricted.

## Reduction and finite universe

Use [the corrected root condition and reduction](../sparse/ROOT.md)
together with [packet 050's reduction](../../boundary050/ports/REDUCTION.md)
for this assertion, choosing a minimum failure within
the mark bound. The cases through three marks are resolved there.
Write $n$ for the number of marks and $t=n-1$ for the root.
It suffices to check the following rooted hypergraphs on
$0,\ldots,t$ for $4\le n\le8$.

* A simple graph of pairs and a multiset of triples on distinct
  marks give total degree four at every nonroot and $d=4$ or
  $5$ at $t$. Each triple copy represents a fresh cubic center
  joined to its three members.
* Every partition into two classes each of size at least two
  has at least six hyperedges meeting both classes. In particular,
  if a pair $i,j$ occurs as $p$ direct edges and in $h$ triples,
  its cut has size $d_i+d_j-2p-h\ge6$.
* If two triples share two nonroot marks then they are identical.
* When $d=5$ at least one incident edge is direct. The last part
  of the cited reduction shows that all omitted root incidences
  are direct in a minimum failure, and at least one is omitted.
  We check every prescription on each retained hypergraph.

These reductions can change the root degree. Both degrees must
be tested even for the original degree-four question.

## Certificate

Each row of `rooted-N.txt` lists $d$, the pairs, the triples,
and the witnesses for this root in order. Edges are sorted
lexicographically within each size, and within each edge the
single-digit labels are strictly increasing. Each list is
concatenated with no separators, or a dash when empty.
The graph edges start at index zero with the direct pairs.
Then each triple in order contributes three spokes in ascending
order of their marked endpoint, using separate centers even
for identical triples.

A witness is a hexadecimal mask of graph edges with edge zero
the least significant bit. Fields of masks use dots as separators.
Order the root edges by index. First list all two-edge choices
lexicographically, then all four-edge choices lexicographically,
with the three matchings of each quadruple in order of the
partner of its least edge. This gives nine masks at degree four
and twenty-five at degree five. The verifier checks the root use
exactly, splitting a four-edge choice into separate degree-two
vertices for its two turns. All marks must be visited, all
degrees even and the support connected after splitting. Hence
one Euler circuit realizes the prescription upon identifying
the two root copies. There is no simplicity or length conclusion
from the trail alone.

## Independent coverage check

Enumerate the entire multiset of incident pairs and triples
at the root first. Reject invalid pair cuts and take one root
pattern per orbit under all permutations fixing $t$. At each
such pattern complete the hypergraph recursively. For the least
mark of positive residual degree, take **all** remaining incident
edges there in nondecreasing order, pairs and triples together.
A further edge at that mark can use only larger nonroot labels
of positive residual degree. Reject degree overflow, repeated
direct edges, forbidden co-occurrences of nonroot pairs and
insufficient pair cut size. Also reject any residual degree
larger than the number of **other** marks still needing edges.
Indeed different remaining hyperedges at a vertex cannot share
another nonroot mark except for identical triples. Those occur
at most twice, using two other marks for two copies. Thus none
of these rejections can be repaired by further additions.

When all degrees are filled, check the remaining cuts. The
verifier accumulates each such cut size in a separate byte of
a Python integer, starting with 122 in each byte and adding
one per crossing edge. There are at most 16 hyperedges since
the degree sum is at most 33. Therefore there is no carry, and
all high bits are set exactly when each size is at least six.
This includes every labeled completion of the chosen pattern
exactly once since every completion determines its ordered
list at each mark.

Independently verify each certificate row and take every image
under permutations fixing the root that gives the chosen pattern.
The resulting set of labeled completions must agree exactly with
that reached by the recursion. The other root patterns are
covered by transport. Relabeling the marks extends to a graph
isomorphism by matching repeated triple copies in order. It
transports all prescriptions, since each incidence, including
those from repeated triples, is distinguished in the witness test.
The number of fully labeled hypergraphs with the root fixed is
the sum, over pattern representatives, of the number of their
completions times the number of distinct images of the pattern.

The verifier reads the tables directly and imports no generator code. The generator enumerates
nonroot direct graphs first, then root attachments and admissible
triples. It seeks witnesses among symmetric differences of
fundamental cycles, as in the
[earlier generator](../../boundary050/ports/FINITE.md).
Only the independently checked certificates and coverage are
needed. Each mark count is a separate checkpoint. Nonempty tables
are written by atomic replacement. At four marks both universes
are empty, so an absent table is interpreted as zero certified rows.

## Replay

Run the independent checker from this directory with Python 3.10
or newer, without optimization.

```sh
python3 -I verify.py
```

The checked range is below. Labels fix the root to be last.
Each representative supplies an explicit mask for every indicated
prescription at its root.

| Marks | Root degree | Labeled hypergraphs | Representatives | Masks |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 4 | 0 | 0 | 0 |
| 4 | 5 | 0 | 0 | 0 |
| 5 | 4 | 26 | 5 | 45 |
| 5 | 5 | 72 | 5 | 125 |
| 6 | 4 | 815 | 19 | 171 |
| 6 | 5 | 3,230 | 39 | 975 |
| 7 | 4 | 91,275 | 183 | 1,647 |
| 7 | 5 | 423,870 | 675 | 16,875 |
| 8 | 4 | 21,696,185 | 4,803 | 43,227 |
| 8 | 5 | 94,337,040 | 19,603 | 490,075 |
| **All** | | **116,552,513** | **25,332** | **553,140** |

The following commands additionally regenerate the tables and
check them. The proof needs only the checker and the data.

```sh
for n in 4 5 6 7 8; do python3 -I generate.py "$n"; done
python3 -I verify.py
```

This is a finite computer-assisted result. The
[extension to accessible root incidences and arbitrary nonroot
degrees](../sparse/ROOT.md) uses a written argument in addition
to this check. There is no assertion here for nine or more marks.
