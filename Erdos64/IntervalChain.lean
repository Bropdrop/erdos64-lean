module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Finset.Card
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Data.Nat.Log

/-!
# Chains of runs of even cycle lengths

The graph witnesses are actual simple cycles. Runs may have different
widths, and the chain may move downwards by arbitrary amounts. A missing
power between the endpoints must be crossed at an actual gap between
successive runs. Under a weaker bound on upward jumps we count how many
of those gaps would be necessary to miss every intervening power.
-/

@[expose] public section
namespace Erdos64
open Finset

private theorem power_even {k : ℕ} (hk : 2 ≤ k) : 2 ∣ 2 ^ k := by
  obtain ⟨j, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show k ≠ 0 by omega)
  rw [pow_succ]
  exact dvd_mul_left _ _

private theorem in_run {V : Type} (G : SimpleGraph V)
    (s w : ℕ → ℕ) (n : ℕ) (even : ∀ i ≤ n, 2 ∣ s i)
    (runs : ∀ i ≤ n, ∀ j ≤ w i, ∃ v : V, ∃ p : G.Walk v v,
      p.IsCycle ∧ p.length = s i + 2 * j)
    (i : ℕ) (hi : i ≤ n) (q : ℕ) (qe : 2 ∣ q)
    (lo : s i ≤ q) (up : q ≤ s i + 2 * w i) :
    ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = q := by
  have e := even i hi
  have e' : s i + 2 * ((q - s i) / 2) = q := by omega
  obtain ⟨v, p, hp, lp⟩ := runs i hi ((q - s i) / 2) (by omega)
  exact ⟨v, p, hp, lp.trans e'⟩

private theorem gap_of_miss {V : Type} (G : SimpleGraph V)
    (s w : ℕ → ℕ) (n : ℕ) (even : ∀ i ≤ n, 2 ∣ s i)
    (runs : ∀ i ≤ n, ∀ j ≤ w i, ∃ v : V, ∃ p : G.Walk v v,
      p.IsCycle ∧ p.length = s i + 2 * j)
    (q : ℕ) (qe : 2 ∣ q) (lo : s 0 ≤ q) (up : q ≤ s n + 2 * w n)
    (miss : ¬ ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = q) :
    ∃ i < n, s i + 2 * w i + 2 ≤ q ∧ q + 2 ≤ s (i + 1) := by
  have reach : ∃ j, q ≤ s j + 2 * w j := ⟨n, up⟩
  let j := Nat.find reach
  have hit : q ≤ s j + 2 * w j := Nat.find_spec reach
  have hj : j ≤ n := Nat.find_min' reach up
  have over : q < s j := by
    by_contra! h
    exact miss (in_run G s w n even runs j hj q qe h hit)
  have pos : j ≠ 0 := by intro eq; rw [eq] at over; omega
  have hprev : s (j-1) + 2 * w (j-1) < q :=
    lt_of_not_ge (Nat.find_min reach (show j - 1 < j by omega))
  have e := even j hj
  have e' := even (j-1) (by omega)
  exact ⟨j-1, by omega, by omega, by rw [Nat.sub_add_cancel (by omega)]; omega⟩

/-- An even run beginning above the preceding one may start exactly two
beyond its top. Every power bracketed by the two ends is attained. -/
theorem interval_chain_cycle {V : Type} (G : SimpleGraph V)
    (s w : ℕ → ℕ) (n : ℕ) (even : ∀ i ≤ n, 2 ∣ s i)
    (runs : ∀ i ≤ n, ∀ j ≤ w i, ∃ v : V, ∃ p : G.Walk v v,
      p.IsCycle ∧ p.length = s i + 2 * j)
    (jumps : ∀ i < n, s (i+1) ≤ s i + 2 * w i + 2)
    (k : ℕ) (hk : 2 ≤ k)
    (lo : s 0 ≤ 2 ^ k) (up : 2 ^ k ≤ s n + 2 * w n) :
    ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = 2 ^ k := by
  by_contra miss
  obtain ⟨i, hi, left, right⟩ := gap_of_miss G s w n even runs _ (power_even hk) lo up miss
  have := jumps i hi
  omega

/-- A last top at least twice the first start minus four guarantees a power
without specifying its exponent. A simple cycle of even length has length at
least four, and the previous power below its length is at least two smaller. -/
theorem interval_chain_dyadic {V : Type} (G : SimpleGraph V)
    (s w : ℕ → ℕ) (n : ℕ) (even : ∀ i ≤ n, 2 ∣ s i)
    (runs : ∀ i ≤ n, ∀ j ≤ w i, ∃ v : V, ∃ p : G.Walk v v,
      p.IsCycle ∧ p.length = s i + 2 * j)
    (jumps : ∀ i < n, s (i+1) ≤ s i + 2 * w i + 2)
    (span : 2 * s 0 ≤ s n + 2 * w n + 4) :
    ∃ k : ℕ, 2 ≤ k ∧ ∃ v : V, ∃ p : G.Walk v v, p.IsCycle ∧ p.length = 2 ^ k := by
  obtain ⟨v, p, hp, lp⟩ := runs 0 (Nat.zero_le _) 0 (Nat.zero_le _)
  have length := hp.three_le_length
  have ev := even 0 (Nat.zero_le _)
  have start : 4 ≤ s 0 := by omega
  let u := s 0 - 1
  have one : 1 ≤ Nat.log 2 u := Nat.le_log_of_pow_le (by decide) (by dsimp [u]; omega)
  have above := Nat.lt_pow_succ_log_self (b := 2) (by decide) u
  have below := Nat.pow_log_le_self 2 (x := u) (by dsimp [u]; omega)
  have pe : 2 ∣ 2 ^ Nat.log 2 u := by
    obtain ⟨r, hr⟩ := Nat.exists_eq_succ_of_ne_zero (show Nat.log 2 u ≠ 0 by omega)
    rw [hr, pow_succ]
    exact dvd_mul_left _ _
  refine ⟨Nat.log 2 u + 1, by omega,
    interval_chain_cycle G s w n even runs jumps _ (by omega) ?_ ?_⟩
  · unfold u at *
    omega
  · rw [pow_succ]
    unfold u at *
    omega

/-- A transition can skip at most c i powers if the next start is at most
2^(c i) times the next even length after the current run. In particular
ordinary steps cost zero and a doubling step costs at most one. The chain
need not be monotone and the graph need only miss the powers in question. -/
theorem interval_chain_gaps {V : Type} (G : SimpleGraph V)
    (s w : ℕ → ℕ) (n : ℕ) (even : ∀ i ≤ n, 2 ∣ s i)
    (runs : ∀ i ≤ n, ∀ j ≤ w i, ∃ v : V, ∃ p : G.Walk v v,
      p.IsCycle ∧ p.length = s i + 2 * j)
    (c : ℕ → ℕ)
    (jumps : ∀ i < n, s (i+1) ≤ 2 ^ c i * (s i + 2 * w i + 2))
    (k t : ℕ) (hk : 2 ≤ k)
    (lo : s 0 ≤ 2 ^ k) (up : 2 ^ (k+t) ≤ s n + 2 * w n)
    (missing : ∀ j ≤ t, ¬ ∃ v : V, ∃ p : G.Walk v v,
      p.IsCycle ∧ p.length = 2 ^ (k+j)) :
    t + 1 ≤ ∑ i ∈ range n, c i := by
  let slots : Finset (Σ _ : ℕ, ℕ) := (range n).sigma (fun i => range (c i))
  let index : (Σ _ : ℕ, ℕ) → ℕ :=
    fun x => Nat.log 2 (s (x.1 + 1) - 1) - x.2 - k
  suffices #(range (t+1)) ≤ #slots by simpa [slots, card_sigma] using this
  apply card_le_card_of_surjOn index
  intro j hj
  have jle : j ≤ t := Nat.le_of_lt_succ (mem_range.mp hj)
  have jl : s 0 ≤ 2 ^ (k+j) :=
    lo.trans (Nat.pow_le_pow_right (by decide) (by omega))
  have ju : 2 ^ (k+j) ≤ s n + 2 * w n :=
    le_trans (Nat.pow_le_pow_right (show 0 < 2 by decide) (by omega)) up
  obtain ⟨i, hi, left, right⟩ := gap_of_miss G s w n even runs _
    (power_even (show 2 ≤ k+j by omega)) jl ju (missing j jle)
  have below : k + j ≤ Nat.log 2 (s (i+1) - 1) :=
    Nat.le_log_of_pow_le (by decide) (by omega)
  have bound : s (i+1) ≤ 2 ^ (c i + (k+j)) := by
    rw [pow_add]
    exact (jumps i hi).trans (Nat.mul_le_mul_left _ left)
  have above : Nat.log 2 (s (i+1) - 1) < c i + (k+j) :=
    Nat.log_lt_of_lt_pow' (by omega) (by omega)
  refine ⟨⟨i, Nat.log 2 (s (i+1) - 1) - (k+j)⟩, ?_, ?_⟩
  · exact mem_sigma.mpr ⟨mem_range.mpr hi, mem_range.mpr (by dsimp; omega)⟩
  · dsimp [index]
    omega

end Erdos64
