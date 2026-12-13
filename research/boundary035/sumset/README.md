# A residue seed and consecutive cycle lengths

## What is proved in Lean

[TerminalSumset.lean](../../../Erdos64/TerminalSumset.lean) proves three
theorems. The [independent statement](../../../SumsetChallenge.lean)
uses the same Mathlib finite sets, walks and simple cycles.

* `Erdos64.terminal_sumset_seed` takes $n$ nonempty finite sets of
  integers $A_i$, each of diameter at most $b$, and a nonzero integer
  $g$. Every common divisor of the differences in **each** $A_i$
  must divide $g$. This includes testing zero as a possible common
  divisor, excluding singletons. A seed $B\subseteq[0,b)$ must meet
  every residue modulo $g$ present in that integer window.
  If $n+|B|\ge b$, the sum $B+A_1+\cdots+A_n$ contains
  **$n+|B|$ consecutive integers**, with an actual choice of summands
  at each point.
* `Erdos64.terminal_sumset` takes $b>0$, $g=1$ and the singleton
  seed $\{0\}$. If $n+1\ge b$, the sum of the $n$ sets contains
  $n+1$ consecutive integers.
* `Erdos64.terminal_sumset_cycles` takes the seed hypotheses with
  $b>0$ and a simple graph. Region $i$ meets earlier regions only
  at its entry $x_i$, and realizes every length in $A_i$ by a simple
  path to $x_{i+1}$ supported there, indexing from zero. For each
  $y\in B$ a given simple path back from $x_n$ to $x_0$ has length
  $c+y$ for a fixed integer $c$, and its interior avoids all regions.
  Every possible sum including this return must be at least three.
  The graph has $n+|B|$ consecutive **simple cycle** lengths. Each
  witness is a simple forward path followed by one of those returns.

For the arithmetic proof, translate partial sums to retain points of
$[0,b)$. If adding any translate $A_i-w$ with $w\in A_i$ gives no
new point, membership is preserved under every difference step
staying inside the window. With $u=\max A_i-\min A_i$, membership
then agrees with its periodic extension from $[0,u)$. Each
$a-\min A_i$ is a period, since wrapping around uses $a-\max A_i$.
The least positive period divides every period by division with
remainder, so it divides $g$. The seed now forces the entire window.
Thus each step can gain a point until the window fills. Each remaining
set extends a full run by at least one using its two extremes.
The graph theorem uses [series composition](../../../Erdos64/TerminalSeries.lean)
for the selected lengths and checks the closing path separately.

## Through an actual edge

Here and below the graph reductions and parameter improvements are
**written arguments**. Let $G$ be a finite simple 3-vertex-connected
graph, $xy$ an edge, $H=G-xy$ nonbipartite, and $s,S$ the extreme
lengths of simple cycles through $xy$. Suppose the $\ell$ interior
[reversible-edge layers](../../boundary034/rotations/README.md)
have at most $a$ vertices each, $a\ge2$. Set
$$
             b=3(a-1),\qquad F=(3b-2)(a-1)-(b-1).
$$
If $\ell\ge 3b-2$, the cycles through $xy$ realize **every integer**
in $[s+F,S-F]$ and a run of at least $\lceil\ell/3\rceil$
consecutive lengths even when that interval is empty.

Use the [opposite-parity move](../../boundary034/rotations/EDGE.md#independent-choices-and-the-two-parities)
in a segment of one or two layers. Its two choices differ by at
most $2(a-1)\le b-1$. Subtracting their minimum gives a two-point
seed meeting both parities. On either side of the segment group
the layers in triples **starting next to the segment**. At most
four layers remain ungrouped, so the number $n$ of triples is at
least $\lceil(\ell-6)/3\rceil\ge b-2$.

Prescribe the boundary cuts consistently with the move. Include
a variable terminal cut in the move itself when necessary.
Each triple has diameter at most $3(a-1)$ in its attainable
lengths, counting one fixed unit per cut. By the
[middle-layer weight argument](../../boundary034/rotations/INTERVAL.md#three-consecutive-layers-suffice-for-gcd-one),
every common divisor of the differences divides two. Thus the
seed theorem with $g=2$ gives $n+2\ge\lceil\ell/3\rceil$
consecutive sums. The constantly counted cuts, unchanged layers
and closing edge only translate the sums. All choices concatenate
to simple paths on disjoint layers and close through the given edge.

For the central interval reserve just $b-2$ triples, still taking
those closest to the selected segment on each side. Together they
form **one** segment of at most $3(b-2)+2$ layers with a run of
$b$ consecutive attainable contributions. Fix its boundary choices.
Outside, changing one cut at a time and then individual internal
paths connects any two choices by moves of size at most $2(a-1)$,
as in the [earlier proof](../../boundary034/rotations/EDGE.md#filling-a-common-interval).
Adding the reserved run therefore fills a single interval. Each
outside choice is compatible with every member of the run.

Starting from a shortest cycle, switch to the **largest** member
of the run. In addition to the reserved layers this changes at
most two neighboring layers. The cost is at most $(3b-2)(a-1)$.
Now use the smallest member with the same outside choices, saving
$b-1$. Thus the filled interval starts at most at $s+F$. Starting
from a longest cycle and performing the reverse comparison gives
an endpoint at least $S-F$.

## In the two-deficit minimum

For the global minimum with terminals $x,y$, use the notation
$d,D$ for the extreme simple terminal path lengths, and the same
$a,b$ as above. Set
$$
                r=b-1,\qquad E=(3r+1)(a-1)-r .
$$
For $\ell\ge3r$ the paths realize every integer in $[d+E,D-E]$
and a run of at least $1+\lfloor\ell/3\rfloor$ consecutive lengths.

Indeed here [each triple has gcd one](../../boundary034/rotations/INTERVAL.md#three-consecutive-layers-suffice-for-gcd-one),
so all full triples with prescribed boundary cuts give the run by
the singleton-seed theorem. For the interval use just the first
$r$ triples. Only one additional layer can change in matching
the exterior, and the same endpoint comparison saves $b-1=r$.

The [prefix argument](../../boundary034/rotations/INTERVAL.md#locating-a-power-within-the-interval)
therefore gives a $2Q$-cycle through $xy$ in the **completion**
when $Q$ is a power of two, $Q\ge2a$ and
$Q+a+E\le d+1\le2Q-E$. These inequalities still imply enough
layers, since $d+1\ge2a+3E$ and
$$
         2a+3E-\big(a(3r-1)+2\big)=6a-5+6r(a-2)>0,
         \qquad d+1\le a\ell+2 .
$$
The completion edge may be artificial. Neither application forces
enough layers in an arbitrary minimum counterexample.
