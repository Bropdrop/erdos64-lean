module

public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
# Series composition of arithmetic progressions of simple path lengths

The vertices in region i can overlap earlier regions only at the entry x i.
Inside each region every length in a specified progression is witnessed by a
simple path. If each successive stride is small enough relative to the earlier
total variation, then the composite spectrum contains a full progression.
The closing path can have arbitrary length and need only avoid these regions
at its interior vertices.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph Finset

private theorem split_budget (p d r k : ℕ) (gap : d ≤ 1 + p) (bound : k ≤ p + d * r) :
    ∃ j ≤ r, ∃ t ≤ p, k = t + d * j := by
  by_cases h : d * r ≤ k
  · exact ⟨r, le_rfl, k - d * r, by omega, by omega⟩
  have pos : 0 < d := Nat.pos_of_ne_zero (by intro he; simp [he] at h)
  have lt : k / d < r := (Nat.div_lt_iff_lt_mul pos).mpr (by rw [Nat.mul_comm]; omega)
  have rem := Nat.mod_lt k pos
  exact ⟨k / d, lt.le, k % d, by omega, (Nat.mod_add_div k d).symm⟩

/-- Every intermediate budget is attainable by a simple path confined to the chain. -/
theorem terminal_series {V : Type} (G : SimpleGraph V) (n step : ℕ) (x : ℕ → V)
    (S : ℕ → Set V) (a d r : ℕ → ℕ)
    (separate : ∀ i j, i < j → j < n → ∀ v ∈ S i, v ∈ S j → v = x j)
    (paths : ∀ i < n, ∀ j ≤ r i, ∃ p : G.Walk (x i) (x (i + 1)),
      p.IsPath ∧ p.length = a i + step * (d i * j) ∧ ∀ v ∈ p.support, v ∈ S i)
    (gap : ∀ i < n, d i ≤ 1 + ∑ h ∈ range i, d h * r h)
    (k : ℕ) (bound : k ≤ ∑ i ∈ range n, d i * r i) :
    ∃ p : G.Walk (x 0) (x n), p.IsPath ∧ p.length = (∑ i ∈ range n, a i) + step * k ∧
      ∀ v ∈ p.support, v = x 0 ∨ ∃ i < n, v ∈ S i := by
  induction n generalizing k with
  | zero =>
    have kz : k = 0 := by simpa using bound
    exact ⟨.nil, .nil, by simp [kz], by simp⟩
  | succ n ih =>
    rw [sum_range_succ] at bound
    obtain ⟨j, hj, t, ht, eq⟩ := split_budget _ _ _ _ (gap n (by omega)) bound
    obtain ⟨p, hp, lp, sp⟩ := ih (fun i j l h => separate i j l (by omega))
      (fun i h => paths i (by omega)) (fun i h => gap i (by omega)) t ht
    obtain ⟨q, hq, lq, sq⟩ := paths n (by omega) j hj
    have disj : p.support.Disjoint q.support.tail := by
      intro v vp vq
      have vs := sq v (List.mem_of_mem_tail vq)
      have e : v = x n := by
        rcases sp _ vp with same | ⟨i, hi, mem⟩
        · by_cases nz : n = 0
          · simpa [nz] using same
          obtain ⟨u, _, _, reg⟩ := paths 0 (by omega) 0 (Nat.zero_le _)
          have init : v ∈ S 0 := same.symm ▸ reg _ u.start_mem_support
          exact separate 0 n (by omega) (by omega) v init vs
        · exact separate i n hi (by omega) v mem vs
      have hn := hq.support_nodup
      rw [← q.cons_tail_support, List.nodup_cons] at hn
      exact hn.1 (e ▸ vq)
    refine ⟨p.append q, (Walk.isPath_append p q).mpr ⟨hp, hq.tail, disj⟩, ?_, ?_⟩
    · rw [Walk.length_append, lp, lq, sum_range_succ, eq, Nat.mul_add]
      omega
    · intro v hv
      rcases (Walk.mem_support_append_iff p q).mp hv with h | h
      · rcases sp _ h with he | ⟨i, hi, hs⟩
        · exact .inl he
        · exact .inr ⟨i, by omega, hs⟩
      · exact .inr ⟨n, by omega, sq _ h⟩

/-- An outside closing path converts any dyadic hit in the progression into a
simple cycle, including when the closing path is a single edge. -/
theorem terminal_series_cycle {V : Type} (G : SimpleGraph V) (n step : ℕ) (x : ℕ → V)
    (S : ℕ → Set V) (a d r : ℕ → ℕ)
    (separate : ∀ i j, i < j → j < n → ∀ v ∈ S i, v ∈ S j → v = x j)
    (paths : ∀ i < n, ∀ j ≤ r i, ∃ p : G.Walk (x i) (x (i + 1)),
      p.IsPath ∧ p.length = a i + step * (d i * j) ∧ ∀ v ∈ p.support, v ∈ S i)
    (gap : ∀ i < n, d i ≤ 1 + ∑ h ∈ range i, d h * r h)
    (q : G.Walk (x n) (x 0)) (hq : q.IsPath)
    (outside : ∀ v ∈ q.support, v ≠ x n → v ≠ x 0 → ∀ i < n, v ∉ S i)
    (e : ℕ) (he : 2 ≤ e) (pos : 0 < step)
    (lo : (∑ i ∈ range n, a i) + q.length ≤ 2 ^ e)
    (hi : 2 ^ e ≤ (∑ i ∈ range n, a i) + q.length + step * (∑ i ∈ range n, d i * r i))
    (cong : step ∣ 2 ^ e - ((∑ i ∈ range n, a i) + q.length)) :
    ∃ c : G.Walk (x 0) (x 0), c.IsCycle ∧ c.length = 2 ^ e := by
  obtain ⟨k, hk⟩ := cong
  have bound : k ≤ ∑ i ∈ range n, d i * r i :=
    Nat.le_of_mul_le_mul_left (show step * k ≤ step * (∑ i ∈ range n, d i * r i) by omega) pos
  obtain ⟨p, hp, lp, sp⟩ := terminal_series G n step x S a d r separate paths gap k bound
  have length : p.length + q.length = 2 ^ e := by omega
  refine ⟨p.append q, hp.isCycle_append hq ?_ ?_, by rw [Walk.length_append, length]⟩
  · intro v vp vq
    have hp' := hp.support_nodup
    have hq' := hq.support_nodup
    rw [← p.cons_tail_support, List.nodup_cons] at hp'
    rw [← q.cons_tail_support, List.nodup_cons] at hq'
    have ne : v ≠ x 0 := fun h => hp'.1 (h ▸ vp)
    rcases sp v (List.mem_of_mem_tail vp) with h | ⟨i, hi, hs⟩
    · exact ne h
    · exact outside v (List.mem_of_mem_tail vq) (fun h => hq'.1 (h ▸ vq)) ne i hi hs
  · have h4 : 4 ≤ 2 ^ e := Nat.pow_le_pow_right (show 0 < 2 by decide) he
    omega

end Erdos64
