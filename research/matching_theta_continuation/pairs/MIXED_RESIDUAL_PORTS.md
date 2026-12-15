# Five-port saturation sharpens the mixed residual cycle

15 December 2026. Written local consequence of the concurrent mixed-lifting
packet, with a small exhaustive port check. This does not resolve Erdős #64,
prove a universal pentagon-cluster partition, or provide a new Lean theorem.

## Pinned dependency and labels

The input is Section 4 of the concurrent packet at
`c5c210f7c86ba3adb361657514d30c31d016a30c`:

<https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/README.md>

Its all-order mixed-lifting theorem uses finite computer-assisted induction
bases. This note inherits that evidence status; the local checker below does
not independently re-prove those induction bases.

Use exactly the theta labels

    u-a-v,    u-b-c-v,    u-d-e-v.

The ports are `a,b,c,d,e`. Charge one outgoing link to each visited block.
Thus charged lengths equal internal path lengths plus one:

| Turn type | Port pairs | Charged lengths |
| --- | --- | --- |
| A | a with any other port | `{3,4,6,7}` |
| B | bc, de | `{2,5,6}` |
| C | bd, ce | `{3,5,6}` |
| D | be, cd | `{4,5,7}` |
| E | Adjacent ports in a pentagon | `{2,5}` |
| F | Nonadjacent ports in a pentagon | `{3,4}` |

These A/B/C/D names are the concurrent packet's turn names. They should not
be confused with names for other theta regions elsewhere in this repository.

## 1. Hypotheses and inherited conclusion

Let G be a finite simple cubic dyadic-free graph whose vertices are partitioned
into induced pentagons and induced theta(2,3,3) blocks. Let Q be its loopless
link multigraph and Q_s its underlying simple graph. All five ports of each
block are saturated by links, with one link per port.

The pinned mixed theorem gives:

* Every bundle has multiplicity at most two, and every block has degree at
  least three in Q_s.
* The only double-bundle turn types are B/D between two thetas and E/D between
  a pentagon and a theta, up to interchanging the endpoints.
* Every dyadic simple cycle of Q_s, of length m>=4, contains exactly one theta.
  All other turns are adjacent pentagon turns E. The theta turn is C when
  `m=4^j`, and D when `m=2*4^j`, with `j>=1`.
* Both cycle bundles incident to that theta are singletons.

The following statements concern **every dyadic simple cycle of Q_s** under
these hypotheses. They do not require global counterexample minimality.
Minimality is needed only for the separate existence consequence in Section 3.

## 2. Complete degree-three/four/five restriction

**Theorem.** A theta on a dyadic simple cycle of Q_s has one of these forms:

| Theta degree in Q_s | Possible residual cycle behaviour |
| ---: | --- |
| 3 | Impossible: there is only one singleton bundle. |
| 4, with a B-type double bundle | Impossible: the remaining non-a singleton pair is also B. |
| 4, with a D-type double bundle | The cycle uses the complementary D pair; its length is `2*4^j`, `j>=1`. The unused singleton port is a. |
| 5 | All bundles are singletons. The cycle uses C for length `4^j` or D for length `2*4^j`, `j>=1`. |

In particular, a residual C turn forces theta degree **five**, improving
the inherited lower bound four. A theta with a B-type double bundle cannot
lie on any dyadic simple quotient cycle; it is not asserted to be globally
impossible or absent from G.

**Proof.** A double bundle at a theta must use a B or D pair by the digon
rule. In particular it never uses a. With five saturated ports and bundles
of sizes at most two, the degree is three, four, or five.

For degree three there are two double bundles and one singleton. A residual
cycle requires two singleton bundles, so it cannot pass through this theta.
The two disjoint double pairs are necessarily `{bc,de}` or `{be,cd}`, and
the singleton is a; this extra enumeration is not needed for the exclusion.

For degree four there is exactly one double and three singletons. If the
double is bc, the singleton ports are a,d,e; if it is de, they are a,b,c.
Every pair involving a has type A, and the remaining pair has type B.
Neither is an exceptional C or D turn, proving the B-double exclusion.

If the double is be, the singleton ports are a,c,d. The only possible
exceptional pair is cd, of type D. If the double is cd, the same argument
leaves the complementary D pair be. The cycle therefore has the D exception,
which requires length `2*4^j`; its two used bundles and its unused a bundle
are singletons. The doubled neighbour is not used by this cycle.

Degree five means all five bundles are singletons; the inherited C/D
restriction applies directly. Equivalently, if the cycle uses the C pair bd,
the unused ports are a,c,e, among which every pair has type A or C. No such
pair can be doubled. The case of C pair ce is identical with unused ports
a,b,d. Hence a C residual always has degree five. QED.

The port-a link of any theta lies on no dyadic simple cycle of Q_s: using it
would create an A turn. This is an immediate inherited turn exclusion, not
a claim that this edge is absent or contractible without further analysis.

## 3. Consequence when global minimality supplies a quotient cycle

Suppose G is additionally a globally minimum-order actual counterexample,
compared with all finite simple minimum-degree-three graphs. The graph Q_s
is strictly smaller and has minimum degree at least three, so global
minimality supplies a dyadic simple cycle in Q_s.

Consequently at least one theta has degree five, or has degree four with a
D-type double bundle and supports the complementary D turn on that cycle.
In particular, a partition in which every theta has degree three or has
degree four with a B-type double bundle is impossible for such a globally
minimum counterexample. This extends the parent exclusion of the case where
every theta has degree three.

This conclusion does not prove that arbitrary counterexamples admit the
stated spanning partition. It does not rule out a B-double theta elsewhere
in a permitted quotient. The unrestricted mixed-degree case remains open.

## 4. Local verification and review scope

Run `python3 -I verify_mixed_residual_ports.py` in this directory.
The standalone standard-library checker enumerates actual simple paths in
the seven-vertex theta, confirms all ten pair spectra, and verifies the
complete 21-profile digon rule by exact sumsets. It then enumerates every
partition of the five ports into singleton and double bundles: all 26 raw
partitions and the seven allowed local partitions. The accepted possibilities
have degrees three/four/five in counts two/four/one. Their singleton pairs
give exactly the residual cases in the theorem.

This is a local enumeration, not a graph-existence assertion or a new check
of the parent's 969 mixed-induction bases. The written port argument supplies
the arbitrary-order consequence. The repository-frontier audit agent
independently accepted the port sharpening and its conditional scope. This
note was then read by the coordinating reviewer, who also replayed the
local checker. No external peer review or Lean verification is claimed.
