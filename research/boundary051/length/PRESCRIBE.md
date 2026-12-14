# Choosing the factor to produce two-vertex separators

There are two useful quantifiers in [the five-path
problem](README.md). In both statements use the primitive
carrier and the seven-assignment setting there.

**One cut, with all other cuts hit.** If the carrier has
order greater than eight, any one proper four-edge cut can
be prescribed to have **all four edges used** by a spanning
2-factor hitting every four-edge cut. Consequently if *every*
cut-hitting factor has a 3-vertex-connected quotient then
dyadic exclusion implies $m\le C(1+b)$ for an absolute $C$.

**Many disjoint cuts, in one factor.** For every fixed
$a,k\ge1$ there exist constants $N,L,\eta,c>0$ with this
property. If the expansion is dyadic-free, $m\ge N$ and
$b\le\eta m$, some spanning 2-factor has at least $cm$
configurations of the following form.

* A four-edge shore $D$ in $U$ is crossed at **all four**
  exits by the factor. The quotient vertices for split
  cycles, numbering one or two, separate all whole cycles
  inside from all whole cycles outside. Each side has at
  least $a$ whole cycles.
* All split cycles are contained in $U$. The union of $D$
  and its split cycles has order at most $L$, and these
  unions are pairwise disjoint across the configurations.
* In each $D$ all six terminal passage lists have $k$
  independent increases of two in the expansion.

Here the factor need not hit four-edge cuts other than the
prescribed ones. Both conclusions concern the full quotient,
leaving no restriction on links or chords elsewhere.

## Prescribing one cut

A proper cut here has at least four sites on either side.
Use the [cut decomposition and supported partitions](../../boundary050/joins/ALL.md).
If the desired cut is not crossed by any other proper cut,
take a supported partition on each side, with all interior
proper cuts hit, and request all four ports on each.
These realizations fit together and hit every proper cut.
Improper cuts with a two-site side are automatic.

If another proper cut crosses it, start the cyclic refinement
with this crossing pair. The order-eight exception is excluded.
In a maximal refinement the desired cut is still a union of
interfaces. Apply the supported partitions inside the sectors
and use every intersector link, exactly as in the closure
step of that proof. This hits every four-edge cut and uses
all edges of the desired one.

Suppose the absolute bound failed along a sequence with
$m\to\infty$ and $b=o(m)$. By [packing](../../boundary049/packing/README.md)
choose a shore inside $U$ above a sufficiently large fixed
lower order bound, and below a fixed upper order bound.
Every 2-factor has at least one whole cycle on the inside.
Otherwise the shore is covered by two disjoint paths,
contrary to the [local path bound](../../boundary048/local/CORES.md#a-uniform-bound-on-passage-coverage)
applied to the shore itself with boundary four. Every
2-factor also has linearly many whole cycles in $U$ by
[the five-path proof](README.md), so there is a whole
cycle on the outside for large $m$. Choose the factor just
constructed at this cut. All its exits belong to split
cycles, so deleting their at most two quotient vertices
separates the two nonempty sets of whole cycles. This
contradicts the assumed 3-vertex-connectivity.

## A positive fraction simultaneously

In fact for any $t$ pairwise disjoint proper shores, a
single spanning 2-factor uses all four exits of at least
$t/3$ of them. Replace each shore by the two adjacent
sites of the [composition argument](../../boundary050/joins/README.md#composition)
with the supported port partition from the matching lemma.
The compressed graph is bridgeless cubic, allowing parallel
links. A noncentral bridge would lift to a bridge, and each
central edge lies on a cycle by connectivity of its shore's
complement after the other substitutions.

Give every edge of this compressed graph weight $1/3$.
Every odd vertex set has odd boundary at least three, so
these weights satisfy Edmonds' perfect matching polytope
conditions, as in the [four-terminal lemma](../../boundary050/joins/README.md#a-four-terminal-matching-lemma).
Consequently some perfect matching contains at least $t/3$
of the central edges, by taking expectations in a convex
decomposition. Its complementary 2-factor uses all four
ports there. At every other replacement the chosen port
set is also supported. Expand to obtain the required
spanning factor in $Q$.

Now take on a surviving sequence a packing covering at
least $m/2$ by shores of sufficiently large fixed minimum
order and fixed maximum order $M$. The minimum can ensure
that every factor has at least $a$ whole cycles in **each**
shore. Indeed with fewer than $a$, the entire shore is
covered by $a+1$ paths, contradicting the local path bound
applied there. Also require the [six-passage property](../../boundary050/length/README.md).
There are $\Omega(m)$ whole cycles in $U$ for every factor,
so the opposite side of every packed shore has at least
$a$ too.

At least $m/(6M)$ shores now have the prescribed all-four
property for a single factor. Discard those touched by
split cycles leaving $U$, at cost $o(m)$ by the path bound.
Discard also those touched by factor cycles of order above
a sufficiently large constant $R$. This costs at most
$m/(12M)$ more, since the long whole cycles in $U$ open
to at most $m/R$ disjoint paths. Both discard estimates
count one distinct site in the disjoint shores per loss.
Greedily keep shores having no shared split cycles. A
retained shore conflicts with at most $2R$ others because
there are at most two split cycles, each of size at most
$R$. A split cycle cannot be wholly inside another disjoint
shore. Thus the indicated unions are disjoint and have
order at most $M+2R$. This proves the second statement,
with uniform constants by the same sequence argument as
in [the mixed case](MIXED.md).

For [laminar restrictions](LAMINAR.md), one can also
require every cut of a full hierarchy containing the
packed cuts to be hit in this second argument.

The single-cut argument uses the supported partitions
inside all nested sectors. The averaging argument requires
control of matching frequencies at the replacements and
does not establish such frequencies for a distribution
restricted to factors hitting every four-edge cut.
