module

public import Erdos64.TerminalCut

/-!
# Trimming the exceptional parity row

Each selected column has three incidences. When the unique possible
odd row has odd size, erasing one incidence leaves all rows empty or
paired and costs at most one unit in the total column deficit.
-/

@[expose] public section

namespace Erdos64
open Finset

theorem parity_trim {X Y : Type} [Fintype X] [Fintype Y] [DecidableEq X]
    (R : Y → Finset X)
    (col : ∀ x : X, ((univ : Finset Y).filter (fun y => x ∈ R y)).card = 3)
    (cap : ∀ y, (R y).card ≤ 3) (S : Finset X) (z : Y)
    (even : ∀ y : Y, y ≠ z → (R y ∩ S).card % 2 = 0) :
    ∃ T : Y → Finset X, (∀ y, T y ⊆ R y ∩ S) ∧
      (∀ y, (T y).card = 0 ∨ (T y).card = 2) ∧
      (∑ x ∈ S, (3 - ((univ : Finset Y).filter (fun y => x ∈ T y)).card)) ≤ 1 := by
  classical
  let B := fun y => R y ∩ S
  have bound (y : Y) : (B y).card ≤ 3 :=
    (card_le_card inter_subset_left).trans (cap y)
  have pair (y : Y) (he : (B y).card % 2 = 0) :
      (B y).card = 0 ∨ (B y).card = 2 := by
    have := bound y
    omega
  have full (x : X) (hx : x ∈ S) :
      ((univ : Finset Y).filter (fun y => x ∈ B y)).card = 3 := by
    simpa [B, hx] using col x
  by_cases hz : (B z).card % 2 = 0
  · refine ⟨B, fun _ => Subset.rfl, ?_, ?_⟩
    · intro y
      by_cases h : y = z
      · subst y
        exact pair z hz
      exact pair y (even y h)
    · rw [sum_eq_zero (fun x hx => by rw [full x hx, Nat.sub_self])]
      decide
  obtain ⟨a, ha⟩ := card_pos.mp (show 0 < (B z).card by omega)
  let T := fun y => if y = z then (B z).erase a else B y
  refine ⟨T, ?_, ?_, ?_⟩
  · intro y
    by_cases h : y = z
    · subst y
      rw [show T z = (B z).erase a from ite_eq_left rfl]
      exact erase_subset a (B z)
    · rw [show T y = B y from ite_eq_right h]
  · intro y
    by_cases h : y = z
    · subst y
      have := bound z
      rw [show T z = (B z).erase a from ite_eq_left rfl, card_erase_of_mem ha]
      omega
    · rw [show T y = B y from ite_eq_right h]
      exact pair y (even y h)
  · rw [sum_eq_single_of_mem a (mem_inter.mp ha).2]
    · have sub : ((univ : Finset Y).filter (fun y => a ∈ B y)).erase z ⊆
          (univ : Finset Y).filter (fun y => a ∈ T y) := by
        intro y hy
        obtain ⟨ne, he⟩ := mem_erase.mp hy
        exact mem_filter.mpr ⟨mem_univ _, by simpa [T, ne] using (mem_filter.mp he).2⟩
      have h := card_le_card sub
      rw [card_erase_of_mem (mem_filter.mpr ⟨mem_univ z, ha⟩),
        full a (mem_inter.mp ha).2] at h
      omega
    · intro x hx ne
      have eq : (univ : Finset Y).filter (fun y => x ∈ T y) =
          (univ : Finset Y).filter (fun y => x ∈ B y) := by
        ext y
        by_cases h : y = z
        · subst y
          simp [T, ne]
        · simp [T, h]
      rw [eq, full x hx, Nat.sub_self]

end Erdos64
