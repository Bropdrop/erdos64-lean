# Long chains, rings and simultaneous choices

The general conjecture remains open. The [four-path identity](terminal.md)
below applies in the general terminal reduction. The other results
concern the following family.

Work with a finite nonempty simple cubic graph of girth ten.
Call all simple ten-cycles faces. Each edge lies on one to three
faces. At each vertex some two incident edges lie on no common
face. Let $H$ join two faces when their intersection is exactly
a three-edge path. Assume there is **no simple dyadic cycle**,
a cycle of length $2^k$ for $k\ge2$.

By the [contact description](../boundary028/triple/README.md)
the nonprivate edges form contacts partitioning the vertices.
A contact is one edge shared by two faces, or a path of three
edges shared by two wide faces with a third, narrow face on its
middle edge. A face with $i$ wide runs has $5-i$ contacts, with
$i=0,1,2$. The components of $H$ are paths, isolated vertices and
rings. In every graph component there must be both an isolated
pair of wide partners and adjacent degree-two faces of $H$, by
[packet 031](../boundary031/README.md).

## New restrictions without a size cutoff on the chains

1. In an interval of degree-two faces, include the contact nodes
   at both ends. On rings omit at least two faces. An extra internal
   link joins two faces at a singleton contact or joins a face to
   a wide contact as its narrow owner. Its hull is the interval of
   faces traversed by the span between its ends, including any face
   ends. [All such hulls are disjoint](spans/README.md).
   Each contains at least five faces and gives an unbalanced
   incidence circuit. For consecutive hulls on $u,v$ faces with
   $h$ intervening faces, [separation](returns/README.md) gives
   $h\ge5$ and $u+v<4h+20$. Indeed the interval consisting of the
   two hulls and their gap has just those links. Thus an interval
   of $z$ faces has at most $\lfloor(z+5)/10\rfloor$ internal links.
2. Two paths in $H$ with no further meetings inside either,
   no common faces and no wide partnership between them have
   [at most two links](parallel/README.md). A link counts a contact
   common to the two paths. If two occur their signs must differ,
   except between two isolated pairs.
3. [Every ring](rings/README.md) is odd, unbalanced, of order
   at least seven and has no extra internal link. Distinct rings
   have disjoint exterior neighbors and are separated in the
   graph of meeting faces by a distance growing linearly with
   their orders.
4. Each ring of order $m\ge87$ needs at least
   **$12m^2+10m$ vertices**, simultaneously across all such
   rings. The [packing bound](packing.md) counts separate
   neighborhoods at all $2m$ marks, including exterior regions
   attached at only one edge. The proof first shows that at
   $m\ge45$ a path of exterior faces joining distinct marks
   needs at least $3m-86$ faces.
5. [The selection theorem](mixed/README.md) permits every longer
   path and every ring to be retained in full. Keep one face per
   isolated pair while avoiding balanced incidence triangles.
   Repeatedly delete any retained face with at most two contacts
   at which another retained face meets it along **one edge**.
   Every deletion order must exhaust every such selection. The
   initial obstruction has a subsystem of more than $r$ distinct
   forbidden assignments on $r$ isolated pairs, with both signs
   occurring at each variable.

These are written arguments with external finite checks. The
[replay](../../evidence/replay_boundary032.py) checks both routes
to the disjointness of hulls, the extra intersections in the
parallel and selection arguments, the ring path lengths, the
separation of two returning parts of a chain, and the control
calculations. Run `python3 evidence/replay_boundary032.py`.
The [verification record](../../verification/research032/README.md)
also records the earlier replays.

## Why the local and selection conditions can coexist

For **any** fixed cutoff $b\ge64$, the [construction](control/README.md)
allows any prescribed nonempty finite list of path orders at
least four and an odd ring of any order greater than $b$, alongside
isolated pairs and a balanced incidence triangle. All permitted
selections peel completely. The graphs satisfy the degree, girth,
edge and turn hypotheses and have no dyadic cycle through the
cutoff. A longer simple dyadic cycle is explicitly planted.
The construction uses a finite fixed part and an asymptotic
pairing argument, with a rational inequality and a finite local
check. It rules out a contradiction based solely on these tests.
It does not show coexistence under the full dyadic exclusion.

## The general terminal reduction

The [terminal identity](terminal.md) gives four simple paths
$A,B,C,D$ and a distinguished edge $f$ with integer edge-vector
identity $\chi_A+\chi_D-\chi_B-\chi_C=2\chi_{\{f\}}$ under
two-terminal connectivity and the internal degree condition.
For each prescribed terminal in the [one-deficit reduction](../../docs/TERMINAL_SELECTION.md),
four actual terminal lengths have this signed sum of two. Their
full spectrum has gcd of differences one in case R and also
in case C unless the undeleted cubic graph is bipartite, when
it is two. The identity does not supply an individual path of
length $2^k-2$.

Separately, [Lean](../../Erdos64/DoubleReturn.lean) proves the
exact simple cycle obtained by replacing two distinct edges by
compatible paths, and the length-32 application with return lengths
14 and either 10 or 12 from [the four-face argument](../boundary031/chains/four.md).
There is no claim that the structural results in this packet are
theorems of that Lean file.
