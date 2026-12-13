module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent specifications for a choice of extra lengths,
the resulting simple cycle with its closing path, and dyadic placement. -/
@[expose] public section
namespace Erdos64
open Finset

theorem placement_sums (m : ℕ) (extra : ℕ → ℕ)
    (step : ∀ i < m, extra i ≤ 1 + ∑ j ∈ range i, extra j)
    (value : ℕ) (upto : value ≤ ∑ i ∈ range m, extra i) :
    ∃ used : Finset ℕ, used ⊆ range m ∧ (∑ i ∈ used, extra i) = value := by
  sorry

theorem placement_subset {α : Type} (H : SimpleGraph α) (m : ℕ) (port : ℕ → α)
    (region : ℕ → Set α) (cost extra : ℕ → ℕ)
    (meet : ∀ i j, i < j → j < m → ∀ u ∈ region i, u ∈ region j → u = port j)
    (base : ∀ i < m, ∃ P : H.Walk (port i) (port (i+1)),
      P.IsPath ∧ P.length = cost i ∧ ∀ u ∈ P.support, u ∈ region i)
    (alt : ∀ i < m, ∃ P : H.Walk (port i) (port (i+1)),
      P.IsPath ∧ P.length = cost i + extra i ∧ ∀ u ∈ P.support, u ∈ region i)
    (R : H.Walk (port m) (port 0)) (simple : R.IsPath)
    (avoid : ∀ u ∈ R.support, u ≠ port m → u ≠ port 0 → ∀ i < m, u ∉ region i)
    (used : Finset ℕ) (inside : used ⊆ range m)
    (minimum : 3 ≤ (∑ i ∈ range m, cost i) + R.length + ∑ i ∈ used, extra i) :
    ∃ P : H.Walk (port 0) (port m), P.IsPath ∧ (P.append R).IsCycle ∧
      (P.append R).length = (∑ i ∈ range m, cost i) + R.length + ∑ i ∈ used, extra i := by
  sorry

theorem placement {α : Type} (H : SimpleGraph α) (m : ℕ) (port : ℕ → α)
    (region : ℕ → Set α) (cost extra : ℕ → ℕ)
    (meet : ∀ i j, i < j → j < m → ∀ u ∈ region i, u ∈ region j → u = port j)
    (base : ∀ i < m, ∃ P : H.Walk (port i) (port (i+1)),
      P.IsPath ∧ P.length = cost i ∧ ∀ u ∈ P.support, u ∈ region i)
    (alt : ∀ i < m, ∃ P : H.Walk (port i) (port (i+1)),
      P.IsPath ∧ P.length = cost i + extra i ∧ ∀ u ∈ P.support, u ∈ region i)
    (R : H.Walk (port m) (port 0)) (simple : R.IsPath)
    (avoid : ∀ u ∈ R.support, u ≠ port m → u ≠ port 0 → ∀ i < m, u ∉ region i)
    (step : ∀ i < m, extra i ≤ 1 + ∑ j ∈ range i, extra j)
    (minimum : 3 ≤ (∑ i ∈ range m, cost i) + R.length)
    (room : (∑ i ∈ range m, cost i) + R.length ≤ (∑ i ∈ range m, extra i) + 2) :
    ∃ j : ℕ, 2 ≤ j ∧ ∃ P : H.Walk (port 0) (port m),
      P.IsPath ∧ (P.append R).IsCycle ∧ (P.append R).length = 2 ^ j := by
  sorry

end Erdos64
