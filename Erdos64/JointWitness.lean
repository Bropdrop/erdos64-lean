module

public import Erdos64.LayerSelection

/-!
# Witnesses compatible at one selection

A collection of events missing the origin and covering all other
Boolean points must, at one point, collectively involve every switch.
The events may overlap and may have extra restrictions such as chords.
The proof uses the full alternating coefficient of the uncovered set.
-/

@[expose] public section

namespace Erdos64

open Finset

variable {ι W : Type}

private theorem cancel_switch [DecidableEq ι] {u : Finset ι} {i : ι}
    (hi : i ∈ u) (F : Finset ι → ℤ)
    (hs : ∀ s ⊆ u, i ∉ s → F (insert i s) = F s) :
    (∑ s ∈ u.powerset, (-1 : ℤ)^s.card * F s) = 0 := by
  conv_lhs => rw [← insert_erase hi]
  rw [sum_powerset_insert (notMem_erase _ _), ← sum_add_distrib]
  apply sum_eq_zero
  intro s h
  have hsub := mem_powerset.mp h
  have hn : i ∉ s := fun he => notMem_erase _ _ (hsub he)
  rw [hs s (hsub.trans (erase_subset _ _)) hn, card_insert_of_notMem hn, pow_succ]
  simp

/-- `uses w i` may overestimate the dependence of event w on switch i.
There is one nonempty selection at which *simultaneously active* events
use every switch. The event type itself need not be finite. -/
theorem joint_witness [DecidableEq ι] (u : Finset ι) (hu : u.Nonempty)
    (active : W → Finset ι → Prop) (uses : W → ι → Prop)
    (origin : ∀ w, ¬ active w ∅)
    (stable : ∀ w i, i ∈ u → ¬ uses w i →
      ∀ s ⊆ u, i ∉ s → (active w (insert i s) ↔ active w s))
    (cover : ∀ s ⊆ u, s.Nonempty → ∃ w, active w s) :
    ∃ s ⊆ u, s.Nonempty ∧ ∀ i ∈ u, ∃ w, active w s ∧ uses w i := by
  classical
  obtain ⟨w₀,_⟩ := cover u Subset.rfl hu
  have sel (s : Finset ι) : ∃ w, s ⊆ u → s.Nonempty → active w s := by
    by_cases h : s ⊆ u ∧ s.Nonempty
    · obtain ⟨w, hw⟩ := cover _ h.1 h.2
      exact ⟨w,fun _ _ => hw⟩
    · exact ⟨w₀,fun hs ht => (h ⟨hs,ht⟩).elim⟩
  choose pick hpick using sel
  let pool := u.powerset.image pick
  let f (s : Finset ι) (w : W) : ℤ := if active w s then 1 else 0
  have uncovered :
      (∑ s ∈ u.powerset, (-1 : ℤ)^s.card * ∏ w ∈ pool, (1 - f s w)) = 1 := by
    rw [sum_eq_single_of_mem ∅ (mem_powerset.mpr (empty_subset _))]
    · simp [f,origin]
    intro s hs hne
    have hw : pick s ∈ pool := mem_image_of_mem pick hs
    have ha := hpick s (mem_powerset.mp hs) (nonempty_iff_ne_empty.mpr hne)
    rw [prod_eq_zero hw (by simp [f, ha]), mul_zero]
  have expansion (s : Finset ι) :
      (∏ w ∈ pool, (1 - f s w)) =
        ∑ t ∈ pool.powerset, (-1 : ℤ)^t.card * ∏ w ∈ t, f s w := by
    simpa using prod_sub (fun _ => (1 : ℤ)) (f s) pool
  simp_rw [expansion, mul_sum, ← mul_assoc] at uncovered
  rw [sum_comm] at uncovered
  obtain ⟨t,_,ht⟩ := exists_ne_zero_of_sum_ne_zero (ne_of_eq_of_ne uncovered one_ne_zero)
  let F (s : Finset ι) : ℤ := (-1)^t.card * ∏ w ∈ t, f s w
  have hsum : (∑ s ∈ u.powerset, (-1 : ℤ)^s.card * F s) ≠ 0 := by
    simpa only [F, ← mul_assoc] using ht
  obtain ⟨s,hs,hn⟩ := exists_ne_zero_of_sum_ne_zero hsum
  have allActive (w : W) (hw : w ∈ t) : active w s := by
    by_contra h
    have hz : f s w = 0 := by simp [f,h]
    exact hn (by simp [F, prod_eq_zero hw hz])
  have touches (i : ι) (hi : i ∈ u) : ∃ w ∈ t, uses w i := by
    by_contra! h
    apply hsum
    apply cancel_switch hi
    intro v hv hne
    unfold F
    congr 1
    apply prod_congr rfl
    intro w hw
    simp only [f, stable w i hi (h w hw) v hv hne]
  obtain ⟨i,hi⟩ := hu
  obtain ⟨w,hw,_⟩ := touches i hi
  refine ⟨s, mem_powerset.mp hs, nonempty_iff_ne_empty.mpr ?_, ?_⟩
  · rintro rfl
    exact origin w (allActive w hw)
  intro j hj
  obtain ⟨v,hv,he⟩ := touches j hj
  exact ⟨v, allActive v hv, he⟩

end Erdos64
