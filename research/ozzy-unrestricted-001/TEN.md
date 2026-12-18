# A long shifted terminal path in the double theta, with odd cycles allowed

Use the two-deficit minimum H of SPOKES.md and its double-theta
case. The entire edge union U of the power x,y paths is

    A x r B    A z s B    A p q B
    C y R D    C z S D    C P Q D

No exclusion of odd cycles is imposed, even locally. In particular
the union may have additional chords in H. The case-specific
degree assumptions below are the consequences proved in CHAINS.md.

**Theorem.** There is a nonterminal noncontact v at distance at
most seven from **each** terminal, and a terminal t, such that a
simple path from t to v avoiding the opposite terminal has length
2^k − 1 for some k ≥ 4.

The conclusion allows shorter paths of the same form. The radius
is seven. These are changes from the conclusion of SPOKES.md.
The result is a written reduction with a finite search, outside Lean.

## Proof

Let K be H without the terminals. Call a nonterminal outside the
contact set {A,r,C,R} eligible when it lies in both closed
radius-seven balls. Apply the three-spoke lemma to any eligible v
and the two contacts of x. In K all four contacts have deficit one,
all other vertices have no deficit, and order minimality applies
at |K|+1. A link between the contacts of x would close a dyadic
cycle through x. Hence v has a path in K of length 2^k − 2,
k ≥ 2, to A or r. The same is true for C or R.

If the theorem fails, every eligible vertex therefore has a path
of length two or six in K to a contact of **each** terminal. In
addition, no eligible vertex can have a path of length fourteen
in K to **any** contact, even if it also has short paths. These
two conditions together are what the finite search contradicts.
There is no need to exclude paths of length thirty and above in
the search. Such paths to eligible vertices would already prove
the theorem.

## Exhausting the local possibilities

Start with only the displayed edges. The terminals are saturated,
as are the cubic vertices A,B,C,D and the quartic z. The six
vertices r,s,R,S,p,P are cubic. No upper bound is imposed on q,Q
or any new vertex.

Every added edge between known vertices is tested for a dyadic
cycle by trying every simple old path joining its ends. Reject
also any new power path from x to y using an edge outside U.
The second test may instead be done by checking for a new dyadic
cycle using the inserted edge in the quotient identifying x and y.
A cycle in that quotient either lifts to a cycle in H or opens to a
power terminal path. Inserting a fresh leaf creates neither a cycle
nor a new terminal path.

At each node the following tests use only the currently exposed graph.

1. Reject if a simple fourteen-edge path in K goes from a contact to
   any vertex already eligible. All exposed paths survive further
   insertions and eligibility persists.
2. Take the first vertex of degree below three in the list
   p,P,s,S,r,R,q,Q, followed by the new vertices within six of
   both terminals, sorted by decreasing exposed degree and then
   label. Try every possible additional neighbor. It is a known
   nonneighbor allowed another incidence or a single fresh label.
   Any completion has such an edge. When a fresh label is chosen,
   its new vertex is within seven of both terminals. If missing
   either required short path, immediately expose a pair of short
   paths for it.
3. If no degree test is needed, take an already eligible vertex
   missing a required short path, if one exists, and expose both
   short paths. With no such vertex the program would stop with
   an unresolved branch and no certificate.

Exposing two paths tries all four contact choices and both lengths
independently. For each successive vertex try every old edge, every
legal new edge to a known vertex and one edge to a fresh vertex,
never using x,y or repeating a vertex within that path. The second
path sees the entire first path. Reaching the prescribed end early
cannot help. Fresh names are allocated in first-visit order, so
every completion occurs up to relabeling. Exact duplicate labelled
edge sets at the same branching step are visited just once.

The recursion closes with 158 nodes, 54 explicit fourteen-edge
rejections and maximum depth fifteen. The other branches die
because no admissible neighbor or pair of short paths remains.
No limit on depth, number of fresh vertices, or order of H is used.

## Why radius six needs more information

Add the chords rs and RS and the paths

    p-a    P-b    q-c    Q-d    e-a-f    g-b-h

to U, then give each of c,d,e,f,g,h two private leaves. All
vertices in both radius-six balls have their required degrees.
All eligible vertices at radius six have short paths to both
contact pairs and none has a link of length fourteen or thirty.
Longer lengths of the form 2^k − 2 exceed the order. There are
no dyadic cycles or new power terminal paths. At radius seven
a fourteen-edge link appears. The twelve leaves prevent this
35-vertex control from being a global minimum.

## Replay

    python3 -I check_ten.py
    python3 -I check_ten.py --quotient

The control is independently checked by path and cycle enumeration.
The theorem is an existence claim for one long shifted path, not a
claim of a dyadic cycle in H.
