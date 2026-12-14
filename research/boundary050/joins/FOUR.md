# Four parallel links can fail even with unrestricted visits

The number five in the [subcubic tree theorem](BUNDLES.md) is
sharp, even if just **one** tree edge falls short and the
desired simple cycle may use as many links as it likes.

Take adjacent degree-three tree vertices $v,w$. Attach leaves
$P,B$ to $v$ and $C,D$ to $w$. Use four links on the central
tree edge and arbitrarily many links, at least three, on each of
the other edges. Make two central cycles with these cyclic orders.

$$
\begin{array}{c|l}
 v & 0\quad 1\quad B\quad 2\quad 3\quad P\\
 w & 0\quad 2\quad C\quad 1\quad 3\quad D
\end{array}
$$

Each numeral is a site, with a link between equal numerals.
Each letter denotes a contiguous block of sites, one per link
to that leaf. Give the leaf a separate cycle with that many
vertices and match them to the block in order. There are no
additional edges. This gives a simple cubic graph on 40 vertices
when each block has four sites.

Suppose one simple cycle meets all six rings. For each letter,
its block together with the corresponding leaf has just two
edges out, the two flanking ring edges. Both must be used
since the cycle visits this leaf and another one outside.
The part of the cycle in this set therefore gives one path.
For connectivity alone suppress each such path, including
its two flanking edges, to a mandatory edge between numerals.
No length inference is made.

On **both** central rings the mandatory pairs are
$\{1,2\},\{3,0\}$. All eight numeral sites are used and
each needs exactly one more edge. The remaining rim edges
are $\{0,1\},\{2,3\}$ at $v$ and $\{0,2\},\{1,3\}$ at $w$.

The cycle must use a positive even number of the four central
links. If two, the two unused labels must be joined by a
remaining rim edge on **both** sides, impossible. If four,
the identical mandatory pairings close two separate circuits.
This proves the claim. Only the central tree edge required
five links in the theorem.

The example has two-edge cuts. It proves sharpness for the
abstract tree of cycles and leaves open what stronger connectivity
can force. It has squares and is no counterexample to Erdős 64.

## Independent check at order 40

Run `python3 -I research/boundary050/joins/check_four.py` at the
repository root. The checker constructs the given graph directly.
For each possible least vertex it extends simple paths by every
unused larger vertex adjacent to the current end. It counts each
edge closing a path of at least three vertices back to the root
when the second vertex is less than the last. Every simple cycle
has exactly one least vertex and exactly one orientation passing
this test. The checker continues extending even when a return
edge is available. No restriction on the number of links is used.

Of 24,473 cycles, the counts meeting one through six rings are
respectively 6, 131, 1,014, 5,746, 17,576 and 0. There are 16
squares. This finite cross-check is independent of the proof
with the four mandatory paths above.
