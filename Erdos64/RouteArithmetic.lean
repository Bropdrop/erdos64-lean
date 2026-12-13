module

public import Erdos64.TerminalCut

/-!
# Choosing routes whose lengths have a common step

If every increase in units of the step is at most one more than the
sum of strictly smaller increases, the subset sums fill the interval.
Scaling and translating yields independent route choices with a
prescribed attainable power of two as their total length.
-/

@[expose] public section

namespace Erdos64
open Finset

private theorem route_subset (d : ℕ → ℕ) (S : Finset ℕ)
    (h : ∀ i ∈ S, d i ≤ 1 + ∑ j ∈ S.filter (fun j => d j < d i), d j)
    (t : ℕ) (ht : t ≤ ∑ i ∈ S, d i) :
    ∃ T ⊆ S, ∑ i ∈ T, d i = t := by
  induction S using Finset.induction_on_max_value d generalizing t with
  | empty =>
    simp only [sum_empty] at ht
    exact ⟨∅,Subset.rfl,by rw [sum_empty]; omega⟩
  | insert i S fresh largest ih =>
    have old (j : ℕ) (hj : d j ≤ d i) :
        (insert i S).filter (fun l => d l < d j) = S.filter (fun l => d l < d j) := by
      rw [filter_insert, ite_eq_right (not_lt.mpr hj)]
    have remaining (j) (hj : j ∈ S) :
        d j ≤ 1 + ∑ l ∈ S.filter (fun l => d l < d j), d l := by
      rw [← old j (largest j hj)]
      exact h j (mem_insert_of_mem hj)
    by_cases small : t ≤ ∑ j ∈ S, d j
    · obtain ⟨T,sub,eq⟩ := ih remaining t small
      exact ⟨T,sub.trans (subset_insert i S),eq⟩
    have gap := h i (mem_insert_self _ _)
    rw [old i le_rfl] at gap
    have bound : d i ≤ 1 + ∑ j ∈ S, d j :=
      gap.trans (Nat.add_le_add_left (sum_le_sum_of_subset (filter_subset _ _)) 1)
    rw [sum_insert fresh] at ht
    obtain ⟨T,sub,eq⟩ := ih remaining (t-d i) (by omega)
    refine ⟨insert i T,insert_subset_insert i sub,?_⟩
    rw [sum_insert (fun hi => fresh (sub hi)),eq]
    omega

/-- Select a short or long route at every index to attain the given
power of two in the permitted congruence class. -/
theorem route_sum {n step : ℕ} (a d : ℕ → ℕ)
    (h : ∀ i, i<n → d i ≤ 1 + ∑ j ∈ (range n).filter (fun j => d j < d i), d j)
    (k : ℕ) (lo : (∑ i ∈ range n, a i) ≤ 2^k)
    (hi : 2^k ≤ (∑ i ∈ range n, a i) + step * (∑ i ∈ range n, d i))
    (pos : 0 < step) (cong : step ∣ (2^k - ∑ i ∈ range n, a i)) :
    ∃ w : ℕ → ℕ, (∀ i, i<n → w i = a i ∨ w i = a i + step*d i) ∧
      (∑ i ∈ range n, w i) = 2^k := by
  obtain ⟨t,eq⟩ := cong
  have ht : t ≤ ∑ i ∈ range n, d i := Nat.le_of_mul_le_mul_left (by omega) pos
  obtain ⟨T,sub,total⟩ := route_subset d (range n) (fun i hi => h i (mem_range.mp hi)) t ht
  let w (i : ℕ) := a i + if i ∈ T then step*d i else 0
  refine ⟨w,?_,?_⟩
  · intro i _
    by_cases hi : i ∈ T <;> simp [w,hi]
  · dsimp only [w]
    rw [sum_add_distrib, sum_ite_mem (range n) T (fun i => step*d i), inter_eq_right.mpr sub,
      ← mul_sum,total,← eq]
    omega

end Erdos64
