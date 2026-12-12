module

public import Erdos64.ReflectionCycles

/-!
# Reflection covers over arbitrary abelian groups

If a shift is a double, a preimage of it gives a natural starting sheet.
The only exceptions lead to explicit eight-cycles. If no shift is a double,
the sixteen-step word works starting from at least one of the first two shifts.
This proof allows infinite groups and elements of order two.
-/

@[expose] public section

namespace Erdos64.GroupReflection

open Reflection

variable {F : Type*} [AddCommGroup F]

private def Short (a b c : F) : Prop :=
  ∃ n, (n = 8 ∨ n = 16) ∧ Nonempty (CycleSequence (graph a b c).Adj n)

private theorem relabel (a b c a' b' c' : F) (i j : Fin 4)
    (he : ∀ x y, (graph a' b' c').Adj x y ↔
      (graph a b c).Adj (Translation.swapColors i j x) (Translation.swapColors i j y))
    (h : Short a' b' c') : Short a b c := by
  obtain ⟨n, hn, ⟨C⟩⟩ := h
  exact ⟨n, hn, ⟨C.mapInjective (Translation.swapColors i j) (Translation.swapColors i j).injective
    (fun x y hxy => (he x y).mp hxy)⟩⟩

private theorem swapAB (a b c : F) : Short b a c → Short a b c := by
  apply relabel a b c b a c 2 3
  rintro ⟨i,x⟩ ⟨j,y⟩
  fin_cases i <;> fin_cases j <;> simp [Translation.swapColors, Equiv.swap_apply_def, shift]

private theorem swapAC (a b c : F) : Short c b a → Short a b c := by
  apply relabel a b c c b a 1 3
  rintro ⟨i,x⟩ ⟨j,y⟩
  fin_cases i <;> fin_cases j <;> simp [Translation.swapColors, Equiv.swap_apply_def, shift]

private theorem swapBC (a b c : F) : Short a c b → Short a b c := by
  apply relabel a b c a c b 1 2
  rintro ⟨i,x⟩ ⟨j,y⟩
  fin_cases i <;> fin_cases j <;> simp [Translation.swapColors, Equiv.swap_apply_def, shift]

/-- The normalized (0,d,2d) eight-cycle translated back by b-x.
Only the endpoint c needs to be a double. -/
private theorem eight (a b c x : F) (hab : a ≠ b)
    (hx : x+x = c) (hm : c = b+b-a) : Short a b c := by
  let v : List (Fin 4 × F) :=
    [(0,b-x), (1,b-x), (3,x), (0,x), (2,x), (1,-x+a), (3,x-a+b), (2,b-x)]
  have hv : v.Nodup := by
    simp [v, List.nodup_cons]
    grind
  refine ⟨8, Or.inl rfl, ⟨Translation.sequenceOfFin (n := 8) (by decide)
    v.get (List.nodup_iff_injective_get.mp hv) ?_⟩⟩
  intro i
  fin_cases i <;> simp [v, shift] <;> grind

/-- Start the neutral word at a preimage of c under doubling. Only the two
arithmetic-progression exceptions can then obstruct simplicity. -/
private theorem with_double (a b c x : F)
    (hab : a+a ≠ b+b) (hac : a+a ≠ c+c) (hbc : b+b ≠ c+c)
    (hx : x+x = c) : Short a b c := by
  by_cases h : c = a+a-b
  · exact swapAB a b c (eight b a c x (by grind) hx h)
  by_cases k : c = b+b-a
  · exact eight a b c x (by grind) hx k
  refine ⟨16, Or.inr rfl, sixteen_add a b c x ?_ ?_ ?_ ?_ ?_ ?_ ?_ ?_⟩ <;> grind

/-- Without any double shifts, four forbidden values are outside the
doubling image. At least one of the starts a,b avoids the fifth value. -/
private theorem without_doubles (a b c : F)
    (hab : a+a ≠ b+b) (hac : a+a ≠ c+c) (hbc : b+b ≠ c+c)
    (ha : ∀ x, x+x ≠ a) (hb : ∀ x, x+x ≠ b) (hc : ∀ x, x+x ≠ c) :
    Short a b c := by
  obtain ⟨x, hx⟩ : ∃ x, x+x ≠ a-b+c := by
    by_cases h : a+a = a-b+c
    · exact ⟨b, hab.symm.trans_eq h⟩
    · exact ⟨a, h⟩
  refine ⟨16, Or.inr rfl, sixteen_add a b c x (by grind) (by grind) (by grind)
    (ha x) ?_ hx ?_ ?_⟩
  · have := hb (a-x)
    grind
  · have := hc (x-a+b)
    grind
  · have := ha (x+b-c)
    grind

/-- In any additive abelian group, the normalized reflection action admits
a simple 8- or 16-cycle whenever its three doubled shifts are distinct. -/
theorem short (a b c : F) (hab : a+a ≠ b+b) (hac : a+a ≠ c+c) (hbc : b+b ≠ c+c) :
    ∃ n, (n = 8 ∨ n = 16) ∧ Nonempty (CycleSequence (graph a b c).Adj n) := by
  by_cases hc : ∃ x, x+x = c
  · obtain ⟨x,hx⟩ := hc
    exact with_double a b c x hab hac hbc hx
  by_cases hb : ∃ x, x+x = b
  · obtain ⟨x,hx⟩ := hb
    exact swapBC a b c (with_double a c b x hac hab hbc.symm hx)
  by_cases ha : ∃ x, x+x = a
  · obtain ⟨x,hx⟩ := ha
    exact swapAC a b c (with_double c b a x hbc.symm hac.symm hab.symm hx)
  exact without_doubles a b c hab hac hbc
    (not_exists.mp ha) (not_exists.mp hb) (not_exists.mp hc)

end Erdos64.GroupReflection
