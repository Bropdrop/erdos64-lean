# A stronger bound for every graph with Steiner arms (3,4,9)

15 December 2026. Written proof with independent local checks and a separate
root exhaustive contact-edge check. This is a fixed-Steiner-shape theorem
at arbitrary graph order, not a new bound for all homogeneous neighbours.

## Statement

Retain the graph and terminal hypotheses of `STEINER_349_EXCLUSION.md`:
finite connected simple subcubic, no C3/C4/C8, three terminals of degree at
most two, and every simple terminal-pair path in `H={7} union [12,infinity)`.
Suppose some minimum terminal-connecting tree has arms `(3,4,9)`.

Write `T` for that tree, `X` for its outside neighbours, and `Y` for the
remaining vertices. Write `D_T,D_X,D_Y` for the deficit sums. Then

    3N+5D >= 134+4D_X+6D_Y >= 134.                 (1)

No upper bound on `N` or `D` is assumed in this fixed-shape theorem. In the
block applications it gives `N>=36` for `D=6` and `N>=37` for `D=5`, using
the parity identity `N+D` even.

These fixed-shape consequences do not replace the general homogeneous bounds
32/33. Other minimum-tree shapes become possible above `N+D=36` and require
their own arguments.

## 1. Contact graph inherited from the shape proof

The inducedness and distinct-contact arguments in
`STEINER_349_EXCLUSION.md`, sections 1, 2, and 4, do not use `N+D=36`.
Thus at every order,

    |T|=17,    x=|X|=19-D_T,

and the only possible edges of `G[X]`, recorded by tree contacts, are

    E1=A_1 B_2, E2=A_2 B_1, E3=B_1 B_4, E4=B_1 C_3,
    C_i C_j with |i-j| in {2,3}.

Every `X` vertex has one tree neighbour, so its degree in `G[X]` is at most
two. We prove the uniform bound

    |E(G[X])| <= 6.                                (2)

This bound considers simultaneous contact edges. Merely listing each
individually possible edge would not suffice.

## 2. Components on the C arm have at most three vertices

An external path whose interior avoids `T` cannot be shorter than the
segment between two contacts on the same arm: replacing that segment would
shorten a terminal-connecting subgraph. This statement uses minimum Steiner
size and does not require isometry between different arms.

In a two-edge contact path on the C arm, two contact-depth steps with the
same sign have total difference at least four. The resulting connector has
length four. Difference four gives C8; a larger difference gives a shorter
arm connection. Therefore the two steps must have opposite signs. Their
absolute sizes must differ, or the first and last contacts coincide.

Now suppose a C contact component has a three-edge path. After translation
and reflection its four distinct depth labels must consequently be either

    (0,2,-1,1)  or  (0,3,1,4).

In either case use the first and third contact edges (their external
connectors have length three each), and the two unit-length C-arm segments
between corresponding endpoints. These four pieces are internally disjoint
and form C8. Thus no such path exists.

A C contact component is a path or cycle because its maximum degree is two.
There is no triangle among integer positions joined only at differences
two or three. Every larger cycle would contain a three-edge path. Hence
each component is a path on at most three vertices.

Its three-vertex contact sets are precisely of the forms

    {i,i+1,i+3}  or  {i,i+2,i+3}.                  (3)

These necessary forms also follow directly from two alternating steps of
absolute sizes two and three.

## 3. Nine C sites support at most five edges

Six edges in components of size at most three would require all nine sites
to be partitioned into three three-vertex components of form (3).
The triple containing site 1 is either `{1,2,4}` or `{1,3,4}`. The triple
containing site 9 is either `{6,7,9}` or `{6,8,9}`. In the four cases the
three sites left over are respectively

    {3,5,8}, {3,5,7}, {2,5,8}, {2,5,7}.

None has form (3). Therefore the C-only contact graph has at most five edges.

We will also need a sharper statement when C site 3 has no C contact edges:
the remaining eight sites support at most four edges.

For five edges on eight sites, every site would have to be covered by two
three-vertex components and one two-vertex component. Site 1 either belongs
to the pair `{1,4}`, or to the triple `{1,2,4}`. In the pair case, site 2
cannot belong to either required three-vertex component: its only possible
triples use site 3 or site 4, both unavailable. In the triple case the five
remaining sites are `{5,6,7,8,9}`. The possible triple and complementary pair
are the following four cases:

| Triple | Pair | Two resulting forbidden parallel connectors |
| --- | --- | --- |
| `{5,6,8}` | `{7,9}` | `6--8` and `7--9` |
| `{5,7,8}` | `{6,9}` | `5--8` and `6--9` |
| `{6,7,9}` | `{5,8}` | `5--8` and `6--9` |
| `{6,8,9}` | `{5,7}` | `5--7` and `6--8` |

In each row the two external connectors have length three, and their pairs
of corresponding endpoints are one C-arm edge apart. The two connectors
and those two unit segments form C8. Thus five edges are impossible when
site 3 is isolated in the C-only contact graph.

## 4. Edges involving A or B cannot raise the total above six

The three edges `E1,E2,E3` are pairwise incompatible:

* `E1,E2` form C8 with the unit segments `A_1 A_2` and `B_1 B_2`.
* `E1,E3` give a simple a-b path of length nine: from a to `A_1`, across
  the E1 connector to `B_2`, back one B-arm edge to `B_1`, then across the
  E3 connector to b.
* `E2,E3` give a simple a-b path of length five, using their shared outside
  B1 contact once.

If `E4` is absent, at most one of those three edges is present. Section 3
then gives at most `5+1=6` total edges.

Suppose instead `E4` is present. It is incompatible with `E2` and `E3`:
the two-edge outside contact paths give simple a-c and b-c paths of lengths
eleven and ten, respectively. Furthermore no C contact edge can meet site 3.
The only such possible edges are `C_1 C_3`, `C_3 C_5`, and `C_3 C_6`.
Combined with `E4`, the first gives an a-b path of length eleven; the second
and third give b-c paths of lengths eleven and ten.

Thus the C-only contact graph has site 3 isolated and at most four edges.
Only `E1` may coexist with `E4` outside that graph, giving at most `4+2=6`
total edges. This completes the proof of (2).

## 5. Degree accounting

Each vertex of `X` has exactly one neighbour in `T`. By (2),

    e(X,Y) = 2x-D_X-2e(X) >= 2x-D_X-12.

On the other hand the total degree of `Y` is `3y-D_Y`, so

    3y-D_Y >= e(X,Y).

Use `N=17+x+y` and `x=19-D_T` to obtain

    3N >= 51+5x-D_X-12+D_Y
        = 134-5D_T-D_X+D_Y.

Adding `5D=5D_T+5D_X+5D_Y` proves (1).

## 6. Verification and boundary

The independently written `explore_contacts.py` constructs every possible
simple contact path by extending the 17 allowed edges and checks actual
simple terminal paths, cycles, and Steiner size. It finds no component of
order four and exactly twelve permissible three-site paths, all on C.
Its receipt is `contact_components_349.json`.

The separate `check_contact_budget.py` supergraph checker also enumerated all `2^17` subsets
of the possible contact edges, rejecting actual forbidden terminal paths,
C3/C4/C8, and outside degree above two. It retained 892 edge sets and found
maximum six edges, agreeing with the written proof. These finite checks
concern the fixed contact configuration, not an enumeration of all graphs
at any given order. The theorem is valid at arbitrary order because all
remaining vertices are accounted for by the nonnegative terms in the
degree inequality.
