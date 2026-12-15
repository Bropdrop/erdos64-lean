# Saturation and C3/C4/C8 exclusion do not force a balanced quotient cycle

15 December 2026. Explicit finite method control, with a standalone
standard-library checker. This graph contains a C16. It is not a
counterexample to Erdős–Gyárfás or to any theorem assuming avoidance of
all dyadic cycle lengths.

## Statement

There is a connected simple cubic graph on 30 vertices, with a spanning
partition into six induced pentagons, such that:

* all five ports of every pentagon are saturated;
* there are no actual simple cycles of lengths 3, 4, or 8;
* no simple cycle of its block quotient satisfies the sufficient mixed
  turn criterion with `q>=2` from PR #43;
* actual simple cycles of length 16 do exist.

The exact dependency being tested is PR #43, commit
`3bc143d8a6949a85d3e84adeab33cd21517aea89`,
`research/mixed_turn_spectrum/README.md`, Section 2. With no theta
blocks, its sufficient criterion becomes `f>=2` and `e>=2f`, where
`e,f` count adjacent and nonadjacent pentagon turns. This control shows
that saturation and the short-cycle exclusions alone do not force that
criterion. It does not refute the exact sumset method: all-E quotient
5-cycles already lift to C16 here. The theta count is zero, so this is
a boundary case of the mixed-factor framework, not an obstruction with
both block types present.

## Construction

The quotient is `K6`, with vertices `infinity,0,1,2,3,4`; arithmetic on
the five finite labels is modulo five. Define ten distinguished triples

    {infinity,i,i+1} and {i,i+1,i+3},  for i=0,...,4.

For each quotient vertex `v`, replace it by a pentagon whose five ports
are labeled by the other quotient vertices. Ports `x,y` are adjacent
on that pentagon exactly when `{v,x,y}` is a distinguished triple.
For each quotient edge `vw`, join the port labeled `w` in block `v`
to the port labeled `v` in block `w`.

The link graph of the distinguished triples at each vertex is a
five-cycle, so this specifies six pentagons. The 15 external links form
a perfect matching of the 30 ports. Consequently the resulting graph
is simple, cubic, and connected. This is a direct finite construction;
no geometric fact about a projective-plane embedding is needed.

## Complete quotient-cycle profile table

Enumerating all 197 unoriented simple cycles of `K6` gives:

| Quotient length | E turns | F turns | Number |
|---:|---:|---:|---:|
| 3 | 3 | 0 | 10 |
| 3 | 0 | 3 | 10 |
| 4 | 2 | 2 | 45 |
| 5 | 5 | 0 | 6 |
| 5 | 3 | 2 | 30 |
| 5 | 2 | 3 | 30 |
| 5 | 0 | 5 | 6 |
| 6 | 3 | 3 | 60 |

In every row with `f>=2`, one has `e<2f`. Thus no quotient simple
cycle satisfies the sufficient balance criterion in its stated
`q=f>=2` domain. The all-E rows are outside that domain and remain
available to the exact sumset test.

## Actual host-cycle checks

The checker builds the 30-vertex adjacency lists directly and enumerates
every actual simple host cycle through length eight. It finds six C5s
and ten C6s, and no cycles of lengths 3, 4, 7, or 8. In particular,
these counts include cycles that might visit a block more than once;
the short-cycle assertion is not inferred solely from the quotient
table.

There is also a short analytic check. Any noninternal simple host cycle
projects to a nonempty closed trail in `K6`, since an external edge
cannot repeat. If a closed trail in a simple graph repeats a vertex,
it contains at least two edge-disjoint cycles and therefore has at
least six edges. Every block passage contributes at least one internal
edge, so a host cycle of length at most eight projects to a simple
quotient cycle of length at most four. Quotient triangles are either
EEE, giving possible lengths 6,9,12,15, or FFF, giving lengths 9–12.
Every quotient quadrilateral is EEFF and has minimum lift length ten.
The only internal cycles are the six pentagons. This proves the
short-cycle exclusion independently of the finite DFS.

For an explicit C16, use quotient cycle `(0,1,2,3)`, choose the four-edge
internal path at each of its two E turns and the two-edge internal path
at each of its two F turns, and add the four external links. Its length
is `4+4+2+2+4=16`. The checker outputs the actual 16 distinct vertex IDs
and verifies every consecutive edge, including the closing edge.

## Reproduction and exact scope

Run `python3 -I verify_bad_three_and_balance_control.py` from this
directory, or invoke that file by its full path. The adjacent JSON
receipt contains the full host adjacency list, the port-to-vertex map,
all quotient profile counts, the actual short-cycle counts, an explicit
C16, and a verifier SHA256.

This control separates a sufficient arithmetic target from a forced
structural property. Additional global information is needed to force
that target. In particular it makes no claim against the all-scale
dyadic-free corridor theorem, global minimality, exact lifting in the
negative-balance regime, or a theorem requiring at least one theta.
