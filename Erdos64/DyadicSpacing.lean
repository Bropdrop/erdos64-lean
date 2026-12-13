module

public import Mathlib.Data.Nat.Fib.Basic
public import Mathlib.Combinatorics.SimpleGraph.Paths

/-!
# Dyadic intervals and the spacing of marks

If no pair of marks is in the prescribed band around a power of two, the span
grows by a factor of two for each Fibonacci step in the number of marks. One
spare gap absorbs the two endpoint errors in the induction.
-/

@[expose] public section
namespace Erdos64

/-- A Fibonacci bound with a uniform additive error in the forbidden intervals. -/
theorem dyadic_spacing (x : ℕ → ℕ) (m c : ℕ) (error : 6 ≤ c)
    (sep : ∀ i j, i < j → j ≤ m → x i + 2 * c ≤ x j)
    (avoid : ∀ i j, i < j → j ≤ m → ∀ t : ℕ, 2 ≤ t →
      3 * 2 ^ t ≤ 4 * (x j - x i) → 2 ^ t < x j - x i + c)
    (k i j : ℕ) (endpt : j ≤ m) (many : i + Nat.fib (k + 3) ≤ j + 1) :
    2 ^ (k + 3) < x j - x i + c := by
  induction k using Nat.twoStepInduction generalizing i j with
  | zero =>
    have h : Nat.fib (0 + 3) = 2 := by decide
    have hgap := sep i j (by omega) endpt
    have hband := avoid i j (by omega) endpt 3 (by decide)
    exact hband (by omega)
  | one =>
    have h : Nat.fib (1 + 3) = 3 := by decide
    have hgap := sep i (i + 1) (by omega) (by omega)
    have hnext := sep (i + 1) j (by omega) endpt
    exact avoid i j (by omega) endpt 4 (by decide) (by omega)
  | more k h₀ h₁ =>
    have recf : Nat.fib (k + 2 + 3) = Nat.fib (k + 3) + Nat.fib (k + 1 + 3) :=
      Nat.fib_add_two (n := k + 3)
    have fa : 0 < Nat.fib (k + 3) := Nat.fib_pos.mpr (by omega)
    have fb : 0 < Nat.fib (k + 1 + 3) := Nat.fib_pos.mpr (by omega)
    let b := i + Nat.fib (k + 3)
    have l := h₀ i (b - 1) (by omega) (by omega)
    have r := h₁ b j endpt (by omega)
    have sl := sep (b - 1) b (by omega) (by omega)
    have grow : 2 ^ (k + 1 + 3) = 2 ^ (k + 3) * 2 := pow_succ 2 (k+3)
    have twice : 2 ^ (k + 2 + 3) = 2 ^ (k + 1 + 3) * 2 := pow_succ 2 (k+1+3)
    have leftOrd : x i ≤ x (b - 1) := by
      rcases Nat.eq_or_lt_of_le (show i ≤ b - 1 by omega) with h|h
      · rw [h]
      · have := sep _ _ h (by omega)
        omega
    have rightOrd : x b ≤ x j := by
      rcases Nat.eq_or_lt_of_le (show b ≤ j by omega) with h|h
      · rw [h]
      · have := sep _ _ h endpt
        omega
    exact avoid i j (by omega) endpt _ (by omega) (by omega)

/-- A compatible interval of cycle lengths at each pair of marks suffices. -/
theorem dyadic_spacing_cycle {V : Type} (G : SimpleGraph V) (x : ℕ → ℕ) (m c : ℕ) (error : 6 ≤ c)
    (sep : ∀ i j, i < j → j ≤ m → x i + 2 * c ≤ x j)
    (realize : ∀ i j, i < j → j ≤ m → ∀ z : ℕ,
      x j - x i + c ≤ z → 3 * z ≤ 4 * (x j - x i) →
      ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = z)
    (k : ℕ) (many : Nat.fib (k + 3) ≤ m + 1) (short : x m - x 0 + c ≤ 2 ^ (k + 3)) :
    ∃ t : ℕ, 2 ≤ t ∧ ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = 2 ^ t := by
  by_contra h
  apply (Nat.not_lt.mpr short)
  apply dyadic_spacing x m c error sep _ k 0 m le_rfl (by omega)
  intro i j hij hj t ht hlo
  by_contra! hle
  exact h ⟨t, ht, realize i j hij hj _ hle hlo⟩

end Erdos64
