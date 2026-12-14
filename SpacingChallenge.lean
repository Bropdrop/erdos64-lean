module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Nat.Fib.Basic

/-! Independent statements for dyadic spacing with a bounded endpoint cost. -/

@[expose] public section
namespace Erdos64

theorem dyadic_spacing (marks : ℕ → ℕ) (last cost : ℕ) (large : 6 ≤ cost)
    (gap : ∀ a b, a < b → b ≤ last → marks a + 2 * cost ≤ marks b)
    (miss : ∀ a b, a < b → b ≤ last → ∀ e : ℕ, 2 ≤ e →
      3 * 2 ^ e ≤ 4 * (marks b - marks a) → 2 ^ e < marks b - marks a + cost)
    (level start stop : ℕ) (bound : stop ≤ last)
    (count : start + Nat.fib (level + 3) ≤ stop + 1) :
    2 ^ (level + 3) < marks stop - marks start + cost := by
  sorry

theorem dyadic_spacing_cycle {α : Type} (H : SimpleGraph α)
    (marks : ℕ → ℕ) (last cost : ℕ) (large : 6 ≤ cost)
    (gap : ∀ a b, a < b → b ≤ last → marks a + 2 * cost ≤ marks b)
    (bands : ∀ a b, a < b → b ≤ last → ∀ n : ℕ,
      marks b - marks a + cost ≤ n → 3 * n ≤ 4 * (marks b - marks a) →
      ∃ u : α, ∃ w : H.Walk u u, w.IsCycle ∧ w.length = n)
    (level : ℕ) (count : Nat.fib (level + 3) ≤ last + 1)
    (span : marks last - marks 0 + cost ≤ 2 ^ (level + 3)) :
    ∃ e : ℕ, 2 ≤ e ∧ ∃ u : α, ∃ w : H.Walk u u, w.IsCycle ∧ w.length = 2 ^ e := by
  sorry

end Erdos64
