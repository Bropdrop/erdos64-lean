module

public import K4Cover
public import Mathlib.Data.Nat.Log

/-!
# Reaching a power by changing a passage and adding increments

The fixed cost w includes all travel and the initial cost of the
adjustable pieces. Only passages y for which w + y is even matter.
The next such passage may jump by 2D + 2, since D increments of two
then leave no missing even length.
-/

@[expose] public section
namespace Erdos64

/-- Every even target between the starting cost and the upper adjusted
cost can be reached. Choose the last usable passage below the target. -/
private theorem passage_cover (A : Finset ℕ) (a b w D : ℕ)
    (start : a ∈ A) (parity : (w + a) % 2 = 0)
    (step : ∀ y ∈ A, a ≤ y → y < b → (w + y) % 2 = 0 →
      ∃ z ∈ A, y < z ∧ z ≤ y + 2 * D + 2 ∧ (w + z) % 2 = 0)
    (T : ℕ) (even : T % 2 = 0) (lo : w + a ≤ T) (hi : T ≤ w + b + 2 * D) :
    ∃ y ∈ A, a ≤ y ∧ (w + y) % 2 = 0 ∧ ∃ t ≤ D, w + y + 2 * t = T := by
  let S := A.filter fun y => (w + y) % 2 = 0 ∧ w + y ≤ T
  have ha : a ∈ S := Finset.mem_filter.mpr ⟨start, parity, lo⟩
  let y := S.max' ⟨a, ha⟩
  have ay : a ≤ y := S.le_max' a ha
  obtain ⟨hy, py, ly⟩ := Finset.mem_filter.mp (show y ∈ S from S.max'_mem _)
  have cover : T ≤ w + y + 2 * D := by
    by_contra! short
    obtain ⟨z, hz, yz, uz, pz⟩ := step y hy ay (by omega) py
    have hz' : z ∈ S := Finset.mem_filter.mpr ⟨hz, pz, by omega⟩
    exact yz.not_ge (S.le_max' z hz')
  exact ⟨y, hy, ay, py, (T - (w + y)) / 2, by omega, by omega⟩

/-- The least power at least w + a is at most twice (w + a - 2),
because both the starting cost and the preceding power are even. -/
theorem passage_scale (A : Finset ℕ) (a b w D : ℕ)
    (start : a ∈ A) (parity : (w + a) % 2 = 0) (size : 4 ≤ w + a)
    (reach : 2 * (w + a) ≤ w + b + 2 * D + 4)
    (step : ∀ y ∈ A, a ≤ y → y < b → (w + y) % 2 = 0 →
      ∃ z ∈ A, y < z ∧ z ≤ y + 2 * D + 2 ∧ (w + z) % 2 = 0) :
    ∃ y ∈ A, a ≤ y ∧ (w + y) % 2 = 0 ∧
      ∃ t k : ℕ, t ≤ D ∧ 2 ≤ k ∧ w + y + 2 * t = 2 ^ k := by
  let j := Nat.log 2 (w + a - 2)
  have hj : 1 ≤ j := Nat.le_log_of_pow_le (by decide) (by omega)
  have prev : 2 ^ j ≤ w + a - 2 := Nat.pow_log_le_self 2 (by omega)
  have next : w + a - 2 < 2 ^ (j + 1) := Nat.lt_pow_succ_log_self (by decide) _
  have even : 2 ^ (j + 1) % 2 = 0 := by rw [pow_succ]; omega
  have lo : w + a ≤ 2 ^ (j + 1) := by omega
  have hi : 2 ^ (j + 1) ≤ w + b + 2 * D := by rw [pow_succ]; omega
  obtain ⟨y, hy, ay, py, t, ht, hit⟩ :=
    passage_cover A a b w D start parity step _ even lo hi
  exact ⟨y, hy, ay, py, t, j + 1, ht, by omega, hit⟩

/-- Transfer the chosen passage and increment count to an actual
simple cycle. Each combination can have a different witness. -/
theorem passage_scale_dyadic {V : Type} (G : SimpleGraph V) (A : Finset ℕ) (a b w D : ℕ)
    (start : a ∈ A) (parity : (w + a) % 2 = 0) (size : 4 ≤ w + a)
    (reach : 2 * (w + a) ≤ w + b + 2 * D + 4)
    (step : ∀ y ∈ A, a ≤ y → y < b → (w + y) % 2 = 0 →
      ∃ z ∈ A, y < z ∧ z ≤ y + 2 * D + 2 ∧ (w + z) % 2 = 0)
    (cycles : ∀ y ∈ A, a ≤ y → (w + y) % 2 = 0 → ∀ t ≤ D,
      ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = w + y + 2 * t) :
    HasDyadicCycle G := by
  obtain ⟨y, hy, ay, py, t, k, ht, hk, hit⟩ :=
    passage_scale A a b w D start parity size reach step
  obtain ⟨v, p, cycle, len⟩ := cycles y hy ay py t ht
  exact ⟨k, v, p, hk, cycle, len.trans hit⟩

end Erdos64
