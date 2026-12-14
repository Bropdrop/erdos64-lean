module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent specification for bounded jumps in chains of even runs.
All witnesses are simple cycles in the given graph. -/

@[expose] public section
namespace Erdos64

theorem interval_chain_cycle {α : Type} (H : SimpleGraph α)
    (first count : ℕ → ℕ) (last : ℕ)
    (aligned : ∀ r ≤ last, 2 ∣ first r)
    (witnesses : ∀ r ≤ last, ∀ a ≤ count r, ∃ u : α, ∃ q : H.Walk u u,
      q.IsCycle ∧ q.length = first r + 2 * a)
    (step : ∀ r < last, first (r + 1) ≤ first r + 2 * count r + 2)
    (e : ℕ) (power : 2 ≤ e)
    (lower : first 0 ≤ 2 ^ e) (upper : 2 ^ e ≤ first last + 2 * count last) :
    ∃ u : α, ∃ q : H.Walk u u, q.IsCycle ∧ q.length = 2 ^ e := by
  sorry

theorem interval_chain_dyadic {α : Type} (H : SimpleGraph α)
    (first count : ℕ → ℕ) (last : ℕ)
    (aligned : ∀ r ≤ last, 2 ∣ first r)
    (witnesses : ∀ r ≤ last, ∀ a ≤ count r, ∃ u : α, ∃ q : H.Walk u u,
      q.IsCycle ∧ q.length = first r + 2 * a)
    (step : ∀ r < last, first (r + 1) ≤ first r + 2 * count r + 2)
    (enough : 2 * first 0 ≤ first last + 2 * count last + 4) :
    ∃ e : ℕ, 2 ≤ e ∧ ∃ u : α, ∃ q : H.Walk u u, q.IsCycle ∧ q.length = 2 ^ e := by
  sorry

theorem interval_chain_gaps {α : Type} (H : SimpleGraph α)
    (first count : ℕ → ℕ) (last : ℕ)
    (aligned : ∀ r ≤ last, 2 ∣ first r)
    (witnesses : ∀ r ≤ last, ∀ a ≤ count r, ∃ u : α, ∃ q : H.Walk u u,
      q.IsCycle ∧ q.length = first r + 2 * a)
    (budget : ℕ → ℕ)
    (step : ∀ r < last,
      first (r + 1) ≤ 2 ^ budget r * (first r + 2 * count r + 2))
    (e span : ℕ) (power : 2 ≤ e)
    (lower : first 0 ≤ 2 ^ e) (upper : 2 ^ (e + span) ≤ first last + 2 * count last)
    (avoid : ∀ a ≤ span, ¬ ∃ u : α, ∃ q : H.Walk u u,
      q.IsCycle ∧ q.length = 2 ^ (e+a)) :
    span + 1 ≤ ∑ r ∈ Finset.range last, budget r := by
  sorry

end Erdos64
