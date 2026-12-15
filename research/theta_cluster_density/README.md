# Theta-cluster density and exact mixed pentagon lifting

15 December 2026 — partial research, not a solution of Erdős #64.
Written proofs and finite arithmetic certificates. No new Lean compilation,
external review, merge or historical priority claim. All finite checks below
were executed locally; the all-order conclusions follow from the stated
arguments, not from random graph tests.

## Provenance and scope

Base: research/terminal-pentagon-lifting at f05e8bc2efb4aac80919dfce88c3563d8c4fb74c,
in particular research/terminal_pentagon_lifting/pentagons/PENTAGON_CLUSTERS.md.
Freshly checked heads:
- research/odd-descent 666770811c5f20e715207462d431ccf3a34af565
- research/cycle-factor-061 0b5b63d86bc7df568f1b9e93ec646c266eedbe46
- research/short-arms-067 3ff9d11db2ad718d61d22459b0fcbde7b86aae83
- research/unequal-boundary-068 07b9c6d155b161e4079aee3a614175f74f1451d4
- research/geodesic-subsets-terminal-excess 4696c97cfa0b290c6fe934330e6041e975c2ad94
- research/variable-dyadic-scales-095 dd79b204e603f8a3fa81b15d5c46cb3663b9bb22
- main 1e7719f672b24a6f42d9a9528d3baad39cdc71f3

The earlier packets 048–061 and 067–068 concern ring routing, actual simple
lifts and unequal-arm controls. They are contextual dependencies, not rebuilt
or relabeled here. The pentagon-cluster classification is the written result
in the parent, not a newly Lean-checked theorem.

A theta block T consists of paths u-a-v, u-b-c-v, u-d-e-v of lengths 2,3,3,
with disjoint interiors. Its five ports are a,b,c,d,e; each may have at most
one chosen link to another block. Blocks are vertex-disjoint. Links form a
matching on ports and have endpoints in different blocks. Additional unused
edges in the host cannot invalidate any cycle we construct.

## 1. Exact local lengths and actual simple lifts

Charge one outgoing link to each block visited by a simple quotient cycle.
Here "simple quotient cycle" includes a digon consisting of distinct parallel
edges, but no loops or repeated block vertices. The possible charged lengths
are the internal simple path length plus one.

| Type | Theta port pairs | Charged lengths |
| --- | --- | --- |
| A | a with any of b,c,d,e | 3,4,6,7 |
| B | bc or de | 2,5,6 |
| C | bd or ce | 3,5,6 |
| D | be or cd | 4,5,7 |

These follow by traversing the three branches; verify.py independently
enumerates every simple internal path for all ten port pairs. A pentagon
block has charged lengths E={2,5} for adjacent ports and F={3,4} for
nonadjacent ports.

For a simple quotient cycle of m>=2 blocks, these choices are independent:
each block is visited once, each chosen path is simple, and distinct blocks
are vertex-disjoint. The chosen links and paths concatenate to one simple
host cycle of exactly the sum of charged lengths. This does NOT assert that
a closed walk repeating a block lifts simply.

## 2. All-scale arithmetic with zero or one D turn

Let a,b,c be the counts of A,B,C turns and m=a+b+c>=2.
The normalized sets obtained by subtracting each minimum are
A'={0,1,3,4}, B'={0,3,4}, C'={0,2,3}. The minimum total is L=3m-b;
the maximum is U=6m+a. Let H=U-L.

The exact normalized sumset is the entire integer interval [0,H] except:

- a=1,b>=1,c=0: omit 2;
- a=0,c>=1: omit 1;
- a=c=0: omit 1,2,5.

Proof: A'+A' and A'+C' are full intervals. Adding any of the normalized
sets preserves fullness because their maximum gap is at most 3. A'+B'
has precisely the hole 2; adding B' preserves the form
{0,1} union [3,H]. The bases B'+C' and C'+C' have precisely the hole 1;
adding B' or C' preserves {0} union [2,H]. Finally B'+B' equals
{0,3,4} union [6,8]; adding B' preserves {0,3,4} union [6,H].
These cover all m>=2.

A full interval contains a power since U>=2L. In the a=1,b>=1,c=0
case the omitted total L+2=2m+3 is odd, so does not obstruct a power.
For a=0,c>=1,b>=1, choose the least power strictly greater than L+1;
it is at most 2(L+1)<=6m. For pure B, m>=5, choose the least power
strictly greater than L+5, which is at most 2(L+5)<=6m.
The cases m=2,3,4 have witnesses 4,16,8, respectively.
For pure C, L=3m is not a power, and the unique power strictly between
L and 2L fails precisely if it is L+1.

Thus a cycle with no D turns fails to lift to a dyadic cycle if and only if
all its turns are C and m=(4^j-1)/3 for an integer j>=2.
The first bad lengths are 5,21,85,...

For exactly one D and m>=2, D'={0,1,3}. The new minimum and maximum
are L=3m-b+1 and U=6m+a+1, where a+b+c=m-1.
If any A or C occurs, D'+A' or D'+C' is a full interval, which remains
full. If L is not a power, the least power greater than L is <=2(L-1)
<=6m<=U; otherwise L itself works. If all remaining turns are B,
D'+B' has the single hole 2, and adding B' preserves that form.
Here L=2m+2. For m>=4 a power strictly greater than L+2 is at most
2(L+2)<=U. For m=3, L=8 works. For m=2 the only obstruction is B+D,
whose sumset contains neither 4 nor 8.
Therefore every simple quotient cycle of length >=3 having exactly one
D turn lifts to a dyadic host cycle.

The local checker verifies both exact interval formulas and all 93,660
count profiles (47,901 zero-D, 45,759 one-D) at 2<=m<=64. This is a
bounded cross-check of the all-scale induction above.

## 3. Density theorem for arbitrary theta assemblies

**Theorem.** Suppose a dyadic-free graph contains t>=1 disjoint theta blocks
with matching links as above. Let Q be their loopless link multigraph
(including isolated block vertices), let e be its number of links, and let
h be its number of connected components. Then

    e <= 2(t-h) + floor(2t/5).

Equivalently, at least

    5t-2e >= t-2 floor(2t/5)+4h >= t/5+4h

ports do not carry a selected link inside this collection.

Proof: Color link incidences at every block by the classes {a}, {b,e},
{c,d}. A locally properly colored cycle is exactly one avoiding D.
By Section 2, every such cycle in the dyadic-free host must use only C
turns and have length at least 5.

C-only cycles are deterministic at each used port: its partner is fixed
by the disjoint pairs bd and ce. Two distinct simple C-only quotient cycles
cannot share a link, since continuing in both directions is forced.
Each block is visited by at most two of these cycles, one per C pair.
Consequently the number r of these cycles is at most floor(2t/5).
Remove one link from each. The remaining locally colored multigraph Q'
has no properly colored cycle, since deletion cannot create a new cycle.

We use the local form of Yeo's splitting-vertex theorem: a finite
loopless locally colored multigraph with no locally properly colored
simple cycle has a vertex v at which every component of Q'-v attaches
only through a single local color class. This result permits parallel
edges and counts digons as cycles. See Di Guardia, Laurent, Tortora de
Falco and Vaux Auclair, *Yeo's Theorem for Locally Colored Graphs*,
FSCD 2025, Theorem 16, pp. 16:12–13 and the multigraph definition on p. 16:4,
https://doi.org/10.4230/LIPIcs.FSCD.2025.16.
The original edge-colored theorem is Yeo, JCTB 69 (1997), 222–225,
https://doi.org/10.1006/jctb.1997.1728.

In a locally colored loopless graph of this kind with all color classes
of size at most 2, a connected n-vertex graph without a proper cycle has
at most 2(n-1) edges. Induct on n. The one-vertex case has zero edges.
At the splitting vertex v, if Q'-v is connected, v has at most 2 edges
and induction applies to the remaining graph. If it has several
components W_i, apply induction to each graph induced on W_i union {v}.
Each is smaller and connected, and their edge sets partition all edges;
the sum of their bounds is 2 sum |W_i|=2(n-1).
Summing over components gives e(Q')<=2(t-h'), with h'>=h.
Restoring the r removed links gives the stated inequality. QED.

Consequences:

1. **Every nonempty cubic graph partitioned into induced theta(2,3,3)
   blocks contains a dyadic simple cycle.** All five ports are saturated,
   giving e=5t/2, which contradicts the theorem. This holds at every order,
   with arbitrary link multiplicities, not just the sharpness example
   of the previous packet.
2. In a subcubic assembly, the theorem is a quantitative necessary
   boundary/deficit condition. It applies to any nonempty subset of
   theta blocks; ports leading outside the subset count as unused.
   In particular, two theta blocks have at most two internal links
   between them in a dyadic-free host.

For a finite simple cubic triangle-free dyadic-free graph, use the
parent's pentagon-cluster classification (no C3,C4,C8): let t count
theta clusters, a count isolated pentagon clusters, and r count
vertices on no pentagon. Thus n=7t+5a+r. Let F be the edges on no
pentagon. The cluster identity is |E(F)|=n/2-t+r.
For t>0, applying the theorem to all theta clusters yields
t/5+4<=5a+3r=n-7t+2r. Therefore t<=5(n+2r-4)/36 and

    |E(F)| >= ceil(13n/36 + 13r/18 + 5/9).

When t=0 this inequality follows directly from n>=4 and
|E(F)|=n/2+r. This strengthens the previous 5n/14 coefficient under
the additional all-dyadic avoidance hypothesis. It does not contradict
the older C3/C4/C8-free sharpness control, which has C16.
Likewise at least (n+140)/106 vertices lie outside theta clusters;
if r=0 the stronger lower bound is (n+140)/36.
These follow respectively from the boundary capacities 3(n-7t)
and n-7t; for t=0 the inequalities are immediate.

## 4. Mixed exact lifting: all dyadic quotient lengths except two profiles

Allow vertex-disjoint pentagon and theta blocks, with the same port rules.
For a simple quotient cycle of dyadic length m>=4, put q equal to the
number of non-E turns (A,B,C,D,F).

**Arithmetic theorem.** The cycle has a dyadic simple lift unless
q=1 and the unique non-E turn is:
- C, when m is a power of four;
- D, when m is twice a power of four.

The exceptions have no dyadic single-pass lift at all, so must be
handled by a different choice or route.

Proof: for q=0 choose all E costs 2, yielding 2m. If q>=2 and at least
one E occurs, 4m is attainable by a finite-base induction. Any triple
of E has sum 12; any pair of identical non-E types has sum 8. Remove
such triples until the E count is 1,2 or 3, and remove pairs of identical
non-E types whenever q>=6 (there are five types). This leaves
q in {2,3,4,5}. These 738 unordered profiles are checked exhaustively
by mixed.py. If no E occurs, m>=4, remove identical non-E pairs
whenever m>=6. The 231 profiles of sizes 3,4,5 all attain 4m;
this is also checked by mixed.py. Thus the induction is valid at all
orders, not restricted to a numerical size cap.

For q=1, choosing the lone non-E length s and k long E paths gives
2m-2+s+3k. The target 4m requires s congruent to 2m+2 modulo 3.
For m>=4 and s in {2,...,7}, the resulting integer k is automatically
in [0,m-1]. A,F have residues 0 and 1; B,C have 0 and 2;
D has 1 and 2. Since m is dyadic, m mod 3 is 1 or 2. B also always
allows 2m by choosing its minimum 2. The only failures are C when
m mod 3=1, and D when m mod 3=2. In either case every sum is strictly
larger than 2m and strictly smaller than 8m, so 4m was the only
possible power. QED.

For arbitrary length-two quotient cycles, the only failing pair types
are B+D and E+D (complete 21-profile check). Therefore in a dyadic-free
mixed assembly there is at most one link between two pentagon blocks,
at most two between a pentagon and theta, and at most two between two
theta blocks. In the second case a doubled bundle uses a D pair on
the theta and adjacent ports on the pentagon. In the third case it
uses B at one theta and D at the other. Three links are impossible:
at a theta three distinct ports supply at most one B pair and at most
one D pair (each type is a matching), fewer than their three unordered
pairs. Between a pentagon and theta all three pairs would have to be
D at the theta, which is impossible.

**Exact quotient-cycle choice consequence.** Suppose the graph is cubic,
all vertices are partitioned into these induced blocks, and the host is
dyadic-free. Its underlying simple link quotient has minimum degree
at least 3, because every block has five links and multiplicity at most
two. Every dyadic simple quotient cycle must therefore have exactly one
theta vertex and adjacent pentagon turns everywhere else, with that
theta turn C or D as above. Moreover both cycle edges incident to the
theta must be singleton bundles.

Indeed, any doubled theta-pentagon bundle uses a D pair p,p' at the
theta. For its other cycle port z, distinct from p,p', the two possible
turns pz,p'z are either both A (z=a), or one B and one C.
Choosing A or B yields a dyadic lift by the arithmetic theorem, regardless
of whether the altered pentagon turn remains E. This is an exact local
choice argument; it does not identify a weighted quotient walk with a
simple host cycle.

In a globally minimum-order counterexample with this partition,
the simple quotient is strictly smaller and has minimum degree>=3,
so it must have a dyadic cycle by global minimality. The residual
configuration is thus forced: a single theta, with two singleton
cycle bundles, and all other turns E. That theta has quotient degree
at least 4 (with five ports, degree 3 would mean two doubles and
only one singleton). In particular a partition in which every theta
has quotient degree 3 is ruled out for a globally minimum counterexample.
This consequence compares against all minimum-degree-three graphs,
not just cubic graphs. It does not prove that arbitrary counterexamples
have a pentagon-cluster factor.

## 5. Verification and sharp controls

Replay from this directory:

    python3 -I verify.py
    python3 mixed.py

The second script imports the adjacent, locally authored verify.py;
Python isolated mode would suppress that import path.
Outputs:
- 10 exact theta port-pair spectra.
- 47,901 zero-D profiles, 2 failures (pure C at m=5,21);
  45,759 one-D profiles, 1 failure (B+D at m=2).
- 120 complete two-block bijections checked; all produce a dyadic lift,
  confirmed in an independently enumerated actual host cycle spectrum.
- 144 deterministic random saturated assemblies (4..20 blocks);
  every test has an actual simple lift, with lengths among 8,16,32,64.
  These are supporting tests, not exhaustive graph enumeration.
- A 35-vertex C-only five-block ring has precisely cycle lengths
  {5,6,15} union {17,...,30}. No dyadic cycle; unused ports are deficient.
- 231 pure and 738 mixed finite induction bases, and all 21 two-turn
  profiles; all required statements pass. Ten pentagon port pairs and
  six alternative-port checks pass.
- Sharp mixed rings: m=4 with one C theta and three E pentagons
  (22 vertices), and m=8 with one D theta and seven E pentagons
  (42 vertices). Independent actual-graph DFS finds no dyadic cycle.
  Each has three unused ports per block, so neither is a counterexample
  to minimum degree three.

The independent checks here refer to distinct path/cycle enumeration
methods versus the arithmetic formula, not an external human reviewer.
The local Yeo theorem is an explicit literature dependency.
No historical Lean archive was rebuilt. The finite induction bases in
Section 4 are computer-assisted, while the theta density theorem uses
the written interval proofs and Yeo.

## 6. Remaining target

The new density theorem eliminates the all-theta extremal structure and
the exact mixed lift reduces a spanning pentagon-cluster factor to
a sharply identified exceptional quotient cycle. The next question is
whether five-port degree saturation can defeat that exceptional routing:
one theta of degree >=4, two singleton cycle bundles, and adjacent turns
on all the pentagons. The explicit deficient rings show why a local
sumset argument alone cannot do this. General mixed-degree graphs without
the partition still require a separate argument.

The Astra workflow 49378627091 was freshly checked: three failed jobs,
three unexpired artifacts, sanitized diagnostics confirmed
credit_balance_exhausted / terminal failed / zero visible output.
No paid retry, Codex Cloud request, secret access or permissions change.
