module

public import Erdos64.TerminalSeries
import Mathlib.Data.Nat.Log

/-!
# Automatic placement of a power of two in a cycle spectrum

A sequence of passages with two choices per region can realize any
selected subset of extra lengths. If each extra is at most one more
than the sum of preceding extras, these sums have no gaps. An interval
starting at B ≥ 3 and extending to at least 2B - 2 must contain a power
of two. The chosen return is present in every resulting simple cycle.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph Finset

/-- Every budget from zero to the full sum can be realized by a subset
of indices, even if some weights are equal or zero. -/
theorem placement_sums (n : ℕ) (w : ℕ → ℕ)
    (gap : ∀ i < n, w i ≤ 1 + ∑ j ∈ range i, w j)
    (t : ℕ) (bound : t ≤ ∑ i ∈ range n, w i) :
    ∃ J : Finset ℕ, J ⊆ range n ∧ (∑ i ∈ J, w i) = t := by
  induction n generalizing t with
  | zero =>
    have zero : t = 0 := by simpa using bound
    exact ⟨∅, empty_subset _, by simp [zero]⟩
  | succ n ih =>
    have prior := ih (fun i h => gap i (by omega))
    rw [sum_range_succ] at bound
    by_cases small : t ≤ ∑ i ∈ range n, w i
    · obtain ⟨J, sub, hit⟩ := prior t small
      exact ⟨J, sub.trans (range_mono (Nat.le_succ n)), hit⟩
    have before := gap n (Nat.lt_succ_self n)
    obtain ⟨J, sub, hit⟩ := prior (t - w n) (by omega)
    have fresh : n ∉ J := fun h => (Nat.lt_irrefl n) (mem_range.mp (sub h))
    refine ⟨insert n J, ?_, ?_⟩
    · rw [range_add_one]
      exact insert_subset_insert n sub
    · rw [sum_insert fresh, hit]
      omega

/-- Choose either passage independently in each region. The closing path
is fixed, and the requested subset need not satisfy a gap condition. -/
theorem placement_subset {V : Type} (G : SimpleGraph V) (n : ℕ) (x : ℕ → V)
    (S : ℕ → Set V) (a w : ℕ → ℕ)
    (separate : ∀ i j, i < j → j < n → ∀ v ∈ S i, v ∈ S j → v = x j)
    (short : ∀ i < n, ∃ p : G.Walk (x i) (x (i+1)),
      p.IsPath ∧ p.length = a i ∧ ∀ v ∈ p.support, v ∈ S i)
    (long : ∀ i < n, ∃ p : G.Walk (x i) (x (i+1)),
      p.IsPath ∧ p.length = a i + w i ∧ ∀ v ∈ p.support, v ∈ S i)
    (q : G.Walk (x n) (x 0)) (hq : q.IsPath)
    (outside : ∀ v ∈ q.support, v ≠ x n → v ≠ x 0 → ∀ i < n, v ∉ S i)
    (J : Finset ℕ) (sub : J ⊆ range n)
    (size : 3 ≤ (∑ i ∈ range n, a i) + q.length + ∑ i ∈ J, w i) :
    ∃ p : G.Walk (x 0) (x n), p.IsPath ∧ (p.append q).IsCycle ∧
      (p.append q).length = (∑ i ∈ range n, a i) + q.length + ∑ i ∈ J, w i := by
  obtain ⟨p, hp, lp, sp⟩ := terminal_series G n 0 x S
    (fun i => a i + if i ∈ J then w i else 0) (fun _ => 0) (fun _ => 0) separate
    (by
      intro i hi _ _
      by_cases h : i ∈ J
      · simpa [h] using long i hi
      · simpa [h] using short i hi)
    (by simp) 0 (Nat.zero_le _)
  rw [zero_mul, add_zero, sum_add_distrib, sum_ite_mem (range n) J w,
    inter_eq_right.mpr sub] at lp
  refine ⟨p, hp, hp.isCycle_append hq ?_ ?_, ?_⟩
  · intro v vp vq
    have hp' := hp.support_nodup
    have hq' := hq.support_nodup
    rw [← p.cons_tail_support, List.nodup_cons] at hp'
    rw [← q.cons_tail_support, List.nodup_cons] at hq'
    have ne : v ≠ x 0 := fun h => hp'.1 (h ▸ vp)
    rcases sp v (List.mem_of_mem_tail vp) with h | ⟨i, hi, hs⟩
    · exact ne h
    · exact outside v (List.mem_of_mem_tail vq) (fun h => hq'.1 (h ▸ vq)) ne i hi hs
  · omega
  · rw [Walk.length_append]
    omega

/-- A sufficient total width places an actual dyadic cycle without
assuming a target exponent or that any given length is attainable. -/
theorem placement {V : Type} (G : SimpleGraph V) (n : ℕ) (x : ℕ → V)
    (S : ℕ → Set V) (a w : ℕ → ℕ)
    (separate : ∀ i j, i < j → j < n → ∀ v ∈ S i, v ∈ S j → v = x j)
    (short : ∀ i < n, ∃ p : G.Walk (x i) (x (i+1)),
      p.IsPath ∧ p.length = a i ∧ ∀ v ∈ p.support, v ∈ S i)
    (long : ∀ i < n, ∃ p : G.Walk (x i) (x (i+1)),
      p.IsPath ∧ p.length = a i + w i ∧ ∀ v ∈ p.support, v ∈ S i)
    (q : G.Walk (x n) (x 0)) (hq : q.IsPath)
    (outside : ∀ v ∈ q.support, v ≠ x n → v ≠ x 0 → ∀ i < n, v ∉ S i)
    (gap : ∀ i < n, w i ≤ 1 + ∑ j ∈ range i, w j)
    (size : 3 ≤ (∑ i ∈ range n, a i) + q.length)
    (width : (∑ i ∈ range n, a i) + q.length ≤ (∑ i ∈ range n, w i) + 2) :
    ∃ k : ℕ, 2 ≤ k ∧ ∃ p : G.Walk (x 0) (x n),
      p.IsPath ∧ (p.append q).IsCycle ∧ (p.append q).length = 2 ^ k := by
  let b := (∑ i ∈ range n, a i) + q.length
  let k := Nat.log 2 (b-1) + 1
  have b3 : 3 ≤ b := size
  have span : b ≤ (∑ i ∈ range n, w i) + 2 := width
  have one : 1 ≤ Nat.log 2 (b-1) := Nat.le_log_of_pow_le (by decide) (by omega)
  have hk : 2 ≤ k := Nat.succ_le_succ one
  have lo : b ≤ 2 ^ k := by
    have := Nat.lt_pow_succ_log_self (b := 2) (by decide) (b-1)
    unfold k
    omega
  have hi : 2 ^ k ≤ b + ∑ i ∈ range n, w i := by
    have := Nat.pow_log_le_self 2 (x := b-1) (by omega)
    unfold k
    rw [pow_succ]
    omega
  obtain ⟨J, sub, hit⟩ := placement_sums n w gap (2^k - b) (by omega)
  obtain ⟨p, hp, hc, len⟩ := placement_subset G n x S a w separate short long q hq outside
    J sub (by omega)
  refine ⟨k, hk, p, hp, hc, ?_⟩
  rw [len, hit]
  exact Nat.add_sub_of_le lo

end Erdos64
