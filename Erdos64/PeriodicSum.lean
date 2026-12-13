module

public import Erdos64.TerminalCut

/-!
# Pentagon weights with a controlled proportion of nonadjacent turns

A nonadjacent turn has an extra step available, while an adjacent turn
has three. Two nonadjacent turns suffice to fill all residue classes.
The count bounds then ensure a power of two in the resulting interval,
with a few explicit short lengths treated separately.
-/

@[expose] public section
namespace Erdos64
open Finset

/-- Every integer in [2a + 3b, 5a + 4b] is attainable if b ≥ 2. -/
theorem pentagon_interval {a b m : ℕ} (hb : 2 ≤ b)
    (l : 2*a + 3*b ≤ m) (u : m ≤ 5*a + 4*b) :
    ∃ x y : ℕ, x ≤ a ∧ y ≤ b ∧ 2*a + 3*b + 3*x + y = m := by
  let d := m - (2*a + 3*b)
  by_cases h : d / 3 ≤ a
  · exact ⟨d / 3, d % 3, h, by omega, by dsimp [d]; omega⟩
  · dsimp [d] at h
    exact ⟨a, m - (2*a + 3*b + 3*a), le_rfl, by omega, by omega⟩

/-- For a controlled count of nonadjacent turns, one can choose the
numbers of long routes to make the length dyadic. -/
theorem periodic_sum (a b : ℕ) (hn : 4 ≤ a+b) (h5 : a+b ≠ 5)
    (lo : (a+b-1)/4 ≤ b) (hi : b ≤ (a+b+2)/4+1) :
    ∃ x y k : ℕ, x ≤ a ∧ y ≤ b ∧ 2 ≤ k ∧ 2*a+3*b+3*x+y = 2^k := by
  by_cases hb : 2 ≤ b
  · by_cases h : 2*(2*a + 3*b - 1) ≤ 5*a + 4*b
    · let t := 2*a + 3*b - 1
      have ht : 2^1 ≤ t := by dsimp [t]; omega
      have hk : 1 ≤ Nat.log 2 t := Nat.le_log_of_pow_le (by decide) ht
      have hlow := Nat.lt_pow_succ_log_self (b := 2) (by decide) t
      have hu := Nat.pow_log_le_self 2 (x := t) (by omega)
      have lower : 2*a + 3*b ≤ 2^(Nat.log 2 t + 1) := by
        have : t + 1 = 2*a + 3*b := by dsimp [t]; omega
        exact this ▸ hlow
      have upper : 2^(Nat.log 2 t + 1) ≤ 5*a + 4*b := by
        rw [pow_succ]
        exact (Nat.mul_le_mul_right 2 hu).trans (by dsimp [t]; omega)
      obtain ⟨x,y,hx,hy,he⟩ := pentagon_interval hb lower upper
      exact ⟨x,y,_,hx,hy,Nat.succ_le_succ hk,he⟩
    · exact ⟨0,1,4,by omega,by omega,by decide,by omega⟩
  · by_cases h : b = 0
    · exact ⟨0,0,3,by omega,by omega,by decide,by omega⟩
    have cases : a = 3 ∨ a = 5 ∨ a = 6 ∨ a = 7 := by omega
    rcases cases with rfl | rfl | rfl | rfl
    · exact ⟨2,1,4,by decide,by omega,by decide,by omega⟩
    · exact ⟨1,0,4,by decide,by omega,by decide,by omega⟩
    · exact ⟨0,1,4,by decide,by omega,by decide,by omega⟩
    · exact ⟨5,0,5,by decide,by omega,by decide,by omega⟩

private theorem sum_on_turns {s t : Finset ℕ} (h : t ⊆ s) (c : ℕ) :
    (∑ i ∈ s, if i ∈ t then c else 0) = t.card * c := by
  rw [sum_ite_mem s t (fun _ => c), inter_eq_right.mpr h, sum_const, smul_eq_mul]

/-- Assign the chosen long routes to actual turns. -/
theorem periodic_weights {n : ℕ} (hn : 4 ≤ n) (h5 : n ≠ 5)
    (near : ℕ → Prop) [DecidablePred near]
    (lo : (n-1)/4 ≤ ((range n).filter fun i => ¬near i).card)
    (hi : ((range n).filter fun i => ¬near i).card ≤ (n+2)/4+1) :
    ∃ (w : ℕ → ℕ) (k : ℕ), (∀ i, i < n → ((near i → w i = 2 ∨ w i = 5) ∧
      (¬near i → w i = 3 ∨ w i = 4))) ∧ 2 ≤ k ∧ (∑ i ∈ range n, w i) = 2^k := by
  let A := (range n).filter near
  let B := (range n).filter fun i => ¬near i
  have total : A.card + B.card = n :=
    (card_filter_add_card_filter_not (s := range n) near).trans (card_range n)
  obtain ⟨x,y,k,hx,hy,hk,he⟩ := periodic_sum A.card B.card
    (by rwa [total]) (by rwa [total]) (by rw [total]; exact lo) (by rw [total]; exact hi)
  obtain ⟨S,hS,hs⟩ := exists_subset_card_eq hx
  obtain ⟨T,hT,ht⟩ := exists_subset_card_eq hy
  let w (i : ℕ) := 2 + (if ¬near i then 1 else 0) +
    (if i ∈ S then 3 else 0) + (if i ∈ T then 1 else 0)
  refine ⟨w,k,?_,hk,?_⟩
  · intro i _
    by_cases ha : near i
    · have hnt : i ∉ T := fun h => (mem_filter.mp (hT h)).2 ha
      by_cases h : i ∈ S <;> simp [w,ha,hnt,h]
    · have hns : i ∉ S := fun h => ha (mem_filter.mp (hS h)).2
      by_cases h : i ∈ T <;> simp [w,ha,hns,h]
  · have ss : S ⊆ range n := hS.trans (filter_subset _ _)
    have st : T ⊆ range n := hT.trans (filter_subset _ _)
    dsimp only [w]
    rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, sum_on_turns ss 3,
      sum_on_turns st 1, hs, ht, sum_const, smul_eq_mul, card_range, sum_boole, Nat.cast_id]
    change n * 2 + B.card + x * 3 + y * 1 = 2^k
    omega

end Erdos64
