module

public import Mathlib.Algebra.BigOperators.Ring.Finset
public import Mathlib.Data.Finset.Max

/-!
# A weighted zero sum modulo a power of two

Assign a weight `2 ^ w i` dividing each natural number `d i`. Whenever
the total weight reaches a power of two, a nonempty selection sums
to a multiple of that power. No maximality of the exponents is needed.
-/

@[expose] public section

namespace Erdos64
open Finset

variable {ι : Type*}

/-- From two multiples of the same weight select one or both to reach
twice the divisibility. -/
private theorem dyadic_pair [DecidableEq ι] {i j : ι} (hne : i ≠ j)
    (d : ι → ℕ) (k : ℕ) (hi : 2 ^ k ∣ d i) (hj : 2 ^ k ∣ d j) :
    ∃ U ⊆ ({i,j} : Finset ι), U.Nonempty ∧ 2 ^ (k+1) ∣ ∑ x ∈ U, d x := by
  obtain ⟨a,ha⟩ := hi
  obtain ⟨b,hb⟩ := hj
  by_cases ea : 2 ∣ a
  · refine ⟨{i}, singleton_subset_iff.mpr (mem_insert_self _ _), singleton_nonempty _, ?_⟩
    rw [sum_singleton,ha,pow_succ]
    exact Nat.mul_dvd_mul_left _ ea
  by_cases eb : 2 ∣ b
  · refine ⟨{j}, subset_insert _ _, singleton_nonempty _, ?_⟩
    rw [sum_singleton,hb,pow_succ]
    exact Nat.mul_dvd_mul_left _ eb
  refine ⟨{i,j}, Subset.rfl, ⟨i, mem_insert_self _ _⟩, ?_⟩
  rw [sum_pair hne,ha,hb,← Nat.mul_add,pow_succ]
  exact Nat.mul_dvd_mul_left _ (by omega)

/-- A nonempty subset with sum divisible by the specified power of
two, assuming the total of the assigned dyadic weights reaches it. -/
theorem dyadic_subset (S : Finset ι) (d w : ι → ℕ) (s : ℕ)
    (div : ∀ i ∈ S, 2 ^ w i ∣ d i) (heavy : 2 ^ s ≤ ∑ i ∈ S, 2 ^ w i) :
    ∃ T ⊆ S, T.Nonempty ∧ 2 ^ s ∣ ∑ i ∈ T, d i := by
  classical
  induction S using Finset.strongInductionOn generalizing d w with
  | _ S ih =>
    have pos : 0 < 2 ^ s := Nat.pow_pos (by decide)
    have nonempty : S.Nonempty := by
      apply nonempty_iff_ne_empty.mpr
      intro h
      rw [h,sum_empty] at heavy
      exact (not_lt.mpr heavy) pos
    obtain ⟨i,hi,least⟩ := S.exists_min_image w nonempty
    by_cases high : s ≤ w i
    · refine ⟨{i}, singleton_subset_iff.mpr hi, singleton_nonempty _, ?_⟩
      rw [sum_singleton]
      exact dvd_trans (Nat.pow_dvd_pow _ high) (div _ hi)
    by_cases pair : ∃ j ∈ S.erase i, w j = w i
    · -- Merge two equal weights, using i as the new index.
      obtain ⟨j,hj,eq⟩ := pair
      obtain ⟨ne,mem⟩ := mem_erase.mp hj
      have keep : i ∈ S.erase j := mem_erase.mpr ⟨ne.symm,hi⟩
      obtain ⟨U,sub,neU,du⟩ := dyadic_pair ne.symm d (w i) (div i hi) (eq ▸ div j mem)
      let d' (x : ι) := if x = i then ∑ y ∈ U, d y else d x
      let w' (x : ι) := if x = i then w i + 1 else w x
      have div' : ∀ x ∈ S.erase j, 2 ^ w' x ∣ d' x := by
        intro x hx
        by_cases h : x = i
        · subst x
          simpa only [w',d',ite_eq_left rfl] using du
        · simpa only [w',d',ite_eq_right h] using div x (mem_of_mem_erase hx)
      have heavy' : 2 ^ s ≤ ∑ x ∈ S.erase j, 2 ^ w' x := by
        have tail : (∑ x ∈ (S.erase j).erase i, 2 ^ w' x) =
            ∑ x ∈ (S.erase j).erase i, 2 ^ w x :=
          sum_congr rfl fun _ hx => by rw [show w' _ = w _ from ite_eq_right (mem_erase.mp hx).1]
        rw [← add_sum_erase _ _ keep,tail,show w' i = w i + 1 from ite_eq_left rfl,pow_succ]
        rw [← add_sum_erase _ _ mem, ← add_sum_erase _ _ keep,eq] at heavy
        omega
      obtain ⟨T,st,nt,dt⟩ := ih _ (erase_ssubset mem) d' w' div' heavy'
      by_cases h : i ∈ T
      · -- Replace the merged index by its nonempty original selection.
        have US : U ⊆ S := sub.trans (insert_subset_iff.mpr ⟨hi,singleton_subset_iff.mpr mem⟩)
        have rest : T.erase i ⊆ S := (erase_subset _ _).trans (st.trans (erase_subset _ _))
        have disj : Disjoint U (T.erase i) := by
          apply disjoint_left.mpr
          intro x hx hu
          have xi := (mem_erase.mp hu).1
          have xj := (mem_erase.mp (st (mem_of_mem_erase hu))).1
          exact (mem_insert.mp (sub hx)).elim xi (fun e => xj (mem_singleton.mp e))
        refine ⟨U ∪ T.erase i,union_subset US rest,neU.mono subset_union_left,?_⟩
        rw [sum_union disj]
        have tail : (∑ x ∈ T.erase i, d' x) = ∑ x ∈ T.erase i, d x :=
          sum_congr rfl fun _ hx => ite_eq_right (mem_erase.mp hx).1
        rw [← add_sum_erase _ _ h,tail,show d' i = ∑ y ∈ U, d y from ite_eq_left rfl] at dt
        exact dt
      · refine ⟨T, st.trans (erase_subset _ _),nt,?_⟩
        have same : (∑ x ∈ T, d' x) = ∑ x ∈ T, d x :=
          sum_congr rfl fun x hx => ite_eq_right (show x ≠ i from fun e => h (e ▸ hx))
        exact same ▸ dt
    · -- A unique least weight cannot be needed to reach the threshold.
      have tail : 2 ^ (w i + 1) ∣ ∑ x ∈ S.erase i, 2 ^ w x := by
        apply dvd_sum
        intro x hx
        apply Nat.pow_dvd_pow
        have h := least x (mem_of_mem_erase hx)
        have ne : w x ≠ w i := fun e => pair ⟨x,hx,e⟩
        omega
      have enough : 2 ^ s ≤ ∑ x ∈ S.erase i, 2 ^ w x := by
        by_contra! small
        have gap := Nat.le_of_dvd (Nat.sub_pos_of_lt small)
          (Nat.dvd_sub (Nat.pow_dvd_pow 2 (show w i + 1 ≤ s by omega)) tail)
        rw [pow_succ] at gap
        rw [← add_sum_erase _ _ hi] at heavy
        omega
      obtain ⟨T,st,nt,dt⟩ := ih _ (erase_ssubset hi) d w
        (fun x hx => div x (mem_of_mem_erase hx)) enough
      exact ⟨T,st.trans (erase_subset _ _),nt,dt⟩

end Erdos64
