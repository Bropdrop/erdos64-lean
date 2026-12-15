# Independent audit of the subcubic pentagon matching bound

15 December 2026. Separate algebraic and proof audit by the global-descent
agent. This review concerns the proposed extension of the cluster theorem to
finite simple subcubic C3/C4/C8-free graphs. No broad numerical search was
needed or performed for this audit.

## Audited conclusion

Let N be the order of G, D=sum_v(3-deg_G(v)), a its number of isolated
pentagon clusters, and F the spanning subgraph of edges lying on no pentagon.
Then

    26 nu(F) >= 5N + 10a - 7D.

The pentagon-cluster proof in PENTAGON_CLUSTERS.md is valid for maximum degree
three: clusters are induced C5s or induced theta(2,3,3)s. Minimum degree and
connectivity are unnecessary for the conclusion above.

## 1. The weighted matching lemma

For any finite simple triangle-free graph F of maximum degree three, let n_i
count its vertices of degree i. Then

    26 nu(F) >= 7n_1 + 6n_2 + 5n_3.                     (1)

Take a maximum matching M. Unmatched nonisolated vertices have no unmatched
neighbors. Moreover the two endpoints of a matched edge cannot both have
unmatched neighbors. Distinct such neighbors would give an augmenting
three-edge path; a common such neighbor would give a triangle.

Give a nonisolated vertex of degree d weight 8-d. Its weight is at most 7d.
Thus the total weight of unmatched nonisolated vertices is at most seven
times the number of incidences from them to matched vertices. A matched edge
with endpoint degrees i,j has at most max(i,j)-1 such incidences, all at one
endpoint. Charge them to that matched edge together with its two endpoints.

The possible total charges are:

| Endpoint degrees | (8-i)+(8-j)+7(max(i,j)-1) |
|---|---:|
| 1,1 | 14 |
| 1,2 | 20 |
| 1,3 | 26 |
| 2,2 | 19 |
| 2,3 | 25 |
| 3,3 | 24 |

Every charge is at most 26. Isolated vertices have no weight in (1). This
proves (1), with no requirement on longer augmenting paths.

The coefficient is exact: a single K1,3 has matching number one and weighted
sum 5+3*7=26.

## 2. Exact cluster and deficit accounting

Let b count theta clusters. Let q_i count vertices outside every pentagon
whose degree in G is i, including q_0 isolated vertices. Let c be the number
of degree-two ports in the clusters; all other ports have degree three.
The theta branch vertices have degree exactly three and cannot be deficient.

The vertex and deficit identities are

    N = 5a + 7b + q_0 + q_1 + q_2 + q_3,
    D_out = 3q_0 + 2q_1 + q_2,
    D = c + D_out.

Removing all pentagon edges leaves one F-edge at each degree-three port and
none at each degree-two port. Outside the clusters, degrees are unchanged.
Consequently

    n_1(F) = 5(a+b) - c + q_1,
    n_2(F) = q_2,
    n_3(F) = q_3.

Direct substitution yields the exact identity

    U := 7n_1(F)+6n_2(F)+5n_3(F)
       = 5N + 10a - 7D + 8D_out - 8q_0.                (2)

The correction term is nonnegative because

    D_out - q_0 = 2q_0 + 2q_1 + q_2 >= 0.

Combining (1) and (2) proves the claimed bound. This calculation remains valid
with disconnected graphs, isolated vertices, and isolated pentagon or theta
components.

**Notation caution:** the earlier cubic note uses n0 for all vertices outside
pentagons. The subtracted term in (2) counts only degree-zero vertices q_0;
it must not be replaced by that earlier n0.

## 3. Exact small controls and sharpness

- A lone C5 has N=5, a=1, D=5 and nu(F)=0. The claimed numerator is zero.
  Thus the coefficient seven on D cannot be lowered while retaining 5N+10a.
- A lone theta(2,3,3) has N=7, a=0, D=5 and nu(F)=0, again giving equality.
- A lone isolated vertex has N=1, D=3, D_out=3, q_0=1, U=0. The exact
  identity reads 0=5-21+24-8, checking the isolate correction explicitly.
- The cubic 130-vertex sharpness graph in the primary note has D=a=0 and
  nu(F)=25=5N/26. The generalized statement therefore preserves the sharp
  leading coefficient already demonstrated there.

## Review result

PASS. The weighted matching argument, endpoint capacity bound, exact deficit
identity and handling of isolated vertices are valid under the stated
hypotheses. The cluster proof's two-cycle intersection and no-third arguments
were also read and no gap was found. This audit does not assert a theorem for
graphs of degree greater than three or prove that a global counterexample
must lie in the subcubic/triangle-free class.
