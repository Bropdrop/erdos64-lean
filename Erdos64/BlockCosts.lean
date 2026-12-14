module

public import K4Cover

/-!
# Exact connector costs around a cycle of branches

Connector i offers all lengths from f i to f i + 2k in steps of two.
The branch passage d i is paid once. Global evenness suffices even
when the individual costs have different parities.
-/

@[expose] public section
namespace Erdos64
open Finset

/-- Distribute a given number of increments among equal capacities. -/
private theorem block_distribute (h k q : ℕ) (fits : q ≤ h * k) :
    ∃ t : ℕ → ℕ, (∀ i < h, t i ≤ k) ∧ (∑ i ∈ range h, t i) = q := by
  induction h generalizing q with
  | zero =>
    simp only [Nat.zero_mul] at fits
    exact ⟨fun _ => 0, by simp, by simp [Nat.eq_zero_of_le_zero fits]⟩
  | succ h ih =>
    rw [Nat.succ_mul] at fits
    obtain ⟨t, bound, total⟩ := ih (q - k) (by omega)
    let u (i : ℕ) := if i = h then min q k else t i
    refine ⟨u, ?_, ?_⟩
    · intro i hi
      by_cases e : i = h
      · simp [u, e]
      · simpa [u, e] using bound i (by omega)
    · have prev : (∑ i ∈ range h, u i) = ∑ i ∈ range h, t i := by
        refine sum_congr rfl fun i hi => ?_
        simp [u, (mem_range.mp hi).ne]
      rw [sum_range_succ, prev, total, show u h = min q k by simp [u]]
      omega

/-- Choose the connector options to make the mean cost exactly 2^p. -/
theorem block_costs (f d : ℕ → ℕ) (h k p : ℕ) (hp : 1 ≤ p)
    (mid : ∀ i < h, f i + k ≤ 2 ^ p + k / 4 ∧ 2 ^ p ≤ f i + k + k / 4)
    (branch : ∀ i < h, d i ≤ k / 4)
    (even : ((∑ i ∈ Finset.range h, f i) + (∑ i ∈ Finset.range h, d i)) % 2 = 0) :
    ∃ t : ℕ → ℕ, (∀ i < h, t i ≤ k) ∧
      (∑ i ∈ Finset.range h, (f i + 2 * t i + d i)) = h * 2 ^ p := by
  let base := (∑ i ∈ range h, f i) + (∑ i ∈ range h, d i)
  have lo : base ≤ h * 2 ^ p := by
    have step : ∀ i ∈ range h, f i + d i ≤ 2 ^ p := by
      intro i hi
      have := mid i (mem_range.mp hi)
      have := branch i (mem_range.mp hi)
      omega
    simpa only [base, sum_add_distrib, sum_const, card_range, smul_eq_mul]
      using sum_le_sum step
  have hi : h * 2 ^ p ≤ base + 2 * (h * k) := by
    have step : ∀ i ∈ range h, 2 ^ p ≤ f i + d i + 2 * k := by
      intro i hi
      have := mid i (mem_range.mp hi)
      omega
    have top := sum_le_sum step
    rw [sum_const, sum_add_distrib, sum_add_distrib, sum_const, card_range,
      smul_eq_mul, smul_eq_mul, mul_left_comm h 2 k] at top
    exact top
  have target : h * 2 ^ p % 2 = 0 := by
    cases p with
    | zero => omega
    | succ p => rw [pow_succ, ← mul_assoc]; omega
  change base % 2 = 0 at even
  obtain ⟨t, ht, cost⟩ := block_distribute h k ((h * 2 ^ p - base) / 2) (by omega)
  refine ⟨t, ht, ?_⟩
  rw [sum_add_distrib, sum_add_distrib, ← mul_sum, cost]
  dsimp only [base] at *
  omega

/-- An actual simple lift of every assignment suffices, including two
parallel connectors between two branches when l = 1. -/
theorem block_dyadic {V : Type} (G : SimpleGraph V) (f d : ℕ → ℕ)
    (h k p l : ℕ) (hp : 1 ≤ p) (hl : 1 ≤ l) (order : h = 2 ^ l)
    (mid : ∀ i < h, f i + k ≤ 2 ^ p + k / 4 ∧ 2 ^ p ≤ f i + k + k / 4)
    (branch : ∀ i < h, d i ≤ k / 4)
    (even : ((∑ i ∈ Finset.range h, f i) + (∑ i ∈ Finset.range h, d i)) % 2 = 0)
    (cycles : ∀ t : ℕ → ℕ, (∀ i < h, t i ≤ k) → ∃ (v : V) (w : G.Walk v v),
      w.IsCycle ∧ w.length = ∑ i ∈ Finset.range h, (f i + 2 * t i + d i)) :
    HasDyadicCycle G := by
  obtain ⟨t, ht, cost⟩ := block_costs f d h k p hp mid branch even
  obtain ⟨v, w, simple, len⟩ := cycles t ht
  exact ⟨l + p, v, w, by omega, simple, by rw [len, cost, order, pow_add]⟩

end Erdos64
