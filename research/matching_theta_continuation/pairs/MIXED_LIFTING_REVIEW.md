# Independent review of the concurrent mixed-lifting theorem

15 December 2026. Separate internal mathematical review. No Lean
formalization, external human peer review, or historical priority claim is
made. The unrestricted Erdős–Gyárfás conjecture remains unresolved.

**Verdict: accept Section 4 and its quotient consequences, retaining the
explicit computer-assisted status of its finite induction bases.** The
residual port refinements below also pass. One nonempty-graph qualification
is needed for the additive global bounds elsewhere in the reviewed README.

## 1. Exact reviewed source

Repository: `Bropdrop/erdos64-lean`.

Branch at review: `research/theta-cluster-density`, draft PR 42.

Pinned commit: `c5c210f7c86ba3adb361657514d30c31d016a30c`.

All paths below are under `research/theta_cluster_density/` at that commit.
The hashes were computed from the fetched UTF-8 source bytes. The Git blob
hash uses the standard `blob <byte count>\0<content>` encoding.

| File | Bytes | SHA-256 | Git blob SHA-1 |
| --- | ---: | --- | --- |
| [README.md](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/README.md) | 16025 | `8b78a0f865e3f037a6b7bf0aec6624392b256d6294380d5af466c2a6120f23bb` | `ccca1e9ba3bee8d8d8d689df1d8b6360bb52313e` |
| [mixed.py](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/mixed.py) | 2826 | `ab39ad5a798a10945f819e5c329566f0afb7d9a4be5c1520c3f9849f1d273e62` | `c63767eb1ebb6e1da426d124b786137f66771ce0` |
| [verify.py](https://github.com/Bropdrop/erdos64-lean/blob/c5c210f7c86ba3adb361657514d30c31d016a30c/research/theta_cluster_density/verify.py) | 6796 | `da75347d85052c9c1030ffcdc3ea09c40b30aaf9830a09008f8e526598864f9c` | `be97f02fd07257c7f07d143af8bd4cbd0cbbcc5a` |

This review concerns the pinned files, not later changes to the live branch.
The concurrent source remains separate from our already preserved packet at
`577ea127e170286d5536cc108c4cff518350b8f1` on
`research/theta-regions-matching`.

## 2. Label convention

The concurrent source labels the theta paths

    u-a-v,  u-b-c-v,  u-d-e-v.

Its charged contribution sets, including one exterior link, are

    A={3,4,6,7},  B={2,5,6},  C={3,5,6},  D={4,5,7}.

For pentagons, E={2,5} denotes adjacent ports and F={3,4} nonadjacent ports.
These are exact simple-path spectra.

**The letter convention differs from THETA_REGIONS.md:** the concurrent
source's A,B,C,D correspond respectively to that note's D,A,B,C. This
review uses the concurrent convention throughout.

## 3. The all-order arithmetic reduction is valid

For a simple quotient cycle of dyadic length m>=4, let q count its non-E
turns. The reduction to finite bases preserves the desired total 4m:

- Three E turns can contribute 12.
- Two identical non-E turns can contribute 8, for each of A,B,C,D,F.
- If E is present, removing E triples leaves an E count of 1,2,or 3.
- If q>=6, two of its five possible non-E types coincide. Removing this
  pair keeps q>=2 and eventually leaves q in {2,3,4,5}.
- Without E, repeated-pair removal reaches the checked pure base sizes
  3,4,5. For a dyadic starting length it is enough to reach size four;
  the other checked sizes make the arithmetic assertion stronger.

Thus the 738 mixed and 231 pure base checks suffice at every order. This is
a valid computer-assisted induction, not extrapolation from a size cap.

For q=1, if the lone non-E contribution is s, every sum is

    2m-2+s+3k,  0<=k<=m-1.

The target 4m requires s congruent to 2m+2 modulo three. Whenever that
congruence is satisfied, k=(2m+2-s)/3 lies in the required interval because
m>=4 and 2<=s<=7. Type B additionally realizes 2m using s=2,k=0.
The only failures are therefore

    C when m=4^j,
    D when m=2*4^j,

within the stated m>=4 range. In either failure every attainable sum is
strictly between 2m and 8m, so there is no other power of two to consider.
The claim of no dyadic single-pass lift in those exceptional profiles is
correct. It does not exclude a different route through the ambient graph.

## 4. Multiplicity and quotient consequences are valid

The complete two-turn computation has only the failures B+D and E+D.
Consequently a dyadic-free assembly permits at most one link between two
pentagons, and at most two between a pentagon and theta or two thetas.
A theta-pentagon double uses D at the theta and E at the pentagon; a
theta-theta double uses B at one end and D at the other. Three links are
impossible because the necessary B/D pair types cannot cover all three
unordered pairs among three distinct theta ports.

In a cubic graph partitioned into the stated induced blocks, all five
ports of every block are saturated. Multiplicity at most two therefore
gives minimum degree at least three in the underlying simple quotient.
Every dyadic quotient cycle must have exactly one theta and E turns on
all other, pentagon, vertices.

The two cycle bundles incident to that theta must be singletons. A doubled
theta-pentagon bundle uses one of the D pairs be or cd. For the other cycle
port z, switching between the two double-bundle ports gives either A/A or
B/C. Choosing A or B produces a lift. If the switch changes the adjacent
pentagon turn from E to F, the resulting q>=2 is covered by the general
arithmetic theorem. Hence that possibility does not create a gap.

For a globally minimum-order actual counterexample with this partition,
the smaller simple quotient has a dyadic cycle by comparison with all
finite simple minimum-degree-three graphs. The comparison class correctly
includes mixed-degree graphs. The argument does not establish that every
counterexample has such a partition.

## 5. Independent audit of the sharper port restrictions

These conclusions are conditional on a theta occurring on a dyadic simple
quotient cycle, whose two incident bundles have just been shown singleton.

**C turn forces quotient degree five.** If the cycle uses bd or ce, the
remaining three ports are respectively {a,c,e} or {a,b,d}. Their pairs
have only types A and C. Any doubled theta bundle would require a B or D
pair, so no doubled bundle remains possible. All five bundles are single.

**A B double excludes the vertex from every dyadic quotient cycle.** If
the double uses bc or de, the remaining ports have pair types A,A,B. None
is a residual C or D cycle turn.

**Degree four forces a complementary D pair.** At quotient degree four
the five links consist of one double and three singleton bundles. The
preceding argument excludes a B double. If the double is be or cd, the
remaining ports are respectively {a,c,d} or {a,b,e}, with pair types
A,A,D. The cycle therefore uses the complementary D pair, leaves the
singleton at a unused, and has length 2*4^j.

**Degree three is impossible on the cycle.** Five ports distributed among
three neighbors with multiplicity at most two have multiplicities 2,2,1.
They provide only one singleton bundle.

A degree-four theta with a B double can still exist away from these
cycles. The degree-four D conclusion must retain its conditional scope.
The separately authored follow-up proof is
[MIXED_RESIDUAL_PORTS.md](MIXED_RESIDUAL_PORTS.md).

## 6. Scope caveat outside Section 4

Section 3 of the reviewed README gives additive global bounds with a 5/9
term and lower bounds on the number of vertices outside theta clusters.
Its t=0 argument invokes n>=4. Those statements require a **nonempty**
cubic graph; the empty graph would violate the positive additive term.
This is a minor missing qualifier, not a gap in Section 4 or in its
application to actual counterexamples, which are nonempty by definition.

## 7. Checks actually executed

The reviewer ran a separate standard-library Python program through
`python3 -` with a quoted heredoc. It did not import either reviewed
script. It independently enumerated paths in the explicit theta and
pentagon, used integer bitsets for contribution sums, and checked:

- All ten theta and ten pentagon port pairs, recovering all six spectra.
- All 231 pure and 738 mixed induction bases.
- All 21 two-turn profiles; only BD and DE fail.
- All 21,762 unordered profiles at m=4,8,16; exactly the three predicted
  exceptional profiles fail.
- The remaining pair types after consuming each B,C,D port pair.

No separate checker file or JSON receipt existed after that stdin run.
For preservation, its executed source and observed output follow here.
This review does not claim to have rerun the source branch's random
assembly tests or its complete graph-control suite. No new optional test
was run when saving this document.

### Executed independent checker

```python
from itertools import combinations, combinations_with_replacement
from collections import Counter
TG=[(0,2),(2,1),(0,3),(3,4),(4,1),(0,5),(5,6),(6,1)]
PG=[(i,(i+1)%5) for i in range(5)]
def passage(edges,u,v):
 adj={}
 for x,y in edges:adj.setdefault(x,set()).add(y);adj.setdefault(y,set()).add(x)
 lengths=set()
 def walk(x,seen):
  if x==v:lengths.add(len(seen));return
  for y in adj[x]-seen:walk(y,seen|{y})
 walk(u,{u});return tuple(sorted(lengths))
T={frozenset((2,p)):'A' for p in (3,4,5,6)}
T.update({frozenset(p):s for p,s in [((3,4),'B'),((5,6),'B'),((3,5),'C'),((4,6),'C'),((3,6),'D'),((4,5),'D')]})
cost={}
for u,v in combinations(range(2,7),2):
 k=T[frozenset((u,v))];got=passage(TG,u,v)
 if k in cost:assert cost[k]==got
 cost[k]=got
for u,v in combinations(range(5),2):
 k='E' if (u-v)%5 in (1,4) else 'F';got=passage(PG,u,v)
 if k in cost:assert cost[k]==got
 cost[k]=got
print('Independent path spectra:',cost)
def sums(word):
 bits=1
 for ch in word:
  old=bits;bits=0
  for x in cost[ch]:bits|=old<<x
 return bits
def dyadic_hit(bits):
 p=4
 while p<bits.bit_length():
  if (bits>>p)&1:return True
  p*=2
 return False
NON='ABCDF'
assert (sums('EEE')>>12)&1
for ch in NON:assert(sums(ch+ch)>>8)&1
pure=mixed=0
for q in (3,4,5):
 for z in combinations_with_replacement(NON,q):assert(sums(z)>>(4*q))&1;pure+=1
for e in (1,2,3):
 for q in (2,3,4,5):
  for z in combinations_with_replacement(NON,q):assert(sums(z+('E',)*e)>>(4*(q+e)))&1;mixed+=1
bad=[]
for pair in combinations_with_replacement('ABCDEF',2):
 if not dyadic_hit(sums(pair)):bad.append(''.join(pair))
assert bad==['BD','DE']
checked=badprofiles=0
for m in (4,8,16):
 for z in combinations_with_replacement('ABCDEF',m):
  q=m-z.count('E');failure=not dyadic_hit(sums(z))
  expected=q==1 and ((m%3==1 and z.count('C')==1) or(m%3==2 and z.count('D')==1))
  assert failure==expected,(m,z,failure)
  checked+=1;badprofiles+=failure
print('Finite base pure/mixed:',pure,mixed)
print('All digon failures:',bad)
print('Dyadic-length unordered profiles checked:',checked,'exception profiles:',badprofiles)
for name,pair in [('C',(3,5)),('C',(4,6)),('B',(3,4)),('B',(5,6)),('D',(3,6)),('D',(4,5))]:
 other=set(range(2,7))-set(pair)
 available=[(''.join(map(str,p)),T[frozenset(p)]) for p in combinations(sorted(other),2)]
 print('Used',name,pair,'remaining types',available)
print('PASS')
```

### Observed output

```text
Independent path spectra: {'A': (3, 4, 6, 7), 'B': (2, 5, 6), 'C': (3, 5, 6), 'D': (4, 5, 7), 'E': (2, 5), 'F': (3, 4)}
Finite base pure/mixed: 231 738
All digon failures: ['BD', 'DE']
Dyadic-length unordered profiles checked: 21762 exception profiles: 3
Used C (3, 5) remaining types [('24', 'A'), ('26', 'A'), ('46', 'C')]
Used C (4, 6) remaining types [('23', 'A'), ('25', 'A'), ('35', 'C')]
Used B (3, 4) remaining types [('25', 'A'), ('26', 'A'), ('56', 'B')]
Used B (5, 6) remaining types [('23', 'A'), ('24', 'A'), ('34', 'B')]
Used D (3, 6) remaining types [('24', 'A'), ('25', 'A'), ('45', 'D')]
Used D (4, 5) remaining types [('23', 'A'), ('26', 'A'), ('36', 'D')]
PASS
```
