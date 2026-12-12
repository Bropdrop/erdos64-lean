module

public import Erdos64.Translation

/-!
# The neutral sixteen-step word for affine reflections

After star normalization each non-star map is an involution `x ↦ -x + d`.
The lifted word closes for every start. For distinct shifts its collisions
are exactly five linear conditions, giving at most five exceptional starts
when two is invertible.
-/

@[expose] public section

namespace Erdos64.Reflection

section Additive

variable {F : Type*} [AddCommGroup F]

/-- Shifts agree in both orientations because the edge maps are involutions. -/
def shift (a b c : F) (i j : Fin 4) : F :=
  match i.val, j.val with
  | 1, 2 | 2, 1 => a
  | 1, 3 | 3, 1 => b
  | 2, 3 | 3, 2 => c
  | _, _ => 0

theorem shift_reverse (a b c : F) (i j : Fin 4) :
    shift a b c j i = shift a b c i j := by
  fin_cases i <;> fin_cases j <;> rfl

/-- The normalized reflection cover on abelian group coordinates. -/
def graph (a b c : F) : SimpleGraph (Fin 4 × F) where
  Adj x y := x.1 ≠ y.1 ∧ (if x.1 = 0 ∨ y.1 = 0 then y.2 = x.2
    else y.2 = -x.2 + shift a b c x.1 y.1)
  symm := ⟨by
    intro x y h
    refine ⟨h.1.symm, ?_⟩
    rw [shift_reverse]
    have h' := h.2
    split at h' <;> rename_i hstar
    · rw [ite_eq_left hstar.symm]
      exact h'.symm
    · rw [ite_eq_right (mt Or.symm hstar), h']
      abel⟩
  loopless := ⟨by intro x h; exact h.1 rfl⟩

@[simp] theorem graph_adj (a b c : F) (x y : Fin 4 × F) :
    (graph a b c).Adj x y ↔ x.1 ≠ y.1 ∧ (if x.1 = 0 ∨ y.1 = 0 then y.2 = x.2
      else y.2 = -x.2 + shift a b c x.1 y.1) := Iff.rfl

/-- Lift of the word 01201302301201320, omitting the final return. -/
def word (a b c x : F) : List (Fin 4 × F) :=
  [(0, x), (1, x), (2, -x+a), (0, -x+a),
   (1, -x+a), (3, x-a+b), (0, x-a+b), (2, x-a+b),
   (3, -x+a-b+c), (0, -x+a-b+c), (1, -x+a-b+c), (2, x+b-c),
   (0, x+b-c), (1, x+b-c), (3, -x+c), (2, x)]

set_option maxHeartbeats 2000000 in
/-- All same-color comparisons, including the converse. The five forbidden
equations already occur at the color-zero indices (0,3), (3,6), (0,9),
(6,9), and (9,12), respectively. -/
theorem word_nodup_iff_add (a b c x : F) :
    (word a b c x).Nodup ↔
      a ≠ b ∧ a ≠ c ∧ b ≠ c ∧
      x+x ≠ a ∧ x+x ≠ (a+a)-b ∧ x+x ≠ a-b+c ∧
      x+x ≠ (a+a)-(b+b)+c ∧ x+x ≠ a-(b+b)+(c+c) := by
  simp [word, List.nodup_cons, not_or]
  grind (splits := 30)

/-- The neutral word always follows the edge maps, including the last step
from (2,x) to (0,x), even at an exceptional starting sheet. -/
theorem word_adj (a b c x : F) (i : Fin 16) :
    (graph a b c).Adj ((word a b c x).get i)
      ((word a b c x).get ⟨(i.val + 1) % 16, Nat.mod_lt _ (by decide)⟩) := by
  fin_cases i <;> simp [word, shift] <;> abel

/-- Starting away from the five forbidden values gives a simple C16. -/
theorem sixteen_add (a b c x : F)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (h1 : x+x ≠ a) (h2 : x+x ≠ (a+a)-b) (h3 : x+x ≠ a-b+c)
    (h4 : x+x ≠ (a+a)-(b+b)+c) (h5 : x+x ≠ a-(b+b)+(c+c)) :
    Nonempty (CycleSequence (graph a b c).Adj 16) := by
  have hn := (word_nodup_iff_add a b c x).mpr ⟨hab, hac, hbc, h1, h2, h3, h4, h5⟩
  exact ⟨Translation.sequenceOfFin (n := 16) (by decide)
    (word a b c x).get (List.nodup_iff_injective_get.mp hn) (word_adj a b c x)⟩

end Additive

variable {F : Type*} [Field F]

/-- Field notation for the exact collision criterion. -/
theorem word_nodup_iff (a b c x : F) :
    (word a b c x).Nodup ↔
      a ≠ b ∧ a ≠ c ∧ b ≠ c ∧
      2*x ≠ a ∧ 2*x ≠ 2*a-b ∧ 2*x ≠ a-b+c ∧
      2*x ≠ 2*a-2*b+c ∧ 2*x ≠ a-2*b+2*c := by
  simpa only [two_mul] using word_nodup_iff_add a b c x

/-- When two is invertible, the bad starts form a set of size at most five.
The five values need not be distinct. -/
theorem bad_starts (a b c : F) (h : (2 : F) ≠ 0)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    ∃ S : Finset F, S.card ≤ 5 ∧ ∀ x, x ∈ S ↔ ¬(word a b c x).Nodup := by
  classical
  refine ⟨{a/2, (2*a-b)/2, (a-b+c)/2, (2*a-2*b+c)/2, (a-2*b+2*c)/2},
    Finset.card_le_five, ?_⟩
  intro x
  simp only [Finset.mem_insert, Finset.mem_singleton, eq_div_iff h, mul_comm x 2,
    word_nodup_iff]
  tauto

/-- Starting away from the five forbidden values gives a simple C16. -/
theorem sixteen (a b c x : F)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (h1 : 2*x ≠ a) (h2 : 2*x ≠ 2*a-b) (h3 : 2*x ≠ a-b+c)
    (h4 : 2*x ≠ 2*a-2*b+c) (h5 : 2*x ≠ a-2*b+2*c) :
    Nonempty (CycleSequence (graph a b c).Adj 16) := by
  have hn := (word_nodup_iff a b c x).mpr ⟨hab, hac, hbc, h1, h2, h3, h4, h5⟩
  exact ⟨Translation.sequenceOfFin (n := 16) (by decide)
    (word a b c x).get (List.nodup_iff_injective_get.mp hn) (word_adj a b c x)⟩

end Erdos64.Reflection
