module

public import Erdos64.AbelianGauge
public import Erdos64.ReflectionCycles

/-!
# Embedding normalized transports in an arbitrary graph

Only the three forward non-star edges are needed. The four color classes
may occupy just a subgraph of the host. In particular an invariant subset
of the sheet fiber suffices.
-/

@[expose] public section

namespace Erdos64

variable {S V : Type*} {G : SimpleGraph V} {p q r : S → S}

/-- A short simple cycle in the host graph. -/
def ShortCycle (G : SimpleGraph V) : Prop :=
  ∃ (v : V) (w : G.Walk v v), w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16)

/-- An injective placement respecting the six forward edges of a normalized cover. -/
structure StarEmbedding {S V : Type*} (G : SimpleGraph V) (p q r : S → S) where
  f : Fin 4 × S → V
  inj : Function.Injective f
  star : ∀ (i : Fin 4), i ≠ 0 → ∀ x, G.Adj (f (0,x)) (f (i,x))
  e12 : ∀ x, G.Adj (f (1,x)) (f (2,p x))
  e13 : ∀ x, G.Adj (f (1,x)) (f (3,q x))
  e23 : ∀ x, G.Adj (f (2,x)) (f (3,r x))

namespace StarEmbedding

variable (E : StarEmbedding G p q r)

/-- A base square lifting once, with the endpoint sheet equal to the starting one. -/
theorem square (i j k : Fin 4) (hc : [0,i,j,k].Nodup) (x y : S)
    (hij : G.Adj (E.f (i,x)) (E.f (j,y))) (hjk : G.Adj (E.f (j,y)) (E.f (k,x))) :
    ShortCycle G := by
  let v : Fin 4 → Fin 4 × S := ![(0,x), (i,x), (j,y), (k,x)]
  simp [List.nodup_cons] at hc
  have h1 := E.star i (by tauto) x
  have h2 := (E.star k (by tauto) x).symm
  have C : CycleSequence G.Adj 4 := by
    refine Translation.sequenceOfFin (by decide) (E.f ∘ v) (E.inj.comp ?_) ?_
    · intro s t he
      have h := congrArg Prod.fst he
      fin_cases s <;> fin_cases t <;> simp [v] at h ⊢ <;> grind
    · intro s
      fin_cases s <;> simp [v] <;> assumption
  obtain ⟨w, W, hW, hl⟩ := C.exists_isCycle
  exact ⟨w, W, hW, .inl hl⟩

/-- Two turns of the square, with different sheet coordinates on both visits
to each color. The first, second and fourth colors use the same two sheets. -/
theorem twice (i j k : Fin 4) (hc : [0,i,j,k].Nodup) (x y z w : S)
    (hxz : x ≠ z) (hyw : y ≠ w)
    (h1 : G.Adj (E.f (i,x)) (E.f (j,y))) (h2 : G.Adj (E.f (j,y)) (E.f (k,z)))
    (h3 : G.Adj (E.f (i,z)) (E.f (j,w))) (h4 : G.Adj (E.f (j,w)) (E.f (k,x))) :
    ShortCycle G := by
  let v : Fin 8 → Fin 4 × S := ![(0,x), (i,x), (j,y), (k,z), (0,z), (i,z), (j,w), (k,x)]
  simp [List.nodup_cons] at hc
  have hi := E.star i (by tauto)
  have hk (u) := (E.star k (by tauto) u).symm
  have C : CycleSequence G.Adj 8 := by
    refine Translation.sequenceOfFin (by decide) (E.f ∘ v) (E.inj.comp ?_) ?_
    · intro s t h
      fin_cases s <;> fin_cases t <;> simp [v] at h ⊢ <;> grind
    · intro s
      fin_cases s <;> simp [v] <;> first | assumption | apply hi | apply hk
  obtain ⟨a, W, hW, hl⟩ := C.exists_isCycle
  exact ⟨a, W, hW, .inr (.inl hl)⟩

/-- It suffices to check the increasing color pairs. Symmetry supplies the others. -/
theorem transfer {H : SimpleGraph (Fin 4 × S)}
    (hc : ∀ v w, H.Adj v w → v.1 ≠ w.1)
    (he : ∀ (i j : Fin 4) (x y : S), i < j → H.Adj (i,x) (j,y) →
      G.Adj (E.f (i,x)) (E.f (j,y))) (h : ShortCycle H) : ShortCycle G := by
  have hm : ∀ u v, H.Adj u v → G.Adj (E.f u) (E.f v) := by
    rintro ⟨i,x⟩ ⟨j,y⟩ ha
    rcases lt_or_gt_of_ne (hc _ _ ha) with hij | hji
    · exact he i j x y hij ha
    · exact (he j i y x hji ha.symm).symm
  obtain ⟨v, W, hW, hl⟩ := h
  obtain ⟨u, P, hP, hp⟩ := ((CycleSequence.ofWalk W hW).mapInjective E.f E.inj hm).exists_isCycle
  exact ⟨u, P, hP, hp.symm ▸ hl⟩

theorem translation [AddCommGroup S] (a b c : S)
    (T : StarEmbedding G (fun x => x + a) (fun x => x + b) (fun x => x + c)) :
    ShortCycle G := by
  refine T.transfer (H := Translation.graph a b c) (fun _ _ h => h.1) ?_
    (Translation.exists_short_cycle a b c)
  intro i j x y hij he
  fin_cases i <;> fin_cases j <;> simp [Translation.voltage] at hij he
  all_goals subst y
  all_goals first | exact T.star _ (by decide) x | exact T.e12 x | exact T.e13 x | exact T.e23 x

/-- The same placement for the three symmetric reflection labels. -/
theorem reflections [AddCommGroup S] (a b c : S)
    (T : StarEmbedding G (fun x => -x + a) (fun x => -x + b) (fun x => -x + c))
    (h : ∃ n, (n = 8 ∨ n = 16) ∧ Nonempty (CycleSequence (Reflection.graph a b c).Adj n)) :
    ShortCycle G := by
  obtain ⟨n, hn, ⟨C⟩⟩ := h
  obtain ⟨v, w, hw, hl⟩ := C.exists_isCycle
  refine T.transfer (H := Reflection.graph a b c) (fun _ _ h => h.1) ?_
    ⟨v, w, hw, Or.inr (hl.symm ▸ hn)⟩
  intro i j x y hij he
  fin_cases i <;> fin_cases j <;> simp [Reflection.shift] at hij he
  all_goals subst y
  all_goals first | exact T.star _ (by decide) x | exact T.e12 x | exact T.e13 x | exact T.e23 x

end StarEmbedding

namespace K4Cover

/-- The map back to the original graph applies the star transport *after*
the embedding of a field or other invariant sheet set in the root fiber. -/
def starEmbedding {d : ℕ} (σ : Labels d) (s : S → Fin d) (hs : Function.Injective s)
    (p q r : S → S)
    (hp : ∀ x, normalized σ 1 2 (s x) = s (p x))
    (hq : ∀ x, normalized σ 1 3 (s x) = s (q x))
    (hr : ∀ x, normalized σ 2 3 (s x) = s (r x)) :
    StarEmbedding (graph σ) p q r where
  f v := (v.1, starGauge σ v.1 (s v.2))
  inj := by
    rintro ⟨i,x⟩ ⟨j,y⟩ h
    have hij : i = j := congrArg Prod.fst h
    subst j
    exact congrArg (Prod.mk i) (hs ((starGauge σ i).injective (congrArg Prod.snd h)))
  star i hi x := ⟨hi.symm, by simp [hi]⟩
  e12 x := ⟨by simp, by rw [← hp]; simp [normalized]⟩
  e13 x := ⟨by simp, by rw [← hq]; simp [normalized]⟩
  e23 x := ⟨by simp, by rw [← hr]; simp [normalized]⟩

end K4Cover
end Erdos64
