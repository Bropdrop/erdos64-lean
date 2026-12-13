module

public import Mathlib.Data.Int.Interval
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Combinatorics.SimpleGraph.Paths

/-! Independent specification of consecutive sums with a residue seed,
the gcd-one specialization, and consecutive actual simple cycles with
an indicated return path. -/

@[expose] public section
namespace Erdos64

theorem terminal_sumset_seed (terms : ℕ → Finset ℤ) (width count : ℕ) (stride : ℤ)
    (base : Finset ℤ) (nz : stride ≠ 0)
    (small : base ⊆ Finset.Ico 0 (width : ℤ))
    (covers : ∀ r ∈ Finset.Ico 0 (width : ℤ), ∃ s ∈ base, stride ∣ r - s)
    (available : ∀ k < count, (terms k).Nonempty)
    (bounded : ∀ k < count, ∀ a ∈ terms k, ∀ c ∈ terms k, a - c ≤ (width : ℤ))
    (divisors : ∀ k < count, ∀ t : ℤ,
      (∀ a ∈ terms k, ∀ c ∈ terms k, t ∣ a - c) → t ∣ stride)
    (enough : width ≤ count + base.card) :
    ∃ start : ℤ, ∀ j ∈ Finset.Ico 0 ((count : ℤ) + base.card), ∃ s ∈ base,
      ∃ choice : ℕ → ℤ, (∀ k < count, choice k ∈ terms k) ∧
        start + j = s + ∑ k ∈ Finset.range count, choice k := by
  sorry

theorem terminal_sumset (terms : ℕ → Finset ℤ) (width count : ℕ) (pos : 0 < width)
    (available : ∀ k < count, (terms k).Nonempty)
    (bounded : ∀ k < count, ∀ a ∈ terms k, ∀ c ∈ terms k, a - c ≤ (width : ℤ))
    (divisors : ∀ k < count, ∀ t : ℤ,
      (∀ a ∈ terms k, ∀ c ∈ terms k, t ∣ a - c) → t ∣ 1)
    (enough : width ≤ count + 1) :
    ∃ start : ℤ, ∀ j : ℕ, j ≤ count → ∃ choice : ℕ → ℤ,
      (∀ k < count, choice k ∈ terms k) ∧
        start + j = ∑ k ∈ Finset.range count, choice k := by
  sorry

theorem terminal_sumset_cycles {α : Type} (H : SimpleGraph α) (port : ℕ → α)
    (region : ℕ → Set α) (terms : ℕ → Finset ℤ) (width count : ℕ) (stride : ℤ)
    (base : Finset ℤ) (nz : stride ≠ 0)
    (small : base ⊆ Finset.Ico 0 (width : ℤ))
    (covers : ∀ r ∈ Finset.Ico 0 (width : ℤ), ∃ s ∈ base, stride ∣ r - s)
    (available : ∀ k < count, (terms k).Nonempty)
    (bounded : ∀ k < count, ∀ a ∈ terms k, ∀ c ∈ terms k, a - c ≤ (width : ℤ))
    (divisors : ∀ k < count, ∀ t : ℤ,
      (∀ a ∈ terms k, ∀ c ∈ terms k, t ∣ a - c) → t ∣ stride)
    (enough : width ≤ count + base.card) (pos : 0 < width)
    (meet : ∀ i k, i < k → k < count → ∀ v ∈ region i, v ∈ region k → v = port k)
    (realize : ∀ k < count, ∀ a ∈ terms k, ∃ w : H.Walk (port k) (port (k+1)),
      w.IsPath ∧ (w.length : ℤ) = a ∧ ∀ v ∈ w.support, v ∈ region k)
    (extra : ℤ) (back : ℤ → H.Walk (port count) (port 0))
    (external : ∀ s ∈ base, (back s).IsPath ∧ ((back s).length : ℤ) = extra + s ∧
      ∀ v ∈ (back s).support, v ≠ port count → v ≠ port 0 →
        ∀ k < count, v ∉ region k)
    (total : ∀ s ∈ base, ∀ choice : ℕ → ℤ, (∀ k < count, choice k ∈ terms k) →
      3 ≤ extra + s + ∑ k ∈ Finset.range count, choice k) :
    ∃ first : ℕ, 3 ≤ first ∧ ∀ j : ℕ, j < count + base.card →
      ∃ s ∈ base, ∃ w : H.Walk (port 0) (port count), w.IsPath ∧
        (w.append (back s)).IsCycle ∧ (w.append (back s)).length = first + j := by
  sorry

end Erdos64
