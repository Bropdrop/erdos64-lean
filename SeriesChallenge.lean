module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent specification for series composition of path spectra.
Regions and prescribed terminals are in the original graph. Local paths can
be chosen separately for each allowed length. -/

@[expose] public section
namespace Erdos64

theorem terminal_series {α : Type} (H : SimpleGraph α) (m s : ℕ)
    (endpoint : ℕ → α) (region : ℕ → Set α) (base stride count : ℕ → ℕ)
    (meet : ∀ i j, i < j → j < m → ∀ u ∈ region i, u ∈ region j → u = endpoint j)
    (localPaths : ∀ i < m, ∀ b ≤ count i, ∃ w : H.Walk (endpoint i) (endpoint (i + 1)),
      w.IsPath ∧ w.length = base i + s * (stride i * b) ∧ ∀ u ∈ w.support, u ∈ region i)
    (coverage : ∀ i < m, stride i ≤ 1 + ∑ j ∈ Finset.range i, stride j * count j)
    (offset : ℕ) (ok : offset ≤ ∑ i ∈ Finset.range m, stride i * count i) :
    ∃ w : H.Walk (endpoint 0) (endpoint m), w.IsPath ∧
      w.length = (∑ i ∈ Finset.range m, base i) + s * offset ∧
      ∀ u ∈ w.support, u = endpoint 0 ∨ ∃ j < m, u ∈ region j := by
  sorry

theorem terminal_series_cycle {α : Type} (H : SimpleGraph α) (m s : ℕ)
    (endpoint : ℕ → α) (region : ℕ → Set α) (base stride count : ℕ → ℕ)
    (meet : ∀ i j, i < j → j < m → ∀ u ∈ region i, u ∈ region j → u = endpoint j)
    (localPaths : ∀ i < m, ∀ b ≤ count i, ∃ w : H.Walk (endpoint i) (endpoint (i + 1)),
      w.IsPath ∧ w.length = base i + s * (stride i * b) ∧ ∀ u ∈ w.support, u ∈ region i)
    (coverage : ∀ i < m, stride i ≤ 1 + ∑ j ∈ Finset.range i, stride j * count j)
    (back : H.Walk (endpoint m) (endpoint 0)) (simple : back.IsPath)
    (clear : ∀ u ∈ back.support, u ≠ endpoint m → u ≠ endpoint 0 →
      ∀ j < m, u ∉ region j)
    (t : ℕ) (power : 2 ≤ t) (stepPos : 0 < s)
    (lower : (∑ i ∈ Finset.range m, base i) + back.length ≤ 2 ^ t)
    (upper : 2 ^ t ≤ (∑ i ∈ Finset.range m, base i) + back.length +
      s * (∑ i ∈ Finset.range m, stride i * count i))
    (residue : s ∣ 2 ^ t - ((∑ i ∈ Finset.range m, base i) + back.length)) :
    ∃ w : H.Walk (endpoint 0) (endpoint 0), w.IsCycle ∧ w.length = 2 ^ t := by
  sorry

end Erdos64
