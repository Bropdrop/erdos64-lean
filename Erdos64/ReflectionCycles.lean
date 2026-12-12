module

public import Erdos64.Reflection

/-!
# A particular start for the neutral word, and the exceptional eight-cycles

Normalize the shifts using the inverse coordinate change `z ↦ (b-a)z + a/2`.
Choosing the start `t/2` for the sixteen-cycle leaves only `t = -1` or
`t = 2` exceptional. We also give the midpoint witness so that the three
words specialize to all four small-field witnesses in the research packet.
-/

@[expose] public section

namespace Erdos64

/-- Transport an entire cycle, including its wraparound edge. -/
def CycleSequence.mapInjective {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W}
    {n : ℕ} (C : CycleSequence G.Adj n) (f : V → W) (hf : Function.Injective f)
    (he : ∀ x y, G.Adj x y → H.Adj (f x) (f y)) : CycleSequence H.Adj n where
  length_ge := C.length_ge
  vertex i := f (C.vertex i)
  vertex_injective hi hj h := C.vertex_injective hi hj (hf h)
  adjacent i hi := he _ _ (C.adjacent i hi)

namespace Reflection

variable {F : Type*} [Field F]

set_option maxHeartbeats 1000000

/-- This includes both the 3-element case and the last 5-element case. -/
private theorem minusOne :
    Nonempty (CycleSequence (graph (0 : F) 1 (-1)).Adj 8) := by
  let v : Fin 8 → Fin 4 × F :=
    ![(0,0), (1,0), (2,0), (3,-1), (0,-1), (2,-1), (1,1), (3,0)]
  refine ⟨Translation.sequenceOfFin (by decide) v ?_ ?_⟩
  · intro i j h
    fin_cases i <;> fin_cases j <;> simp [v] at h ⊢
  · intro i
    fin_cases i <;> simp [v, shift]

private theorem two :
    Nonempty (CycleSequence (graph (0 : F) 1 2).Adj 8) := by
  let v : Fin 8 → Fin 4 × F :=
    ![(0,0), (1,0), (3,1), (0,1), (2,1), (1,-1), (3,2), (2,0)]
  have h12 : (1 : F) ≠ 2 := by
    intro h
    apply one_ne_zero (α := F)
    linear_combination -h
  refine ⟨Translation.sequenceOfFin (by decide) v ?_ ?_⟩
  · intro i j h
    fin_cases i <;> fin_cases j <;> simp [v, h12, Ne.symm h12] at h ⊢
  · intro i
    fin_cases i <;> simp [v, shift]
    ring

private theorem midpoint (t : F) (ht : 2*t = 1) (hn : t ≠ 0) :
    Nonempty (CycleSequence (graph (0 : F) 1 t).Adj 8) := by
  let v : Fin 8 → Fin 4 × F :=
    ![(0,0), (1,0), (2,0), (3,t), (1,t), (0,t), (2,t), (3,0)]
  refine ⟨Translation.sequenceOfFin (by decide) v ?_ ?_⟩
  · intro i j h
    fin_cases i <;> fin_cases j <;> simp [v, hn, Ne.symm hn] at h ⊢
  · intro i
    fin_cases i <;> simp [v, shift]
    linear_combination ht

private theorem normalizedCycle (t : F) (h2 : (2 : F) ≠ 0) (ht : t ≠ 0) (hu : t ≠ 1) :
    ∃ n, (n = 8 ∨ n = 16) ∧ Nonempty (CycleSequence (graph 0 1 t).Adj n) := by
  by_cases hm : t = -1
  · subst t
    exact ⟨8, .inl rfl, minusOne⟩
  by_cases hd : t = 2
  · subst t
    exact ⟨8, .inl rfl, two⟩
  by_cases hh : 2*t = 1
  · exact ⟨8, .inl rfl, midpoint t hh ht⟩
  have hx : 2 * (t / 2) = t := mul_div_cancel₀ t h2
  refine ⟨16, .inr rfl, sixteen 0 1 t (t / 2) zero_ne_one ht.symm hu.symm ?_ ?_ ?_ ?_ ?_⟩
  · rwa [hx]
  · rw [hx]
    simpa using hm
  · rw [hx]
    intro h
    apply one_ne_zero (α := F)
    linear_combination h
  · rw [hx]
    intro h
    apply h2
    linear_combination h
  · rw [hx]
    intro h
    apply hd
    linear_combination -h

/-- Conjugation back from normalized shifts. The three non-star maps become
reflections with shifts `a`, `b`, `c`. Only injectivity is needed to transfer
simplicity. The map is also surjective since `b-a ≠ 0`. -/
theorem short (a b c : F) (h2 : (2 : F) ≠ 0)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    ∃ n, (n = 8 ∨ n = 16) ∧ Nonempty (CycleSequence (graph a b c).Adj n) := by
  have hd := sub_ne_zero.mpr hab.symm
  let t := (c-a)/(b-a)
  have ht : t ≠ 0 := div_ne_zero (sub_ne_zero.mpr hac.symm) hd
  have hu : t ≠ 1 := by
    intro h
    exact hbc.symm (sub_left_injective ((div_eq_one_iff_eq hd).mp h))
  obtain ⟨n, hn, ⟨C⟩⟩ := normalizedCycle t h2 ht hu
  let f : Fin 4 × F → Fin 4 × F := fun v => (v.1, (b-a)*v.2 + a/2)
  refine ⟨n, hn, ⟨C.mapInjective f ?_ ?_⟩⟩
  · intro x y h
    have hf := congrArg Prod.fst h
    have hg := congrArg Prod.snd h
    exact Prod.ext hf
      (mul_left_cancel₀ hd (add_right_cancel hg))
  · rintro ⟨i,x⟩ ⟨j,y⟩ ⟨hij, he⟩
    refine ⟨hij, ?_⟩
    change (if i = 0 ∨ j = 0 then y = x else y = -x + shift 0 1 t i j) at he
    change (if i = 0 ∨ j = 0 then (b-a)*y + a/2 = (b-a)*x + a/2
      else (b-a)*y + a/2 = -((b-a)*x + a/2) + shift a b c i j)
    split <;> rename_i hs
    · rw [ite_eq_left hs] at he
      rw [he]
    rw [ite_eq_right hs] at he
    have hsft : (b-a)*shift 0 1 t i j + a = shift a b c i j := by
      have hd' : (b-a)*t = c-a := mul_div_cancel₀ _ hd
      change i ≠ j at hij
      fin_cases i <;> fin_cases j <;> simp [shift, hd'] at hs hij ⊢
    rw [he, ← hsft]
    have half : 2*(a/2) = a := mul_div_cancel₀ a h2
    linear_combination half

end Reflection
end Erdos64
