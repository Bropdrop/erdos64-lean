# A face with five missing turns within two steps

Consider a finite simple cubic graph of girth ten with no simple cycle
of length 16 or 32. Call a ten-cycle a face. Call an unordered pair of
incident edges a missing turn if no face uses it. The score of a face
is the total number of missing turns centered at its vertices. Put an
edge between distinct faces when they share a vertex. By cubicity
they then share an edge.

**Theorem (computer-assisted).** Every face has a face of score at
least five at distance at most two, allowing distance zero. In
particular no whole component of intersecting faces can have score
four everywhere. There is no order bound, bipartiteness assumption
or minimality assumption.

The proof has three parts. The [earlier census](../../boundary024/density/README.md)
rules out scores below four. Here we list the possibilities for a
face of score four, called tight. We compare the *same* turns on
neighboring faces, then use the unused degree at a particular vertex
of the resulting subgraph. All vertex numbers below are local.

## Generating the cores

Use the twenty requests of the earlier census at a fixed root
$0,1,\ldots,9,0$. Each request asks for a face using a root edge
and the edge off the root at one specified end. A missing request
sets the corresponding bit of the mask in the [neighboring-face
test](../adjacent/README.md). The following enumeration covers every
tight root with its actual four omissions.

* The [generator](check.cpp) forms all twenty-bit masks of weight
  four. Reverse all bits for reflection and rotate by multiples
  of two for rotation of the root. Keep the least in each orbit.
  A leading sentinel bit records the length of a prefix. At each
  step try every valid next prefix. A one skips the request.
* As proved in the earlier census, a different face using a root
  edge meets the root in one interval of length $k=1,3,4,5$.
  Its other path is a simple exterior return of length $10-k$.
  For $k=1$ the return covers both requests at that edge.
  At the left request with both bits zero, prefer any existing
  such return. If absent try every extension realizing one,
  before considering separate longer intervals. This order
  ensures that some representative contains a one-edge contact
  at **every** position admitting one in the original graph.
  For separate requests we may use any already visible longer
  contact in the prescribed direction, or try all applicable
  lengths if none is present.
* Expose one path at a time. Each internal step may follow an
  existing edge, add an edge to an already exposed vertex off
  the root, or introduce one fresh vertex. Number fresh vertices
  by first appearance. Use the fixed target in the final step.
  The path may not revisit a vertex. It can meet earlier paths in
  arbitrary ways. Undo the added edges and vertices on return.
  Reject degree above three and every edge that closes an
  existing simple path to length below ten, 16 or 32. Testing
  lengths below ten also rejects duplicate edges. The search
  for a conflicting path tries unused neighbors through length
  31. Any resulting obstruction would persist in the host.
* Thus at least one branch embeds into the actual graph at each
  stage, even if the embedding has extra edges between old vertices.
  The array allows ten root vertices and eight new vertices per
  request, plus ten further vertices for the extension checks.
  The bound is on the displayed subgraph only.

The [214 output lines](cores.txt) give a mask, the number of vertices
and pairs of endpoints of all edges. Repetitions are allowed. The
[checker](../adjacent/check.py) finds ten canonical masks, or 135
including all orientations and offsets. It verifies that on each
line the four missing turns at the root have **distinct centers**.
This applies to every tight face, since a faithful representative
has exactly its missing bits.

## Testing nearby faces and the third edge

Assume all faces through distance two from a root are tight. The
[simultaneous comparison](../adjacent/README.md) leaves 158 cores
after the first round and 66 after the second. For each of these
66 take vertex 11, except at zero-based indices 113, 177 and 178,
where we take vertex 13. [The replay](run.py) checks that the
selected vertex $v$ has degree two in the core and lies on a
visible face $D$ meeting the root. Write $x,y$ for its two
neighbors there. In the graph it must have a third edge.

Test both possibilities for pairing the third edge with one of
$vx,vy$ on a face. For $vx$ this is exactly a simple path of
length nine from $v$ to $x$ **starting with a new edge**, with
the closing edge $xv$ already present. The test for $vy$ is
identical. The extension search allows the first new edge to
end at an old vertex or a fresh vertex. It permits all vertices
of the root on this path. Its other rules are the same as above.
Each call either produces a candidate or exhausts the possibilities
for that path in every cubic supergraph satisfying the cycle
exclusions. A candidate need not extend to a whole cubic graph.

All 66 rows have suffix `00` in [the extension census](extensions.txt).
Neither turn is possible. Consequently $D$ has **two** missing turns
at a single center. This contradicts tightness, completing the proof.
Only two rounds of the neighbor test are needed. The additional
rounds recorded there describe how much the comparison alone detects.

## Extra faces through the root

The first forty bits on each extension line are used for the
[global bound](../charge/README.md). For each start $0,\ldots,9$
and each $k$ in the order $1,3,4,5$, ask whether another face
can meet the root in those $k$ edges and use a new edge. Its two
steps leaving and rejoining the root are already determined by
cubicity. Search for the remaining $8-k$ edges between the two
outside neighbors, using no root vertex and requiring at least
one new edge. Any face absent from the core uses a new edge.
There are 411 possible additions for length one, ten for length
three and none for lengths four and five, counting positions across
the whole list. Here a bit can be positive even if another
constraint on the completed graph would disallow the addition.
Only negative answers are used to forbid increases.

Run `python3 research/boundary025/census/run.py` at the repository
root. It compiles the generator as C++17, rebuilds both files,
compares all rows, runs the simultaneous comparison and checks
the 66 final contradictions. The checks are finite and deterministic.
