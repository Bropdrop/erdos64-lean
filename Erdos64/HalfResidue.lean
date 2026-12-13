module

public import Mathlib.Data.Int.ModEq
public import Mathlib.Algebra.Order.BigOperators.Group.Finset
public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Finset.Max

/-!
# A weighted subset sum of half the modulus

For signed increments of exact dyadic weight strictly below the
modulus, weight at least `2 ^ (s+1) - 1` forces a subset with sum
`2 ^ s` modulo `2 ^ (s+1)`. Its weight is less than the modulus.

In the exact-weight case all residues occur. Merge two odd increments
into one of weight two by permitting a common shift of the target.
If there is only one odd increment, fix the parity and halve.
-/

@[expose] public section

namespace Erdos64
open Finset

variable {ι : Type*}

/-- Discard least weights until the remainder is one unit short of
the modulus, for a unit dividing every retained weight. -/
private theorem trim_dyadic (S : Finset ι) (w : ι → ℕ) (s : ℕ)
    (small : ∀ i ∈ S, w i ≤ s)
    (heavy : 2 ^ (s+1) - 1 ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ T ⊆ S, ∃ k ≤ s, (∀ i ∈ T, k ≤ w i) ∧ (∑ i ∈ T, 2 ^ w i) + 2 ^ k = 2 ^ (s+1) := by
  classical
  induction S using Finset.induction_on_min_value w with
  | empty =>
    simp only [sum_empty] at heavy
    have h : 0 < 2 ^ s := Nat.pow_pos (by decide)
    rw [pow_succ] at heavy
    omega
  | insert i S fresh least ih =>
    by_cases good : 2 ^ (s+1) - 1 ≤ ∑ j ∈ S, 2 ^ w j
    · obtain ⟨T,hT,h⟩ := ih (fun j hj => small j (mem_insert_of_mem hj)) good
      exact ⟨T,hT.trans (subset_insert i S),h⟩
    rw [sum_insert fresh] at heavy
    by_cases exactWeight : 2 ^ w i + (∑ j ∈ S, 2 ^ w j) + 1 = 2 ^ (s+1)
    · refine ⟨insert i S,Subset.rfl,0,Nat.zero_le _,fun _ _ => Nat.zero_le _,?_⟩
      rw [sum_insert fresh,pow_zero]
      exact exactWeight
    have hi := small i (mem_insert_self _ _)
    have tail : 2 ^ w i ∣ ∑ j ∈ S, 2 ^ w j :=
      dvd_sum fun j hj => Nat.pow_dvd_pow _ (least j hj)
    have gap := Nat.le_of_dvd (Nat.sub_pos_of_lt (show (∑ j ∈ S, 2 ^ w j) < 2 ^ (s+1) by omega))
      (Nat.dvd_sub (Nat.pow_dvd_pow 2 (show w i ≤ s+1 by omega)) tail)
    exact ⟨S,subset_insert i S,w i,hi,least,by omega⟩

/-- Factor out a common power of two from the increments and weights. -/
private theorem divide_dyadic (S : Finset ι) (d : ι → ℤ) (w : ι → ℕ) (k n : ℕ)
    (val : ∀ i ∈ S, ∃ a : ℤ, d i = 2 ^ w i * (2*a+1))
    (low : ∀ i ∈ S, k ≤ w i)
    (total : (∑ i ∈ S, 2 ^ w i) + 2 ^ k = 2 ^ (k+n)) :
    ∃ e : ι → ℤ, (∀ i ∈ S, d i = 2 ^ k * e i) ∧
      (∀ i ∈ S, ∃ a : ℤ, e i = 2 ^ (w i - k) * (2*a+1)) ∧
      (∑ i ∈ S, 2 ^ (w i - k)) + 1 = 2 ^ n := by
  have point (i) (hi : i ∈ S) :
      ∃ a : ℤ, d i = 2 ^ k * (2 ^ (w i - k) * (2*a+1)) := by
    obtain ⟨a,h⟩ := val i hi
    exact ⟨a, by rw [h,← mul_assoc,← pow_add,Nat.add_sub_of_le (low i hi)]⟩
  have nz : (2:ℤ) ^ k ≠ 0 := Int.pow_ne_zero (by decide)
  refine ⟨fun i => d i / 2 ^ k,?_,?_,?_⟩
  · intro i hi
    obtain ⟨a,h⟩ := point i hi
    dsimp only
    rw [h,Int.mul_ediv_cancel_left _ nz]
  · intro i hi
    obtain ⟨a,h⟩ := point i hi
    exact ⟨a, by dsimp only; rw [h,Int.mul_ediv_cancel_left _ nz]⟩
  · apply Nat.mul_left_cancel (n := 2 ^ k) (Nat.pow_pos (by decide))
    rw [mul_add,mul_one,mul_sum,← pow_add]
    have h : (∑ i ∈ S, 2 ^ k * 2 ^ (w i - k)) = ∑ i ∈ S, 2 ^ w i :=
      sum_congr rfl fun i hi => by rw [← pow_add,Nat.add_sub_of_le (low i hi)]
    rw [h,total]

/-- Two subsets of a pair of odd increments have difference twice
an odd number. Use either both against neither or one against the other. -/
private theorem odd_difference [DecidableEq ι] (d : ι → ℤ) {i j : ι} (ne : i ≠ j)
    (hi : ∃ a : ℤ, d i = 2*a+1) (hj : ∃ a : ℤ, d j = 2*a+1) :
    ∃ A ⊆ ({i,j} : Finset ι), ∃ B ⊆ ({i,j} : Finset ι),
      ∃ a : ℤ, (∑ x ∈ A, d x) - (∑ x ∈ B, d x) = 2 * (2*a+1) := by
  obtain ⟨a,ha⟩ := hi
  obtain ⟨b,hb⟩ := hj
  by_cases even : 2 ∣ a+b
  · refine ⟨{i,j},Subset.rfl,∅,empty_subset _,(a+b)/2,?_⟩
    rw [sum_pair ne,sum_empty]
    omega
  · refine ⟨{i},singleton_subset_iff.mpr (mem_insert_self _ _),
        {j},subset_insert _ _,(a-b-1)/2,?_⟩
    rw [sum_singleton,sum_singleton]
    omega

/-- Exact total weight one below a power of two realizes every
residue modulo that power, even for signed increments. -/
theorem full_residues (S : Finset ι) (d : ι → ℤ) (w : ι → ℕ) (n : ℕ)
    (val : ∀ i ∈ S, ∃ a : ℤ, d i = 2 ^ w i * (2*a+1))
    (total : (∑ i ∈ S, 2 ^ w i) + 1 = 2 ^ n) (t : ℤ) :
    ∃ T ⊆ S, (∑ i ∈ T, d i) ≡ t [ZMOD 2 ^ n] := by
  classical
  induction S using Finset.strongInductionOn generalizing d w n t with
  | _ S ih =>
    cases n with
    | zero =>
      refine ⟨∅,empty_subset _,?_⟩
      rw [pow_zero]
      exact Int.modEq_one
    | succ n =>
      have one : ∃ i ∈ S, w i = 0 := by
        by_contra! no
        have even : 2 ∣ (∑ i ∈ S, 2 ^ w i) :=
          dvd_sum fun i hi => by
            have h := no i hi
            simpa using (Nat.pow_dvd_pow 2 (show 1 ≤ w i by omega))
        rw [pow_succ] at total
        omega
      obtain ⟨i,hi,wi⟩ := one
      have oi : ∃ a : ℤ, d i = 2*a+1 := by simpa [wi] using val i hi
      by_cases pair : ∃ j ∈ S.erase i, w j = 0
      · -- The two odd entries permit a choice of A or B. Replacing
        -- their difference by a weight-two entry preserves the total.
        obtain ⟨j,hj,wj⟩ := pair
        obtain ⟨ne,mem⟩ := mem_erase.mp hj
        have keep : i ∈ S.erase j := mem_erase.mpr ⟨ne.symm,hi⟩
        have oj : ∃ a : ℤ, d j = 2*a+1 := by simpa [wj] using val j mem
        obtain ⟨A,sa,B,sb,a,h⟩ := odd_difference d ne.symm oi oj
        let D := (∑ x ∈ A, d x) - (∑ x ∈ B, d x)
        let d' (x : ι) := if x = i then D else d x
        let w' (x : ι) := if x = i then 1 else w x
        have val' : ∀ x ∈ S.erase j, ∃ a : ℤ, d' x = 2 ^ w' x * (2*a+1) := by
          intro x hx
          by_cases hx' : x = i
          · subst x
            exact ⟨a, by simpa [d',w',D] using h⟩
          · simpa [d',w',hx'] using val x (mem_of_mem_erase hx)
        have total' : (∑ x ∈ S.erase j, 2 ^ w' x) + 1 = 2 ^ (n+1) := by
          have tail : (∑ x ∈ (S.erase j).erase i, 2 ^ w' x) =
              ∑ x ∈ (S.erase j).erase i, 2 ^ w x :=
            sum_congr rfl fun x hx => by rw [show w' x = w x from ite_eq_right (mem_erase.mp hx).1]
          rw [← add_sum_erase _ _ keep,tail,show w' i = 1 from ite_eq_left rfl,pow_one]
          rw [← add_sum_erase _ _ mem,← add_sum_erase _ _ keep,wi,wj,pow_zero] at total
          omega
        obtain ⟨T,st,hit⟩ := ih _ (erase_ssubset mem) d' w' (n+1) val' total'
          (t - ∑ x ∈ B, d x)
        have sub : ({i,j} : Finset ι) ⊆ S :=
          insert_subset_iff.mpr ⟨hi,singleton_subset_iff.mpr mem⟩
        have rest : T ⊆ S := st.trans (erase_subset _ _)
        have disj (U V : Finset ι) (hu : U ⊆ {i,j}) (hv : V ⊆ T) (hn : i ∉ V) : Disjoint U V := by
          apply disjoint_left.mpr
          intro x hx hV
          have xj := (mem_erase.mp (st (hv hV))).1
          exact (mem_insert.mp (hu hx)).elim (fun e => hn (e ▸ hV)) (fun e => xj (mem_singleton.mp e))
        have reached := hit.add_left (∑ x ∈ B, d x)
        rw [add_sub_cancel] at reached
        by_cases chosen : i ∈ T
        · refine ⟨A ∪ T.erase i,union_subset (sa.trans sub) ((erase_subset _ _).trans rest),?_⟩
          rw [sum_union (disj _ _ sa (erase_subset _ _) (notMem_erase _ _))]
          have tail : (∑ x ∈ T.erase i, d' x) = ∑ x ∈ T.erase i, d x :=
            sum_congr rfl fun _ hx => ite_eq_right (mem_erase.mp hx).1
          rw [← add_sum_erase _ _ chosen,tail,show d' i = D from ite_eq_left rfl,
            ← add_assoc,show (∑ x ∈ B, d x) + D = ∑ x ∈ A, d x from by unfold D; omega] at reached
          exact reached
        · refine ⟨B ∪ T,union_subset (sb.trans sub) rest,?_⟩
          rw [sum_union (disj _ _ sb Subset.rfl chosen)]
          have same : (∑ x ∈ T, d' x) = ∑ x ∈ T, d x :=
            sum_congr rfl fun x hx => ite_eq_right (show x ≠ i from fun e => chosen (e ▸ hx))
          rw [same] at reached
          exact reached
      · -- There is one odd entry. Use it exactly when t is odd.
        have low : ∀ x ∈ S.erase i, 1 ≤ w x := by
          intro x hx
          have ne : w x ≠ 0 := fun e => pair ⟨x,hx,e⟩
          omega
        have size : (∑ x ∈ S.erase i, 2 ^ w x) + 2 ^ 1 = 2 ^ (1+n) := by
          rw [← add_sum_erase _ _ hi,wi,pow_zero] at total
          rw [add_comm 1 n,pow_one]
          omega
        obtain ⟨e,scale,ev,et⟩ := divide_dyadic _ d w 1 n
          (fun x hx => val x (mem_of_mem_erase hx)) low size
        have all (r : ℤ) : ∃ T ⊆ S.erase i, (∑ x ∈ T, d x) ≡ 2*r [ZMOD 2 ^ (n+1)] := by
          obtain ⟨T,st,hit⟩ := ih _ (erase_ssubset hi) e (fun x => w x - 1) n ev et r
          have eq : (∑ x ∈ T, d x) = 2 * ∑ x ∈ T, e x := by
            rw [mul_sum]
            exact sum_congr rfl fun x hx => by simpa using scale x (st hx)
          refine ⟨T,st,?_⟩
          rw [eq,pow_succ']
          exact hit.mul_left'
        by_cases even : 2 ∣ t
        · obtain ⟨T,st,hit⟩ := all (t/2)
          rw [show 2 * (t/2) = t from by omega] at hit
          exact ⟨T,st.trans (erase_subset _ _),hit⟩
        · obtain ⟨T,st,hit⟩ := all ((t-d i)/2)
          obtain ⟨a,ha⟩ := oi
          refine ⟨insert i T,insert_subset_iff.mpr ⟨hi,st.trans (erase_subset _ _)⟩,?_⟩
          rw [sum_insert (subset_erase.mp st).2]
          have reached := hit.add_left (d i)
          rw [show d i + 2 * ((t-d i)/2) = t from by omega] at reached
          exact reached

/-- Enough total weight from increments of individual weight below
the modulus permits a subset realizing half the modulus. -/
theorem half_residue (S : Finset ι) (d : ι → ℤ) (w : ι → ℕ) (s : ℕ)
    (val : ∀ i ∈ S, ∃ a : ℤ, d i = 2 ^ w i * (2*a+1))
    (small : ∀ i ∈ S, w i ≤ s)
    (heavy : 2 ^ (s+1) - 1 ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ T ⊆ S, (∑ i ∈ T, 2 ^ w i : ℕ) < 2 ^ (s+1) ∧
      (∑ i ∈ T, d i) ≡ 2 ^ s [ZMOD 2 ^ (s+1)] := by
  obtain ⟨U,sub,k,hk,low,total⟩ := trim_dyadic S w s small heavy
  have n : k + (s-k+1) = s+1 := by omega
  obtain ⟨e,scale,ev,et⟩ := divide_dyadic U d w k (s-k+1)
    (fun i hi => val i (sub hi)) low (by rw [n,total])
  obtain ⟨T,st,hit⟩ := full_residues U e (fun i => w i - k) (s-k+1) ev et (2 ^ (s-k))
  refine ⟨T,st.trans sub,?_,?_⟩
  · have pos : 0 < 2 ^ k := Nat.pow_pos (by decide)
    exact lt_of_le_of_lt (sum_le_sum_of_subset st) (by omega)
  · have eq : (∑ x ∈ T, d x) = 2 ^ k * ∑ x ∈ T, e x := by
      rw [mul_sum]
      exact sum_congr rfl fun x hx => scale x (st hx)
    have reached := hit.mul_left' (c := 2 ^ k)
    rw [← pow_add,← pow_add,n,Nat.add_sub_of_le hk] at reached
    rw [eq]
    exact reached

end Erdos64
