# Long exterior routes in the twelve-cycle case

Use the first exceptional case in [CHAINS.md](CHAINS.md), with
$U=xabcydefghijx$ the full union of the power-length terminal paths.
The ten lettered nonterminals are cubic in H. Call any additional
edge on these twelve vertices a chord. An unused site is a nonterminal
with no chord. Each such site has one edge to $K=H-V(U)$. An exterior
route joins two distinct sites with all interior vertices in K.

There are at most three chords. With three, at least **two different
pairs** of unused sites have exterior routes of lengths $P+1$ or $P+2$
where P is a power of two at least sixteen. The powers may differ.
With two chords, 23 of the 37 locally admissible labeled sets force
an exterior route of length greater than twelve, and six additional
sets force one of length greater than eight.

## Exclusions

An inserted path of length l with new internal vertices is forbidden
if it closes a dyadic cycle with any old path between its ends, or
if it creates a dyadic x,y path. Test the second condition with every
pair of vertex-disjoint paths from x and y respectively to the two
ends, in either order. Such a new terminal path would use edges
outside U. These tests apply also to a family of paths with mutually
disjoint interiors off the rim by inserting them one by one. Chords
are insertions of length one, subject also to the cubic degree limit.

Run `python3 -I check_rim.py` in this directory. The numbers of
surviving chord sets of sizes zero through four are 1,21,37,13,0.
A larger set would have a surviving four-element subset.

## Three chords

There are four unused sites. Write $u'$ for the inner neighbor in K
of site u. For a pair u,v exclude lengths 2,3,5,9 by the insertion
test whenever possible. Then $u',v'$ are distinct and nonadjacent.
Adding their edge in K leaves total deficit at most two. The two
chosen incidences are restored, only the other two may cost deficit,
and all vertices in K originally have degree at least three.
A dyadic cycle in the smaller graph must use the new edge. Opening
and restoring the two rim edges gives an exterior route of length
$P+1$, which must be at least seventeen.

Alternatively exclude lengths 2,3,4,6,10. Identify $u',v'$ instead.
They are distinct, nonadjacent and have no common neighbor. The
merged degree equals the sum of the two old degrees, at least four
since at most two incidences besides the chosen two are lost. Other
vertices together have deficit at most two. A forced cycle must
switch at the merger, yielding an exterior route of length $P+2$
at least eighteen. The script prints the qualifying pairs of both
types and checks their union has size at least two in every case.

Three of the labeled chord sets force an actual power-length
exterior route of length at least sixteen as well. These sets are
$\{ac,df,hj\}$, $\{bg,df,hj\}$ and $\{bg,dh,fj\}$. For each
one the checker finds a single site meeting every allowed insertion
of length two, four or eight. Delete its boundary edge and apply
the [boundary deletion lemma](DEVINE.md). One unit of deficit
on K and three surviving incidences suffice.

## Two chords

There are six unused sites. Choose four distinct sites u,v,w,t and
try adding the edges $u'v',w't'$ in K. If both can be added simply
the same degree count leaves deficit at most two, even when the
new edges share one endpoint. For a threshold $3\le L\le12$,
suppose every exterior route has length at most L. For each of
the two proposed edges the script first requires exclusion of
2,3,5,9 up to L. This precludes a loop, duplicate old edge or
forced cycle using just one new edge.

A forced cycle using both would give two exterior routes of lengths
i,j in $[2,L]$ joining either u to w and v to t, or u to t and v
to w, with $i+j-2$ dyadic. Their interiors are disjoint because
the forced cycle is simple. If the new edges meet, one of these
interiors consists of the shared vertex. Two proposals for the
same edge also give this pattern with $i=j=2$, so include the power
two in this test. When every such pair of insertions fails, the
assumed length ceiling is impossible.

Testing thresholds 12,8,6,5,4,3 in descending order gives first
success counts 23,6,1,1,4,2 respectively. These are sufficient
conditions. The proof does not eliminate the rim, cover the
zero- or one-chord cases with long routes, or imply that a shifted
power route necessarily yields a dyadic cycle.
