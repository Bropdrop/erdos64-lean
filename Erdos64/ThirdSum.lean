module

public import Erdos64.PeriodicSum

/-!
# Pentagon weights when every third turn is nonadjacent

In addition to the adjacent and nonadjacent turns, one closing turn
may have coincident contacts (weight one). The choice of period three
still gives intervals nearly twice as wide at the upper end as at
the lower end. The residues of powers of two modulo seven exclude
the possible gaps.
-/

@[expose] public section
namespace Erdos64
open Finset

private theorem dyadic_mod_seven (k : ℕ) :
    2^k % 7 = 1 ∨ 2^k % 7 = 2 ∨ 2^k % 7 = 4 := by
  induction k with
  | zero => decide
  | succ k ih =>
    rw [pow_succ]
    omega

/-- Here `a` counts adjacent turns, `b` counts distinct nonadjacent
turns and `c` counts coincident turns. The only unresolved lengths
are three and five with the indicated closing conditions. -/
theorem third_sum (a b c : ℕ) (hn : 3 ≤ a+b+c) (hc : c ≤ 1)
    (lo : (a+b+c-1)/3 ≤ b) (hi : b+c ≤ (a+b+c+1)/3+1) :
    (∃ x y k : ℕ, x ≤ a ∧ y ≤ b ∧ 2 ≤ k ∧ 2*a+3*b+3*x+y+c = 2^k) ∨
      (a+b+c=5 ∧ c=0 ∧ b=1) ∨ (a+b+c=3 ∧ (c=1 ∨ b=0)) := by
  by_cases hb : 2 ≤ b
  · left
    let t := 2*a + 3*b + c - 1
    have ht : 2^1 ≤ t := by dsimp [t]; omega
    have hk : 1 ≤ Nat.log 2 t := Nat.le_log_of_pow_le (by decide) ht
    have hlow := Nat.lt_pow_succ_log_self (b := 2) (by decide) t
    have hu := Nat.pow_log_le_self 2 (x := t) (by omega)
    have ht' : t + 1 = 2*a + 3*b + c := by dsimp [t]; omega
    have lower : 2*a + 3*b ≤ 2^(Nat.log 2 t + 1) - c := by omega
    have upper : 2^(Nat.log 2 t + 1) - c ≤ 5*a + 4*b := by
      rw [pow_succ]
      let P := 2^Nat.log 2 t
      have hP : P ≤ t := hu
      change P*2-c ≤ 5*a+4*b
      by_contra h
      have deficit : (2*b+c = a+3) ∨ (2*b+c = a+4 ∧ c=0) := by omega
      have residues : P%7 = 1 ∨ P%7 = 2 ∨ P%7 = 4 := dyadic_mod_seven _
      have he : 7*b = P+7 ∨ 7*b = P+9 ∨ 7*b = P+4 := by omega
      clear * - he residues
      omega
    obtain ⟨x,y,hx,hy,he⟩ := pentagon_interval hb lower upper
    exact ⟨x,y,_,hx,hy,Nat.succ_le_succ hk,by omega⟩
  · by_cases hz : b = 0
    · exact Or.inr (Or.inr ⟨by omega, Or.inr hz⟩)
    by_cases hs : c = 0
    · have cases : a = 2 ∨ a = 3 ∨ a = 4 ∨ a = 5 := by omega
      rcases cases with rfl | rfl | rfl | rfl
      · exact Or.inl ⟨0,1,3,by decide,by omega,by decide,by omega⟩
      · exact Or.inl ⟨2,1,4,by decide,by omega,by decide,by omega⟩
      · exact Or.inr (Or.inl ⟨by omega,hs,by omega⟩)
      · exact Or.inl ⟨1,0,4,by decide,by omega,by decide,by omega⟩
    · have cases : a = 1 ∨ a = 2 ∨ a = 3 ∨ a = 4 := by omega
      rcases cases with rfl | rfl | rfl | rfl
      · exact Or.inr (Or.inr ⟨by omega, Or.inl (by omega)⟩)
      · exact Or.inl ⟨0,0,3,by decide,by omega,by decide,by omega⟩
      · exact Or.inl ⟨2,0,4,by decide,by omega,by decide,by omega⟩
      · exact Or.inl ⟨1,1,4,by decide,by omega,by decide,by omega⟩

/-- Assign local route weights, with a possible coincidence confined to
the last index, where a turn closes the cycle. -/
theorem third_weights {n : ℕ} (hn : 3 ≤ n) (near : ℕ → Prop) [DecidablePred near]
    (lo : (n-1)/3 ≤ ((range (n-1)).filter fun i => ¬near i).card)
    (hi : ((range (n-1)).filter fun i => ¬near i).card ≤ (n+1)/3)
    (same : Prop) :
    (∃ (w : ℕ → ℕ) (k : ℕ), (∀ i, i < n → ((i=n-1 ∧ same → w i = 1) ∧
      (¬(i=n-1 ∧ same) → ((near i → w i = 2 ∨ w i = 5) ∧
        (¬near i → w i = 3 ∨ w i = 4))))) ∧
      2 ≤ k ∧ (∑ i ∈ range n, w i) = 2^k) ∨
      (n=5 ∧ ¬same ∧ ((range (n-1)).filter fun i => ¬near i).card ≤ 1) ∨
       (n=3 ∧ (same ∨ ∀ i, i<n → near i)) := by
  classical
  let c : ℕ := if same then 1 else 0
  let m := n-c
  let A := (range m).filter near
  let B := (range m).filter fun i => ¬near i
  let D := (range (n-1)).filter fun i => ¬near i
  have hc : c ≤ 1 := by unfold c; split <;> decide
  have hm : m+c = n := by dsimp [m]; omega
  have total : A.card + B.card = m :=
    (card_filter_add_card_filter_not (s := range m) near).trans (card_range m)
  have hcount : D.card ≤ B.card ∧ B.card + c ≤ D.card + 1 := by
    by_cases hs : same
    · have he : B = D := by simp [B,D,m,c,hs]
      rw [he]
      omega
    · have hc0 : c = 0 := by simp [c,hs]
      have he : B = if ¬near (n-1) then insert (n-1) D else D := by
        unfold B
        rw [show m = n-1+1 by omega, range_add_one, filter_insert]
      have fresh : n-1 ∉ D := by simp [D]
      rw [he]
      split
      · rw [card_insert_of_notMem fresh]
        omega
      · omega
  change (n-1)/3 ≤ D.card at lo
  change D.card ≤ (n+1)/3 at hi
  rcases third_sum A.card B.card c (by omega) hc (by omega) (by omega) with
    ⟨x,y,k,hx,hy,hk,he⟩ | ⟨h5,hc0,hb⟩ | ⟨h3,hbad⟩
  · obtain ⟨S,hS,hs⟩ := exists_subset_card_eq hx
    obtain ⟨T,hT,ht⟩ := exists_subset_card_eq hy
    let u (i : ℕ) := 2 + (if ¬near i then 1 else 0) +
      (if i ∈ S then 3 else 0) + (if i ∈ T then 1 else 0)
    let w (i : ℕ) := if i < m then u i else 1
    refine Or.inl ⟨w,k,?_,hk,?_⟩
    · intro i hi'
      constructor
      · rintro ⟨rfl,h⟩
        simp [w,m,c,h]
      · intro h
        have him : i < m := by
          by_cases h' : same
          · have : i ≠ n-1 := fun heq => h ⟨heq,h'⟩
            omega
          · have : c = 0 := by simp [c,h']
            omega
        by_cases ha : near i
        · have hnt : i ∉ T := fun h => (mem_filter.mp (hT h)).2 ha
          by_cases h : i ∈ S <;> simp [w,him,u,ha,hnt,h]
        · have hns : i ∉ S := fun h => ha (mem_filter.mp (hS h)).2
          by_cases h : i ∈ T <;> simp [w,him,u,ha,hns,h]
    · have ss : S ⊆ range m := hS.trans (filter_subset _ _)
      have st : T ⊆ range m := hT.trans (filter_subset _ _)
      have main : (∑ i ∈ range m, w i) = 2*A.card + 3*B.card + 3*x + y := by
        have hw : (∑ i ∈ range m, w i) = ∑ i ∈ range m, u i := by
          refine sum_congr rfl fun i hi' => ?_
          simp [w, mem_range.mp hi']
        rw [hw]
        dsimp only [u]
        rw [sum_add_distrib, sum_add_distrib, sum_add_distrib,
          sum_ite_mem _ S (fun _ => 3), inter_eq_right.mpr ss,
          sum_ite_mem _ T (fun _ => 1), inter_eq_right.mpr st,
          sum_const, sum_const, sum_const, hs, ht, card_range,
          smul_eq_mul, smul_eq_mul, smul_eq_mul, sum_boole, Nat.cast_id]
        change m * 2 + B.card + x * 3 + y * 1 = _
        omega
      by_cases hc0 : c = 0
      · rw [show n = m by omega, main]
        omega
      · rw [show n = m+1 by omega, sum_range_succ, main]
        have : w m = 1 := by simp [w]
        omega
  · refine Or.inr (Or.inl ⟨by omega,?_,show D.card ≤ 1 by omega⟩)
    intro h
    simp [c,h] at hc0
  · refine Or.inr (Or.inr ⟨by omega,?_⟩)
    by_cases h : same
    · exact Or.inl h
    have hc0 : c = 0 := by simp [c,h]
    have hB : B = ∅ := card_eq_zero.mp (by omega)
    right
    intro i hi'
    by_contra h'
    have hiB : i ∈ B := mem_filter.mpr ⟨mem_range.mpr (by omega),h'⟩
    simp [hB] at hiB

end Erdos64
