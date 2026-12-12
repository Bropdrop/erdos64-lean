module

public import Erdos64.StarEmbedding
public import Erdos64.GroupReflection

/-!
# Signed translations on arbitrary abelian sheet groups

A non-star label may independently be a translation or a reflection. With
both signs present, some square has involutive monodromy. If all are
reflections, a coincidence among the doubled shifts also gives such a
square. The remaining cases use the translation and reflection words.
-/

@[expose] public section

namespace Erdos64

variable {S V : Type*} [AddCommGroup S] {G : SimpleGraph V} {p q r : S → S}

/-- The two choices of sign for a translation on an additive group. -/
def IsSigned (g : S → S) : Prop :=
  ∃ a, g = (fun x => x + a) ∨ g = (fun x => -x + a)

namespace StarEmbedding

/-- If a square returns the zero sheet after two turns, use the first
return. Equal intermediate sheets would force equal terminal sheets. -/
private theorem first_return (E : StarEmbedding G p q r) (i j k : Fin 4)
    (hc : [0,i,j,k].Nodup) (s t : S → S)
    (hs : ∀ x, G.Adj (E.f (i,x)) (E.f (j,s x)))
    (ht : ∀ x, G.Adj (E.f (j,x)) (E.f (k,t x)))
    (h : t (s (t (s 0))) = 0) : ShortCycle G := by
  by_cases hz : t (s 0) = 0
  · exact E.square i j k hc 0 (s 0) (hs _) (by simpa only [hz] using ht (s 0))
  refine E.twice i j k hc 0 (s 0) (t (s 0)) (s (t (s 0))) (Ne.symm hz)
    (fun he => hz ((congrArg t he).trans h)) (hs _) (ht _) (hs _) ?_
  simpa only [h] using ht (s (t (s 0)))

private theorem reflection_reverse (E : StarEmbedding G p q r)
    (i j : Fin 4) (a : S)
    (h : ∀ x, G.Adj (E.f (i,x)) (E.f (j,-x+a))) (x : S) :
    G.Adj (E.f (j,x)) (E.f (i,-x+a)) := by
  simpa using (h (-x+a)).symm

/-- Reflection labels, allowing collisions among doubled shifts. -/
theorem all_reflections (a b c : S)
    (E : StarEmbedding G (fun x => -x+a) (fun x => -x+b) (fun x => -x+c)) :
    ShortCycle G := by
  have e21 := E.reflection_reverse 1 2 a E.e12
  have e32 := E.reflection_reverse 2 3 c E.e23
  by_cases hab : a+a = b+b
  · exact E.first_return 2 1 3 (by decide) _ _ e21 E.e13 (by grind)
  by_cases hac : a+a = c+c
  · exact E.first_return 1 2 3 (by decide) _ _ E.e12 E.e23 (by grind)
  by_cases hbc : b+b = c+c
  · exact E.first_return 1 3 2 (by decide) _ _ E.e13 e32 (by grind)
  exact reflections a b c E (GroupReflection.short a b c hab hac hbc)

/-- No finiteness or generation assumption on the sheet group. The maps
need only have the specified forms on the embedded part of the graph. -/
theorem signed (E : StarEmbedding G p q r)
    (hp : IsSigned p) (hq : IsSigned q) (hr : IsSigned r) : ShortCycle G := by
  obtain ⟨a, ha⟩ := hp
  obtain ⟨b, hb⟩ := hq
  obtain ⟨c, hc⟩ := hr
  rcases ha with rfl | rfl <;> rcases hc with rfl | rfl
  · rcases hb with rfl | rfl
    · exact translation a b c E
    · have e32 (x : S) : G.Adj (E.f (3,x)) (E.f (2,x-c)) := by
        simpa using (E.e23 (x-c)).symm
      exact E.first_return 1 3 2 (by decide) _ _ E.e13 e32 (by abel)
  · exact E.first_return 1 2 3 (by decide) _ _ E.e12 E.e23 (by abel)
  · exact E.first_return 1 2 3 (by decide) _ _ E.e12 E.e23 (by abel)
  · rcases hb with rfl | rfl
    · exact E.first_return 1 3 2 (by decide) _ _ E.e13
        (E.reflection_reverse 2 3 c E.e23) (by abel)
    · exact all_reflections a b c E

end StarEmbedding

namespace K4Cover

variable {d : ℕ}

/-- A single coordinate system on the root fiber makes the entire
monodromy act by translations and reflections. -/
def SignedMonodromy (σ : Labels d) (A : Type*) [AddCommGroup A] : Prop :=
  ∃ e : Fin d ≃ A, ∀ g ∈ monodromyGroup σ, IsSigned (fun x => e (g (e.symm x)))

/-- Short simple cycles for signed translations on abelian sheet groups.
The proof does not assume connectedness or that the input is normalized. -/
theorem exists_short_cycle_of_signed (σ : Labels d) (A : Type*) [AddCommGroup A]
    (hσ : SignedMonodromy σ A) :
    ∃ (v : Fin 4 × Fin d) (p : (graph σ).Walk v v),
      p.IsCycle ∧ (p.length = 4 ∨ p.length = 8 ∨ p.length = 16) := by
  obtain ⟨e, he⟩ := hσ
  let f (i j : Fin 4) (x : A) := e (normalized σ i j (e.symm x))
  have hf (i j : Fin 4) (hij : i ≠ j) : IsSigned (f i j) :=
    he _ (normalized_mem_monodromy σ hij)
  let E := starEmbedding σ e.symm e.symm.injective (f 1 2) (f 1 3) (f 2 3)
    (by simp [f]) (by simp [f]) (by simp [f])
  exact E.signed (hf _ _ (by decide)) (hf _ _ (by decide)) (hf _ _ (by decide))

end K4Cover
end Erdos64
