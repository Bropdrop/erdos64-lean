module

public import Erdos64.SignedCover

/-!
# A common involutive linear part on an abelian sheet group

The translation word of length sixteen still closes when the square of
one label commutes with a second label. Its collision conditions force
strong restrictions on affine labels with common involutive linear part.
If a label squares to a nonzero translation, apply the word from each
endpoint of that edge. If all labels square to identity, the anti-fixed
subgroup contains the required reflection cover.
-/

@[expose] public section

namespace Erdos64.StarEmbedding

variable {S V : Type*} {G : SimpleGraph V} {p q r : S → S}

/-- Swap outer colors 1 and 2, reversing the first label. -/
def swap12 (E : StarEmbedding G p q r) (s : S → S) (hs : ∀ x, p (s x) = x) :
    StarEmbedding G s r q where
  f := E.f ∘ Translation.swapColors 1 2
  inj := E.inj.comp (Translation.swapColors 1 2).injective
  star i hi x := by
    fin_cases i <;> first | exact (hi rfl).elim |
      simp [Translation.swapColors, Equiv.swap_apply_def]
      exact E.star _ (by decide) _
  e12 x := by
    simpa [Translation.swapColors, Equiv.swap_apply_def, hs] using (E.e12 (s x)).symm
  e13 x := by simpa [Translation.swapColors, Equiv.swap_apply_def] using E.e23 x
  e23 x := by simpa [Translation.swapColors, Equiv.swap_apply_def] using E.e13 x

/-- Swap outer colors 2 and 3, reversing the third label. -/
def swap23 (E : StarEmbedding G p q r) (s : S → S) (hs : ∀ x, r (s x) = x) :
    StarEmbedding G q p s where
  f := E.f ∘ Translation.swapColors 2 3
  inj := E.inj.comp (Translation.swapColors 2 3).injective
  star i hi x := by
    fin_cases i <;> first | exact (hi rfl).elim |
      simp [Translation.swapColors, Equiv.swap_apply_def]
      exact E.star _ (by decide) _
  e12 x := by simpa [Translation.swapColors, Equiv.swap_apply_def] using E.e13 x
  e13 x := by simpa [Translation.swapColors, Equiv.swap_apply_def] using E.e12 x
  e23 x := by
    simpa [Translation.swapColors, Equiv.swap_apply_def, hs] using (E.e23 (s x)).symm

set_option maxHeartbeats 2000000 in
/-- The translation word W16 only requires the last equality at y.
A coincidence p y = q y gives a shorter square. The two chains of three
sheets can intersect harmlessly at p² x = y, whose colors are disjoint. -/
theorem central_word (E : StarEmbedding G p q r)
    (hp : Function.Injective p)
    (x y : S) (hxy : q y = x) (h0 : p (p x) ≠ x) (h1 : q x ≠ x)
    (h2 : q x ≠ p (p x)) (h3 : q (p x) ≠ x) (hc : q (p (p y)) = p (p x)) :
    ShortCycle G := by
  by_cases he : p y = x
  · exact E.square 2 1 3 (by decide) x y
      (by simpa only [he] using (E.e12 y).symm) (by simpa only [hxy] using E.e13 y)
  let v : List (Fin 4 × S) :=
    [(0,x), (1,x), (2,p x), (0,p x), (1,p x), (2,p (p x)),
      (0,p (p x)), (3,p (p x)), (1,p (p y)), (0,p (p y)),
      (2,p (p y)), (1,p y), (0,p y), (2,p y), (1,y), (3,x)]
  have hv : v.Nodup := by
    simp [v, List.nodup_cons, not_or]
    grind (splits := 30) [Function.Injective]
  have C : CycleSequence G.Adj 16 := by
    refine Translation.sequenceOfFin (n := 16) (by decide) (E.f ∘ v.get)
      (E.inj.comp (List.nodup_iff_injective_get.mp hv)) ?_
    have hlast : G.Adj (E.f (1,y)) (E.f (3,x)) := by simpa only [hxy] using E.e13 y
    have hmid : G.Adj (E.f (3,p (p x))) (E.f (1,p (p y))) := by
      simpa only [hc] using (E.e13 (p (p y))).symm
    intro i
    fin_cases i <;> simp [v] <;>
      first | assumption | exact E.e12 _ | exact (E.e12 _).symm |
        exact E.star _ (by decide) _ | exact (E.star _ (by decide) _).symm
  obtain ⟨u,w,hw,hl⟩ := C.exists_isCycle
  exact ⟨u,w,hw,.inr (.inr hl)⟩

variable [AddCommGroup S] {τ : S →+ S} {a b c : S}

/-- Two outgoing labels whose doubled shifts agree force a square to lift
in at most two turns. -/
private theorem outgoing (ht : Function.Involutive τ)
    (E : StarEmbedding G (fun x => τ x + a) (fun x => τ x + b) (fun x => τ x + c))
    (hn : ¬ShortCycle G) : a+a ≠ b+b := by
  intro h
  apply hn
  have e1 : G.Adj (E.f (2,a)) (E.f (1,0)) := by simpa using (E.e12 0).symm
  have e2 : G.Adj (E.f (1,0)) (E.f (3,b)) := by simpa using E.e13 0
  by_cases hab : a = b
  · subst b
    exact E.square 2 1 3 (by decide) a 0 e1 e2
  have hu : 0 ≠ τ (b-a) := by
    intro hu
    have := congrArg τ hu
    rw [map_zero, ht] at this
    exact hab (sub_eq_zero.mp this.symm).symm
  refine E.twice 2 1 3 (by decide) a 0 b (τ (b-a)) hab hu e1 e2 ?_ ?_
  · simpa only [ht _, sub_add_cancel] using (E.e12 (τ (b-a))).symm
  · have h' : (b-a)+b = a := by grind
    simpa only [ht _, h'] using E.e13 (τ (b-a))

/-- The same obstruction for two incoming labels. -/
private theorem incoming (ht : Function.Involutive τ)
    (E : StarEmbedding G (fun x => τ x + a) (fun x => τ x + b) (fun x => τ x + c))
    (hn : ¬ShortCycle G) : b+b ≠ c+c := by
  intro h
  apply hn
  have e1 : G.Adj (E.f (1,0)) (E.f (3,b)) := by simpa using E.e13 0
  have e4 : G.Adj (E.f (3,c)) (E.f (2,0)) := by simpa using (E.e23 0).symm
  by_cases hbc : b = c
  · subst c
    exact E.square 1 3 2 (by decide) 0 b e1 e4
  have hu : 0 ≠ τ (b-c) := by
    intro hu
    have := congrArg τ hu
    rw [map_zero, ht] at this
    exact hbc (sub_eq_zero.mp this.symm)
  refine E.twice 1 3 2 (by decide) 0 b (τ (b-c)) c hu hbc e1 ?_ ?_ e4
  · simpa only [ht _, sub_add_cancel] using (E.e23 (τ (b-c))).symm
  · have h' : (b-c)+b = c := by grind
    simpa only [ht _, h'] using E.e13 (τ (b-c))

private theorem inverse_shift (ht : Function.Involutive τ) (a x : S) :
    τ (τ x + -τ a) + a = x := by
  rw [map_add, map_neg, ht, ht]
  abel

/-- The first label squares to translation by P. If the second label is
not its inverse, W16 forces the displacement of the second label into
{0,P}. For nonidentity τ this two-point set must be a subgroup. -/
private theorem dichotomy (ht : Function.Involutive τ) (hu : ∃ u, τ u ≠ u)
    (E : StarEmbedding G (fun x => τ x + a) (fun x => τ x + b) (fun x => τ x + c))
    (hn : ¬ShortCycle G) (ha : τ a + a ≠ 0) :
    (b = -τ a ∧ (τ a + a) + (τ a + a) ≠ 0) ∨
    ((τ a + a) + (τ a + a) = 0 ∧ b+b = 0) := by
  by_cases hb : b = -τ a
  · have := outgoing ht E hn
    exact Or.inl ⟨hb, by grind⟩
  have hdisp (x : S) : τ x + b = x ∨ τ x + b = x + (τ a + a) := by
    by_contra! hx
    apply hn
    refine E.central_word (fun s t h => ht.injective (add_right_cancel h))
      x (τ x + -τ b) (inverse_shift ht b x) ?_ hx.1 ?_ ?_ ?_
    · rw [map_add, ht]
      grind
    · rw [map_add, ht]
      grind
    · rw [map_add, ht]
      grind
    · simp only [map_add, map_neg, ht _]
      abel
  obtain ⟨u, hu⟩ := hu
  have h0 := hdisp 0
  rw [map_zero, zero_add, zero_add] at h0
  have h1 := hdisp u
  have h2 := hdisp (-u)
  rw [map_neg] at h2
  right
  clear hdisp
  rcases h0 with h0 | h0 <;> subst b <;> simp [hu] at h1 h2 <;> grind only

/-- If the other two labels are forced inverses on the corresponding
oriented pairs, a short lift uses only the first two powers of p. -/
private theorem cyclic_eight (ht : Function.Involutive τ)
    (E : StarEmbedding G (fun x => τ x + a) (fun x => τ x + -τ a) (fun x => τ x + a))
    (ha : τ a + a ≠ 0) : ShortCycle G := by
  have h0 : a ≠ 0 := by
    intro h
    apply ha
    simp [h]
  have h1 : τ a + a ≠ a := by
    intro h
    exact h0 (ht.injective ((add_eq_right.mp h).trans (map_zero τ).symm))
  let v : List (Fin 4 × S) :=
    [(0,0), (1,0), (2,a), (3,τ a + a), (0,τ a + a), (1,τ a + a), (3,a), (2,0)]
  have hv : v.Nodup := by
    simp [v, List.nodup_cons, h0, h1, ha, ha.symm]
  have C : CycleSequence G.Adj 8 := by
    refine Translation.sequenceOfFin (n := 8) (by decide) (E.f ∘ v.get)
      (E.inj.comp (List.nodup_iff_injective_get.mp hv)) ?_
    have e1 : G.Adj (E.f (1,0)) (E.f (2,a)) := by simpa using E.e12 0
    have e2 : G.Adj (E.f (3,a)) (E.f (2,0)) := by simpa using (E.e23 0).symm
    have e3 : G.Adj (E.f (1,τ a + a)) (E.f (3,a)) := by
      simpa only [map_add, ht _, add_neg_cancel_right] using E.e13 (τ a + a)
    intro i
    fin_cases i <;> simp [v] <;>
      first | assumption | exact E.e23 _ | exact E.star _ (by decide) _ |
        exact (E.star _ (by decide) _).symm
  obtain ⟨u,w,hw,hl⟩ := C.exists_isCycle
  exact ⟨u,w,hw,.inr (.inl hl)⟩

/-- If a label has nontrivial square, apply the dichotomy at both ends.
The two neighbors cannot both have shifts killed by doubling. -/
private theorem nonzero_square (ht : Function.Involutive τ) (hu : ∃ u, τ u ≠ u)
    (E : StarEmbedding G (fun x => τ x + a) (fun x => τ x + b) (fun x => τ x + c))
    (ha : τ a + a ≠ 0) : ShortCycle G := by
  by_contra hn
  have h := dichotomy ht hu E hn ha
  let D := E.swap12 (fun x => τ x + -τ a) (inverse_shift ht a)
  have hp : τ (-τ a) + -τ a = -(τ a + a) := by rw [map_neg, ht]; abel
  have h' := dichotomy ht hu D hn (hp.symm ▸ neg_ne_zero.mpr ha)
  rw [hp, ← neg_add, neg_ne_zero, neg_eq_zero, map_neg, ht, neg_neg] at h'
  have hi := incoming ht E hn
  obtain ⟨rfl,rfl⟩ : b = -τ a ∧ c = a := by grind only
  exact hn (cyclic_eight ht E ha)

/-- When all three labels square to the identity, their shifts lie in the
subgroup on which τ acts by negation. Restricting to that subgroup keeps
all the edges needed for the all-reflection theorem. -/
private theorem zero_squares
    (E : StarEmbedding G (fun x => τ x + a) (fun x => τ x + b) (fun x => τ x + c))
    (ha : τ a + a = 0) (hb : τ b + b = 0) (hc : τ c + c = 0) : ShortCycle G := by
  let A : AddSubgroup S := {
    carrier := {x | τ x = -x}
    zero_mem' := by simp
    add_mem' := by
      intro x y hx hy
      change τ x = -x at hx
      change τ y = -y at hy
      change τ (x+y) = -(x+y)
      rw [map_add, hx, hy]
      abel
    neg_mem' := by
      intro x hx
      change τ x = -x at hx
      change τ (-x) = -(-x)
      rw [map_neg, hx]
  }
  let a' : A := ⟨a, eq_neg_of_add_eq_zero_left ha⟩
  let b' : A := ⟨b, eq_neg_of_add_eq_zero_left hb⟩
  let c' : A := ⟨c, eq_neg_of_add_eq_zero_left hc⟩
  have ht' (x : A) : τ x.val = -x.val := x.property
  refine all_reflections a' b' c' {
    f := fun z => E.f (z.1,z.2.val)
    inj := by
      rintro ⟨i,x⟩ ⟨j,y⟩ h
      have he := E.inj h
      have hij : i = j := congrArg Prod.fst he
      have hxy : x.val = y.val := congrArg Prod.snd he
      exact Prod.ext hij (Subtype.ext hxy)
    star := fun i hi x => E.star i hi x.val
    e12 := fun x => by simpa [a', ht' x] using E.e12 x.val
    e13 := fun x => by simpa [b', ht' x] using E.e13 x.val
    e23 := fun x => by simpa [c', ht' x] using E.e23 x.val
  }

/-- The three affine maps may have any common involutive linear part.
No decomposition into eigenspaces or assumption about 2-torsion is needed. -/
theorem common_involution (τ : S →+ S) (ht : Function.Involutive τ) (a b c : S)
    (E : StarEmbedding G (fun x => τ x + a) (fun x => τ x + b) (fun x => τ x + c)) :
    ShortCycle G := by
  by_cases hu : ∃ u, τ u ≠ u
  · by_cases ha : τ a + a = 0
    · by_cases hb : τ b + b = 0
      · by_cases hc : τ c + c = 0
        · exact zero_squares E ha hb hc
        · let D := E.swap12 (fun x => τ x + -τ a) (inverse_shift ht a)
          exact nonzero_square ht hu
            (D.swap23 (fun x => τ x + -τ b) (inverse_shift ht b)) hc
      · exact nonzero_square ht hu
          (E.swap23 (fun x => τ x + -τ c) (inverse_shift ht c)) hb
    · exact nonzero_square ht hu E ha
  · push Not at hu
    exact translation a b c (by simpa only [hu] using E)

end Erdos64.StarEmbedding
