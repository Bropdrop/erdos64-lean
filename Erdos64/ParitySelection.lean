module

public import Erdos64.TerminalCut
public import Mathlib.Data.Finset.SymmDiff
public import Mathlib.Data.Fintype.Powerset

/-!
# Selecting a nonempty set of columns with at most one odd row

Every column has three ones. If deleting one row makes the parity
map injective, the bound on the number of rows makes it surjective.
We then lift one singleton row and, if needed, toggle a single column.
-/

@[expose] public section

namespace Erdos64
open Finset
open scoped symmDiff

private theorem even_toggle {X : Type} [DecidableEq X] (R S T : Finset X)
    (same : (R ∩ S).card % 2 = (R ∩ T).card % 2) :
    (R ∩ (S ∆ T)).card % 2 = 0 := by
  have eq : R ∩ (S ∆ T) = (R ∩ S) ∆ (R ∩ T) := by
    ext x
    simp only [mem_inter, mem_symmDiff]
    tauto
  rw [eq, Finset.symmDiff_def]
  have disj : Disjoint ((R ∩ S) \ (R ∩ T)) ((R ∩ T) \ (R ∩ S)) :=
    disjoint_left.mpr fun _ hx hy => (mem_sdiff.mp hx).2 (mem_sdiff.mp hy).1
  rw [card_union_of_disjoint disj]
  have hs := card_sdiff_add_card_inter (R ∩ S) (R ∩ T)
  have ht := card_sdiff_add_card_inter (R ∩ T) (R ∩ S)
  rw [inter_comm (R ∩ T) (R ∩ S)] at ht
  omega

/-- If every column belongs to three rows and the number of rows
exceeds the number of columns by at most one, some nonempty selection
has even intersection with every row except possibly one. -/
theorem parity_selection {X Y : Type} [Fintype X] [Fintype Y] [Nonempty X] [Nonempty Y]
    [DecidableEq X] (R : Y → Finset X)
    (col : ∀ x : X, ((Finset.univ : Finset Y).filter (fun y => x ∈ R y)).card = 3)
    (size : Fintype.card Y ≤ Fintype.card X + 1) :
    ∃ S : Finset X, S.Nonempty ∧ ∃ z : Y, ∀ y : Y, y ≠ z → (R y ∩ S).card % 2 = 0 := by
  classical
  obtain ⟨x⟩ := ‹Nonempty X›
  obtain ⟨a,b,c,hab,hac,hbc,support⟩ := card_eq_three.mp (col x)
  have mem (y : Y) : x ∈ R y ↔ y = a ∨ y = b ∨ y = c := by
    have e := Finset.ext_iff.mp support y
    simpa only [mem_filter,mem_univ,true_and,mem_insert,mem_singleton] using e
  let F (S : Finset X) : Finset {y : Y // y ≠ a} :=
    univ.filter fun y => (R y.val ∩ S).card % 2 = 1
  have row (S : Finset X) (y : Y) (hy : y ≠ a) :
      (⟨y,hy⟩ : {y : Y // y ≠ a}) ∈ F S ↔ (R y ∩ S).card % 2 = 1 := by
    simp [F]
  by_cases inj : Function.Injective F
  · have small : Fintype.card {y : Y // y ≠ a} < Fintype.card Y :=
      Fintype.card_subtype_lt (x := a) (by simp)
    have eq : Fintype.card (Finset X) = Fintype.card (Finset {y : Y // y ≠ a}) := by
      refine le_antisymm (Fintype.card_le_of_injective F inj) ?_
      rw [Fintype.card_finset,Fintype.card_finset]
      exact Nat.pow_le_pow_right (by decide) (by omega)
    have onto := ((Fintype.bijective_iff_injective_and_card F).mpr ⟨inj,eq⟩).2
    obtain ⟨S,hS⟩ := onto {⟨b,hab.symm⟩}
    have odd (y : Y) (hy : y ≠ a) : (R y ∩ S).card % 2 = 1 ↔ y = b := by
      rw [← row S y hy, hS,mem_singleton]
      exact Subtype.ext_iff
    have nonempty : S.Nonempty := by
      have h := (odd b hab.symm).mpr rfl
      by_contra he
      simp [not_nonempty_iff_eq_empty.mp he] at h
    by_cases ha : (R a ∩ S).card % 2 = 0
    · refine ⟨S,nonempty,b,?_⟩
      intro y hy
      by_cases h : y = a
      · rwa [h]
      have := mt (odd y h).mp hy
      omega
    · have diff : S ≠ {x} := by
        have h := mt (odd c hac.symm).mp hbc.symm
        intro he
        rw [he,inter_singleton_of_mem ((mem c).mpr (.inr (.inr rfl)))] at h
        exact h rfl
      refine ⟨S ∆ {x},symmDiff_nonempty.mpr diff,c,?_⟩
      intro y hy
      apply even_toggle
      by_cases h : y = a
      · rw [h,inter_singleton_of_mem ((mem a).mpr (.inl rfl)),card_singleton]
        omega
      by_cases hb : y = b
      · rw [inter_singleton_of_mem ((mem y).mpr (.inr (.inl hb))),card_singleton]
        exact (odd y h).mpr hb
      have miss : x ∉ R y := by simp [mem y,h,hb,hy]
      have := mt (odd y h).mp hb
      rw [inter_singleton_of_notMem miss,card_empty]
      omega
  · unfold Function.Injective at inj
    push Not at inj
    obtain ⟨S,T,hST,ne⟩ := inj
    refine ⟨S ∆ T,symmDiff_nonempty.mpr ne,a,?_⟩
    intro y hy
    have equiv : (R y ∩ S).card % 2 = 1 ↔ (R y ∩ T).card % 2 = 1 := by
      rw [← row S y hy,← row T y hy,hST]
    apply even_toggle
    omega

end Erdos64
