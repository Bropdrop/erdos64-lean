module

public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent specification for placing a power on a passage spectrum. -/

@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2 ^ k

theorem passage_scale (A : Finset ℕ) (a b w D : ℕ)
    (start : a ∈ A) (parity : (w + a) % 2 = 0) (size : 4 ≤ w + a)
    (reach : 2 * (w + a) ≤ w + b + 2 * D + 4)
    (step : ∀ y ∈ A, a ≤ y → y < b → (w + y) % 2 = 0 →
      ∃ z ∈ A, y < z ∧ z ≤ y + 2 * D + 2 ∧ (w + z) % 2 = 0) :
    ∃ y ∈ A, a ≤ y ∧ (w + y) % 2 = 0 ∧
      ∃ t k : ℕ, t ≤ D ∧ 2 ≤ k ∧ w + y + 2 * t = 2 ^ k := by
  sorry

theorem passage_scale_dyadic {V : Type} (G : SimpleGraph V) (A : Finset ℕ) (a b w D : ℕ)
    (start : a ∈ A) (parity : (w + a) % 2 = 0) (size : 4 ≤ w + a)
    (reach : 2 * (w + a) ≤ w + b + 2 * D + 4)
    (step : ∀ y ∈ A, a ≤ y → y < b → (w + y) % 2 = 0 →
      ∃ z ∈ A, y < z ∧ z ≤ y + 2 * D + 2 ∧ (w + z) % 2 = 0)
    (cycles : ∀ y ∈ A, a ≤ y → (w + y) % 2 = 0 → ∀ t ≤ D,
      ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = w + y + 2 * t) :
    HasDyadicCycle G := by
  sorry

end Erdos64
