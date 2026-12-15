# Exact necklace transfer for two-terminal obstructions

15 December 2026. Written mathematical reduction and arithmetic verification. This does not prove or disprove Erdős #64 and does not supply a graph meeting the hypotheses below.

## 1. Exact graph construction

Let F be a finite connected simple graph with two distinct vertices a,b of degree exactly two. Require every other vertex to have degree at least three and require F to have no simple cycle of power-of-two length at least four. Let

    S = {length(P)+1 : P is a simple a–b path in F}.

For any integer t>=3, take t vertex-disjoint copies F_i and add b_i–a_(i+1), with indices modulo t. The resulting graph N_t is finite, simple, and has minimum degree at least three. Its simple cycles either lie in one copy of F or have lengths in the exact t-fold Minkowski sum tS.

Proof. A cycle crossing a copy boundary must use both of the only two exterior edges at that copy. Its projection on the copy ring therefore uses every ring edge. Within each visited copy it is exactly one simple a–b path: it cannot have an extra visit because the boundary has only two edges. Conversely independently choosing one such path in every copy produces one simple cycle. The t added edges account for the +1 in S. All vertices gain precisely the missing incidences at the two terminals. Thus if tS contains no power of two, N_t is a genuine counterexample to #64.

This is a conditional transfer from a two-deficit obstruction, not an assertion that every such obstruction transfers. It explicitly accounts for the extra cycles introduced by joining copies.

## 2. Three constructive transfer criteria

Put m=min S, M=max S. For |S|>1 put

    h = gcd{s−m : s in S},       g = gcd S = gcd(m,h).

Each of the following supplies an actual integer t and hence a counterexample, IF an eligible F exists.

1. **Singleton spectrum.** If S={s}, choose t=3. The sole crossing length is 3s, which has an odd divisor.
2. **Residue obstruction.** If h has an odd divisor d>1, choose t=d. Every crossing length is 0 modulo d. If h is a power of two but g<h, choose t=3. Writing g=2^v, all sums of three elements of S have exactly 2-adic valuation v and are strictly larger than 2^v, so none is a power of two.
3. **Narrow spectrum.** If M<2m, choose k large enough that 2^k(2m−M)>mM and t=floor(2^k/m)+1>=3. Then 2^k<tm<=tM<2^(k+1), so every crossing length lies strictly between successive powers.

The residue case uses only congruence of all terminal path lengths; an odd divisor common to S itself is unnecessary. Consequently, if #64 is true, every eligible F must have

    |S|>=2,       h=g=2^q for some q>=0,       M>=2m.

These are necessary conditions on a hypothetical two-deficit obstruction, not contradictory conditions. They do not establish the stronger two-deficit conjecture.

## 3. Finite test for every sufficiently broad necklace spectrum

Suppose h=g=2^q and M>2m. Divide S by h and call the resulting set A, with a=min A and b=max A. Let D=b−a and Q={s−a:s in A}. Then 0,D belong to Q and gcd Q=1.

For each residue r modulo D choose a shortest directed path from 0 to r in the Cayley graph whose increments are Q minus {0,D}. Write k_r for its number of increments and v_r for their ordinary integer sum, taking k_0=v_0=0. Such paths exist because gcd Q=1. When D=1, only the zero residue is needed. Define

    B=max_r v_r,       C=max_r(D k_r−v_r).

For every nonnegative integer t, the exact sumset tA contains every integer in

    [ta+B, tb−C].

Proof. For any x in [B,tD−C], choose its residue r. Then x=v_r+jD for a nonnegative integer j. It uses k_r+j=(x+Dk_r−v_r)/D<=t elements of Q. Pad with zero increments. This proves the interval claim without extrapolation from finite tests.

Let

    T=max(3, ceil((2B+C)/(b−2a))).

For every t>=T, the interval's upper endpoint is at least twice its lower endpoint. Hence it contains a power of two, whose product by h is also a power of two. Every necklace N_t with t>=T therefore contains a dyadic cycle. If one wants to know whether ANY necklace with t>=3 transfers F to a counterexample, it suffices to compute the finitely many exact sumsets tS for 3<=t<T.

## 4. The boundary M=2m and a complete finite decision procedure

Keep h=g=2^q, normalize by h, and now let min A=a and max A=2a. Compute B,C using the preceding residue-path construction with D=a. Define Q=A−a and Q'=2a−A. Both contain 0,a and have gcd one. For a finite nonnegative set R, write <R> for its additive semigroup (arbitrarily many summands, including the empty sum).

Compute these finite lists:

- lower gaps: x in {0,...,B−1} not in <Q>;
- upper gaps: y in {0,...,C−1} not in <Q'>;
- E_m: the eventual repeating residues of 2^k modulo m, computed by iterating until a residue repeats.

A lower gap is **active** if x mod a belongs to E_a. An upper gap is active if −y mod 2a belongs to E_(2a). Put

    T0=max(3, B+C+1, 2a).

**If any active gap exists**, infinitely many necklaces fail to have a dyadic cycle. For an active lower gap, choose arbitrarily large P=2^k with P≡x (mod a), and put t=(P−x)/a>=T0. For an active upper gap, choose P≡−y (mod 2a) and put t=(P+y)/(2a)>=T0. In either construction the only power of two in [ta,2ta] is P, and it is absent from tA.

**If no active gap exists**, every t>=T0 has a dyadic length in tA. Exact convolution for 3<=t<T0 therefore decides all remaining cases.

Proof. The bulk interval is [ta+B,2ta−C]. A power P in [ta,2ta] is attained immediately if it is an endpoint. Otherwise it is unique. If it is in the bulk, it is attained by section 3. If it is below the bulk, x=P−ta<B. Membership P in tA is equivalent to x in tQ. Because t>=T0>x, this in turn is equivalent to membership in <Q>: every representation of x by positive integers uses at most x summands, and zeros pad the representation to t. The same reasoning above the bulk uses y=2ta−P<C and Q'. The bulk is nonempty because ta>=t>B+C. Also P>=ta>=2a² ensures its exponent is at least v2(2a), so its residues are in the eventual power orbits. An absent P therefore gives an active gap. Conversely an active gap recurs for infinitely many exponents. Once t>=T0, x<t or y<t ensures the indicated P is strictly between the endpoints and is the unique candidate power; absence follows from semigroup nonmembership. A gap is never zero, since zero belongs to every such semigroup. QED.

The cases in sections 2–4 are exhaustive. They give a **complete finite algorithm** for deciding whether any t>=3 has tS disjoint from the powers of two. The algorithm either constructs such a t or certifies that every t>=3 has a dyadic sum. Extracting S from a graph can be costly; the theorem bounds the separate search over the number of copies of that fixed graph.

Two abstract boundary controls illustrate the distinction. For A={3,5,6}, the lower gap x=1 is active modulo 3, and t=5 already fails (with an infinite family at larger t). For A={3,4,6}, there are no active gaps; the finite check below T0=7 succeeds, so every t>=3 has a dyadic sum. These are integer spectra, not claims that an eligible graph realizes either one.

This result can prevent unbounded searches over the number of copies of a fixed two-terminal candidate. It does not bound the order of F or establish that an eligible F exists.

## 5. Checks and negative controls

The companion verifier exhausts finite integer spectra in a stated small universe and checks the interval and eventual-hit bounds by direct bitset convolution. These are arithmetic tests, not a search over all eligible graphs.

Two actual dyadic-free graph controls show why the degree hypotheses are essential. A triangle with two named terminals has S={2,3}; five copies in a ring have no dyadic cycle, but the five third triangle vertices remain degree two. A pentagon with adjacent terminals has S={2,5}; three copies in a ring also have no dyadic cycle, but nine vertices remain degree two. Neither is a counterexample to #64.

For an independent falsification attempt at the stronger two-deficit conjecture, all simple cycles of each of the four 24-vertex cubic bases from research/boundary004/base_certificates.json were enumerated. Every one-edge deletion still contains a C16. The minimum remaining C16 counts over the 36 edge choices are respectively 133,119,71,70. Thus these 144 edge deletions supply no two-deficit obstruction. This finite failure is not evidence that the stronger conjecture holds generally.

No Lean formalization or claim of mathematical priority is made.

## 6. A stronger residue test using degree-four identifications

For unrestricted #64 there is an additional safe construction. At each of the t>=3 joins, either add the edge b_i–a_(i+1), or identify those two terminals. Identification gives a vertex of degree four; adding an edge gives two vertices of degree three. Each original terminal participates in exactly one join, so no two vertices of the same copy are identified. Even if a and b are adjacent in F, distinct copies cannot create duplicate edges when t>=3. The graph remains simple and has minimum degree at least three.

Writing L={length(P):P a simple a–b path in F}, the exact crossing spectrum is now

    tL+c,       0<=c<=t,

where c is the number of joins made by adding an edge. To justify exactness, regard a join made by identification as a zero-edge passage between the corresponding copies. A simple cycle cannot enter a copy and leave through the same join: an identified join supplies only one vertex, which cannot be revisited, while an edge join supplies only one edge, which cannot be retraversed. Thus a cycle meeting more than one copy uses both joins at every copy it visits and projects to the complete copy ring. Its intersection with each copy is one simple terminal path. Conversely such paths concatenate into a simple cycle, because copy interiors are disjoint and each identified terminal is visited just once. This proves the displayed spectrum as an equality, without using an ordinary contraction to preserve unspecified lengths.

If the gcd h of differences between elements of L is even, take t=3 and choose c in {0,1} so that 3 min(L)+c is odd. Every crossing cycle is then odd. If h>1 is odd, take t=h and c=0; every crossing length is divisible by h. If L is a singleton, t=3,c=0 works as well. Consequently an eligible two-terminal graph with any nontrivial period of terminal path lengths would give a counterexample to unrestricted #64. A survivor must satisfy the stronger condition

    gcd{ell−min(L):ell in L}=1.

This implication allows degree-four vertices and therefore must not be silently treated as a cubic-only construction. The complete decision procedure in sections 2–4 concerns the fixed-edge case c=t; no complete decision claim for all mixed joins is needed for this stronger residue criterion.
