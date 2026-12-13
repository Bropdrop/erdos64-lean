module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Data.Fintype.Card

/-! Independent specifications of the exterior walk and path packing tests. -/
@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (p : G.Walk v v), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2^k

theorem exterior_barrier {V : Type} (G : SimpleGraph V) (region : Set V) (limit : ℕ)
    (x y r s : V) (left : G.Walk x r) (right : G.Walk y s)
    (avoid : ¬ HasDyadicCycle G) (hx : x ∈ region) (hy : y ∈ region) (distinct : x ≠ y)
    (complements : ∀ n : ℕ, 2 ≤ n → n ≤ limit → ∃ (k : ℕ) (p : G.Walk x y),
      2 ≤ k ∧ p.IsPath ∧ (∀ v ∈ p.support, v ∈ region) ∧ p.length + n = 2^k)
    (outL : ∀ v ∈ left.support.tail, v ∉ region) (outR : ∀ v ∈ right.support.tail, v ∉ region)
    (bound : left.length + right.length ≤ limit) :
    left.support.Disjoint right.support := by
  sorry

theorem exterior_packing {V : Type} [Fintype V] (G : SimpleGraph V)
    (region starts : Finset V) (endpoint : V → V) (walk : ∀ x, G.Walk x (endpoint x))
    (avoid : ¬ HasDyadicCycle G) (inside : starts ⊆ region)
    (simple : ∀ x ∈ starts, (walk x).IsPath)
    (outside : ∀ x ∈ starts, ∀ v ∈ (walk x).support.tail, v ∉ region)
    (complements : ∀ x ∈ starts, ∀ y ∈ starts, x ≠ y → ∀ n : ℕ,
      2 ≤ n → n ≤ (walk x).length + (walk y).length →
      ∃ (k : ℕ) (p : G.Walk x y), 2 ≤ k ∧ p.IsPath ∧
        (∀ v ∈ p.support, v ∈ region) ∧ p.length + n = 2^k) :
    region.card + (∑ x ∈ starts, (walk x).length) ≤ Fintype.card V := by
  sorry

end Erdos64
