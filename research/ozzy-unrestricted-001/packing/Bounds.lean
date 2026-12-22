import ControlTheta16
import Mathlib.Tactic

/-! Arithmetic and set-theoretic steps of the Packet 005 audit.
The walk counts, their interpretation and the native search are separate
premises. No certificate is admitted as an axiom. -/

namespace Erdos64.PackingAudit
open ControlTheta16
open scoped BigOperators

/-- Cubic nonbacktracking polynomials and the even trace correction. -/
def walkPoly {R : Type} [CommRing R] (x : R) : ℕ → R
  | 0 => 1
  | 1 => x
  | 2 => x*x - 3
  | n + 3 => x * walkPoly x (n+2) - 2 * walkPoly x (n+1)

def q8 {R : Type} [CommRing R] (x : R) :=
  walkPoly x 8 - walkPoly x 6 - walkPoly x 4 - walkPoly x 2 - 1

def q16 {R : Type} [CommRing R] (x : R) :=
  walkPoly x 16 - walkPoly x 14 - walkPoly x 12 - walkPoly x 10 -
  walkPoly x 8 - walkPoly x 6 - walkPoly x 4 - walkPoly x 2 - 1

theorem row_value : q8 (3 : ℤ) = 257 := by decide

set_option maxHeartbeats 4000000 in
theorem polynomial {R : Type} [CommRing R] (x : R) : q8 x ^ 2 = q16 x + 512 := by
  simp only [q8, q16, walkPoly]
  ring

/-- F and C are indexed by half-length. F also allows a backtrack across
the join, C does not. Compute the cyclic count from the tail formulas. -/
theorem tails (F C : ℕ → ℤ)
    (count : ∀ k : ℕ, 1 ≤ k → k ≤ 8 →
      F k = C k + ∑ j ∈ Finset.range (k-1), (2:ℤ)^j * C (k-1-j)) :
    F 8 - F 7 - F 6 - F 5 - F 4 - F 3 - F 2 - F 1 = C 8 := by
  have h1 := count 1 (by decide) (by decide)
  have h2 := count 2 (by decide) (by decide)
  have h3 := count 3 (by decide) (by decide)
  have h4 := count 4 (by decide) (by decide)
  have h5 := count 5 (by decide) (by decide)
  have h6 := count 6 (by decide) (by decide)
  have h7 := count 7 (by decide) (by decide)
  have h8 := count 8 (by decide) (by decide)
  norm_num [Finset.sum_range_succ] at h1 h2 h3 h4 h5 h6 h7 h8
  linarith

/-- The old partner count may overestimate the number used by a completion. -/
theorem packing {P X : Type} [DecidableEq X] (U : Finset P)
    (fresh : P → Finset X) (old degree : P → ℕ) (pool : Finset X)
    (slots : ∀ p ∈ U, 2 * (3 - degree p) ≤ old p + (fresh p).card)
    (sub : ∀ p ∈ U, fresh p ⊆ pool)
    (sep : ∀ p ∈ U, ∀ q ∈ U, p ≠ q → Disjoint (fresh p) (fresh q)) :
    (∑ p ∈ U, (2 * (3 - degree p) - old p)) ≤ pool.card := by
  calc
    _ ≤ ∑ p ∈ U, (fresh p).card := Finset.sum_le_sum fun p hp => by
      have := slots p hp
      omega
    _ = (U.biUnion fresh).card := (Finset.card_biUnion sep).symm
    _ ≤ _ := Finset.card_le_card (by
      intro x hx
      obtain ⟨p,hp,hx'⟩ := Finset.mem_biUnion.mp hx
      exact sub p hp hx')

/-- The integer correction to Cauchy's inequality. Equality means 1 or 2. -/
theorem correction (x : ℤ) : 3*x - 2 ≤ x*x := by
  by_cases h : x ≤ 1
  · nlinarith [mul_nonneg (show 0 ≤ 1-x by omega) (show 0 ≤ 2-x by omega)]
  · nlinarith [mul_nonneg (show 0 ≤ x-1 by omega) (show 0 ≤ x-2 by omega)]

/-- The off-diagonal entries on one part sum to 258 at each vertex.
Their squares average 510 per vertex across the whole graph. -/
theorem size {V : Type} [Fintype V] [Nonempty V] (v : ℕ)
    (other : V → Finset V) (Y : V → V → ℤ)
    (count : ∀ x, (other x).card + 1 = v)
    (row : ∀ x, (∑ y ∈ other x, Y x y) = 258)
    (trace : (∑ x, ∑ y ∈ other x, Y x y * Y x y) = 510 * (Fintype.card V : ℤ)) :
    133 ≤ v := by
  by_contra! h
  have bound (x : V) : (512 : ℤ) ≤ ∑ y ∈ other x, Y x y * Y x y := by
    have lower := Finset.sum_le_sum (s := other x) (fun y _ => correction (Y x y))
    rw [Finset.sum_sub_distrib, ← Finset.mul_sum, row, Finset.sum_const, nsmul_eq_mul] at lower
    have := count x
    omega
  have le := Finset.sum_le_sum (s := Finset.univ) (fun x _ => bound x)
  rw [trace, Finset.sum_const, Finset.card_univ, nsmul_eq_mul] at le
  have := Fintype.card_pos (α := V)
  omega

/-- Erase the diagonal from the integer even-walk matrix. -/
theorem matrix_bound {V : Type} [Fintype V] [Nonempty V] [DecidableEq V]
    (v : ℕ) (part : V → Finset V) (Y : V → V → ℤ)
    (count : ∀ x, (part x).card = v) (mem : ∀ x, x ∈ part x)
    (diag : ∀ x, Y x x = -1)
    (row : ∀ x, (∑ y ∈ part x, Y x y) = 257)
    (trace : (∑ x, ∑ y ∈ part x, Y x y * Y x y) = 511 * (Fintype.card V : ℤ)) :
    133 ≤ v := by
  refine size v (fun x => (part x).erase x) Y ?_ ?_ ?_
  · intro x
    rw [Finset.card_erase_add_one (mem x), count]
  · intro x
    rw [Finset.sum_erase_eq_sub (mem x), row, diag]
    norm_num
  · simp only [Finset.sum_erase_eq_sub (mem _), diag, neg_mul_neg, one_mul]
    rw [Finset.sum_sub_distrib, trace, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    ring

/-- Finite cubic input kept explicit. The cover statement uses the
Packet 042 16-edge theta. -/
theorem covers {d v : ℕ} (finite : Bound (2*v) 16)
    (hd : 1 ≤ d) (hu : d ≤ v) (C : PermutationCover base (Fin d)) :
    Target C.graph 256 :=
  transfer finite (by decide) hd (by omega) C

theorem through65 (finite : Bound 130 16) {d : ℕ} (hd : 1 ≤ d) (hu : d ≤ 65)
    (C : PermutationCover base (Fin d)) : Target C.graph 256 :=
  covers finite hd hu C

theorem through68 (finite : Bound 136 16) {d : ℕ} (hd : 1 ≤ d) (hu : d ≤ 68)
    (C : PermutationCover base (Fin d)) : Target C.graph 256 :=
  covers finite hd hu C

#print axioms packing
#print axioms correction
#print axioms size
#print axioms row_value
#print axioms polynomial
#print axioms tails
#print axioms matrix_bound
#print axioms covers
#print axioms through65
#print axioms through68
end Erdos64.PackingAudit
