module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent specification for connector costs on a cycle of branches. -/

@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2 ^ k

theorem block_costs (f d : ℕ → ℕ) (h k p : ℕ) (hp : 1 ≤ p)
    (mid : ∀ i < h, f i + k ≤ 2 ^ p + k / 4 ∧ 2 ^ p ≤ f i + k + k / 4)
    (branch : ∀ i < h, d i ≤ k / 4)
    (even : ((∑ i ∈ Finset.range h, f i) + (∑ i ∈ Finset.range h, d i)) % 2 = 0) :
    ∃ t : ℕ → ℕ, (∀ i < h, t i ≤ k) ∧
      (∑ i ∈ Finset.range h, (f i + 2 * t i + d i)) = h * 2 ^ p := by
  sorry

theorem block_dyadic {V : Type} (G : SimpleGraph V) (f d : ℕ → ℕ)
    (h k p l : ℕ) (hp : 1 ≤ p) (hl : 1 ≤ l) (order : h = 2 ^ l)
    (mid : ∀ i < h, f i + k ≤ 2 ^ p + k / 4 ∧ 2 ^ p ≤ f i + k + k / 4)
    (branch : ∀ i < h, d i ≤ k / 4)
    (even : ((∑ i ∈ Finset.range h, f i) + (∑ i ∈ Finset.range h, d i)) % 2 = 0)
    (cycles : ∀ t : ℕ → ℕ, (∀ i < h, t i ≤ k) → ∃ (v : V) (w : G.Walk v v),
      w.IsCycle ∧ w.length = ∑ i ∈ Finset.range h, (f i + 2 * t i + d i)) :
    HasDyadicCycle G := by
  sorry

end Erdos64
