module

public import Erdos64.TerminalCut

/-!
# Balancing the two routes through each pentagon

A turn between adjacent contacts contributes two or five vertices.
Other turns contribute three or four. The choices are independent,
but the desired total must be twice or four times the number of turns.
-/

@[expose] public section
namespace Erdos64
open Finset

private theorem sum_on_subset {s t : Finset ℕ} (h : t ⊆ s) (c : ℕ) :
    (∑ i ∈ s, if i ∈ t then c else 0) = t.card * c := by
  rw [sum_ite_mem s t (fun _ => c), inter_eq_right.mpr h, sum_const, smul_eq_mul]

/-- When there is at least one nonadjacent turn, lower one adjacent
contribution from five to two per triple of adjacent turns. Lower the
remaining excess by one at each of at most two nonadjacent turns.
The only potential obstruction, a single nonadjacent turn with remainder
two, would make the number of turns divisible by three. -/
theorem pentagon_sum_of_not_dvd {n : ℕ} (h3 : ¬3 ∣ n) (near : ℕ → Prop) :
    ∃ w : ℕ → ℕ, (∀ i, i < n → ((near i → w i = 2 ∨ w i = 5) ∧
      (¬near i → w i = 3 ∨ w i = 4))) ∧
      ((∑ i ∈ range n, w i) = n*2 ∨ (∑ i ∈ range n, w i) = n*4) := by
  classical
  let A := (range n).filter near
  let B := (range n).filter fun i => ¬near i
  have total : A.card + B.card = n :=
    (card_filter_add_card_filter_not (s := range n) near).trans (card_range n)
  by_cases hb : B.card = 0
  · refine ⟨fun _ => 2, ?_, .inl (by simp [smul_eq_mul])⟩
    intro i hi
    have ha : near i := by
      by_contra h
      have hm : i ∈ B := mem_filter.mpr ⟨mem_range.mpr hi, h⟩
      exact (Nat.ne_of_gt (card_pos.mpr ⟨i,hm⟩)) hb
    exact ⟨fun _ => .inl rfl, fun hn => (hn ha).elim⟩
  have rem : A.card % 3 ≤ B.card := by
    by_contra h
    exact h3 (Nat.dvd_of_mod_eq_zero (by omega))
  obtain ⟨S,hS,hs⟩ := exists_subset_card_eq (Nat.div_le_self A.card 3)
  obtain ⟨T,hT,ht⟩ := exists_subset_card_eq rem
  let w (i : ℕ) := if near i then (if i ∈ S then 2 else 5) else (if i ∈ T then 3 else 4)
  refine ⟨w, ?_, .inr ?_⟩
  · intro i _
    by_cases ha : near i <;> simp [w,ha] <;> exact em _
  have balance : (∑ i ∈ range n, (w i + (if i ∈ S then 3 else 0) +
      (if i ∈ T then 1 else 0))) = ∑ i ∈ range n, (4 + (if near i then 1 else 0)) := by
    apply sum_congr rfl
    intro i _
    by_cases ha : near i
    · have hnt : i ∉ T := fun h => (mem_filter.mp (hT h)).2 ha
      by_cases h : i ∈ S <;> simp [w,ha,hnt,h]
    · have hns : i ∉ S := fun h => ha (mem_filter.mp (hS h)).2
      by_cases h : i ∈ T <;> simp [w,ha,hns,h]
  have ss : S ⊆ range n := hS.trans (filter_subset _ _)
  have st : T ⊆ range n := hT.trans (filter_subset _ _)
  rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, sum_on_subset ss 3,
    sum_on_subset st 1, hs, ht, sum_const, smul_eq_mul, card_range, sum_boole,
    Nat.cast_id] at balance
  change (∑ i ∈ range n, w i) + A.card / 3 * 3 + A.card % 3 * 1 =
    n * 4 + A.card at balance
  omega

/-- A dyadic quotient length always permits dyadic total length. -/
theorem pentagon_sum {n k : ℕ} (hn : n = 2^k) (_hk : 2 ≤ k) (near : ℕ → Prop) :
    ∃ w : ℕ → ℕ, (∀ i, i < n → ((near i → w i = 2 ∨ w i = 5) ∧
      (¬near i → w i = 3 ∨ w i = 4))) ∧
      ((∑ i ∈ range n, w i) = n*2 ∨ (∑ i ∈ range n, w i) = n*4) := by
  apply pentagon_sum_of_not_dvd
  rw [hn]
  exact fun h => (by decide : ¬3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow h)

end Erdos64
