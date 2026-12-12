# One selection against all cycle witnesses

This packet gives two ways to contradict complete coverage and explains
what is still missing. It uses the [exact terminal formulation](../../docs/TERMINAL_SELECTION.md).
Erdős 64 remains open in this work.

## How to force an escape

Let $U$ be a matching of edges outside triangles in a finite simple
graph $F$. Use a nonempty fixed part $A\subseteq U$. A witness at a
selection $S$ is a simple cycle of length $n=P+g$ with $P=2^k$,
$k\ge2$, $0<g<P$, using exactly $g$ edges of $S$ and having no
chord in $S$. Equivalently the lower dyadic power of $n$ is $P$.
A cycle **touches** a switch $e\in U$ if it contains both endpoints,
including the case of a chord. One can start the enumeration after a
nonmatching step, as required by the linear chord check in Lean.

Suppose every $A\subseteq S\subseteq U$ has a witness. Call a witness
old if it works at $A$ and new otherwise. New witnesses have positive
residual $g-|E(C)\cap A|$. An old witness survives exactly when no
edge added to $A$ touches it. A selected chord disqualifies it, and
one extra step puts the count above the required value forever.

**Joint condition.** There must be one $X$ between $A$ and $U$ such that

1. At least one old witness survives at $X$, and every witness at $X$ is old.
2. For **every** nonempty $T\subseteq U\setminus X$ there is a nonempty
   $Y\subseteq T$ such that **at the same selection $X\cup Y$**, new
   witnesses collectively touch every edge of $T$.

Each selected edge of $Y$ must be a step of its covering witness.
An unselected edge of $T$ can also be covered by a chord. The cycles
and powers can differ. No single witness has to cover the whole pool.
If every old witness is touched by some added switch in $U$, then
$X\ne U$ and the second condition has real content. Otherwise the
untouched old witness already blocks every extension.

**Proof.** Maximize $|X|$ among selections having no new witness.
The choice $A$ is possible, and coverage gives an old survivor at $X$.
For fixed $T$, every nonempty $Y\subseteq T$ activates a new witness
at $X\cup Y$. At $Y=\varnothing$ none is active. Take one such witness
per nonempty choice, keeping just this finite list. Let $f_C(Y)$ be
the zero-one indicator of its activity. Then
$$
 \sum_{Y\subseteq T}(-1)^{|Y|}\prod_C(1-f_C(Y))=1.
$$
Expand the product. Each term for a family never active together
vanishes. For any family missing a switch in the union of its touch
sets, flipping that switch preserves its product while reversing the
sign. This cancels the term, including the empty family. Hence some
family jointly active at one nonempty $Y$ touches every switch. This
works with selected chords, without assumptions on degree or parity.

**Contrapositive.** If every candidate $X$ fails one of these tests,
there exists one admissible $S$ containing $A$ with **no** gap witness
at any scale. The [Lean theorem](../../Erdos64/TerminalCapture.lean)
`escape_of_not_joint` has no minimality hypothesis. A separate
`ordinary_capture` applies the signed sum directly to all nonempty
subsets of a pool in an ordinary order-minimum counterexample.
See the [cancellation lemma](../../Erdos64/JointWitness.lean) and
[stability and survival proofs](../../Erdos64/ResidualCapture.lean).

## Why cycles suffice in both terminal cases

Minimize the order and then the number of edges of a nonempty
dyadic-free graph $B$ with total deficit $D=\sum_v(3-\deg v)_+\le1$.
In case C delete a suitable cubic root from a cubic $B$. In case R
delete the unique degree-two root. Write $K$ for the remainder.
Every smaller nonempty graph of deficit at most one has a dyadic
cycle. This is the source of the explicit comparison hypothesis
`OneDeficitBound`. It does not postulate the conjecture at every order.

[Preselection](ports/README.md) now works universally in these two cases.
At most two fixed edges suffice. If a terminal in R is blocked by a
triangle, one may delete it too and use the exterior edges of the
cubic corners. All extensions in $K$ restrict to extensions there.
Thus the working graph $F$ is $K$ or this further deletion. The
quantified [Lean statements](../../Erdos64/ResidualInvariants.lean)
give a qualifying matching and joint condition on $F$ for **every**
admissible extension, plus a Mathlib simple cycle with the exact count.
The size bound of two and the interpretation back in $K$ are detailed
in the written construction.

The [quotient deficit](../../Erdos64/TerminalDeficit.lean) drops by
exactly the number of selected **edges** incident to a degree-two
vertex. [Eligibility](../../Erdos64/TerminalChoice.lean) and
[cycle lifting](../../Erdos64/TerminalCut.lean) then force a cycle,
without any remaining path alternative. The terminal reduction and
choice of a minimum are written arguments.

## Testing the even witnesses

* [Simultaneous marks](ports/MARKING.md) force $X\ne U$ for a cut
  meeting a terminal in R, in particular along a shortest terminal
  path with cubic interior and no triangle edges. In C they do so
  at an induced hexagon with distinct outside neighbors. The latter
  uses the missing $P-2$ paths. [Short witnesses](ports/SHORT.md)
  give a local classification and repair at a blocked terminal.
* [Deletion after contraction](TRANSVERSAL.md) gives a second strategy.
  Find one matching and one set of nonmatching edges hitting every gap
  witness, keeping quotient deficit at most one. The [Lean theorem](../../Erdos64/EvenDeletion.lean)
  forces a surviving witness in every such retained graph. At a matching
  cut it has even length and positive even gap. The written application
  forces exterior path systems for **both** alternating pairings at
  eligible even cycles. A successful deletion test contradicts minimality
  even when the original matching alone has witnesses.
* [Matching residual rows to switches](layers/README.md) supplies a
  constructive sufficient test using maximum bipartite matchings.
  Under coverage every maximum matching image must contain a full
  remaining mark of some old witness. Equality imposes a permanent
  identity and restrictions on odd residuals.
* [Prescribed turns](routes/README.md) in R force power-length and
  shifted paths and a power-length path longer than the girth.
  [Block shortening](routes/BLOCKS.md) proves
  $|V(K)|<8m^4 2^{\lfloor m/2\rfloor}$ for the largest 2-connected
  block order $m$, even with gaps in path spectra. See the
  [ring test](routes/RINGS.md) and [limitation of joins](routes/JOINS.md).
  These are written arguments.

## Controls and the open step

A [53-vertex graph](capture_example/README.md) supplies an actual
four-edge pool where all singletons, all pairs and the full selection
are blocked. Distinct layer counts, full rank and support matching all
pass. Joint capture fails and exactly one nonempty selection escapes.
It has 39 degree-two vertices, so it does not settle either terminal case.

Conversely the [15-vertex control](controls/README.md) blocks **all 215**
admissible matchings, including all 160 qualifying preselections. It has
the sought terminal path of length six. Thus coverage is consistent with
the degree pattern and absence of dyadic cycles in $K$ alone. Discarding
the missing-path hypothesis would lose essential information.

Run `python3 evidence/replay_boundary008.py` for both finite graphs and
77,824 small abstract systems. These checks are external to Lean.
The [independent challenge](../../ResidualChallenge.lean) compares five
theorems with [their solution](../../ResidualSolution.lean).

What remains is to rule out joint coverage **together with** the
terminal path exclusions and global minimality, or obtain another
contradiction. None of the controls or necessary conditions proves
that incompatibility in general.
