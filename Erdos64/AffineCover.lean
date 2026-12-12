module

public import Erdos64.StarEmbedding

/-!
# Affine monodromy, in arbitrary characteristic

The square transports are computed in travel order. We prove the result
even for an affine set of sheets embedded in the root fiber. A single
coordinate equivalence for the monodromy gives the stated cover theorem.
-/

@[expose] public section

namespace Erdos64

namespace StarEmbedding

variable {F V : Type*} [Field F] {G : SimpleGraph V}

private theorem fixed (D e : F) (h : D ≠ 1) : ∃ x, D*x + e = x := by
  refine ⟨e / (1-D), ?_⟩
  have hd := sub_ne_zero.mpr h.symm
  field_simp
  ring

/-- If there is no short cycle, the square multipliers in order
01230, 01320, 02130 are all one. Reverse edges are used via symmetry. -/
theorem square_multipliers (A B C a b c : F) (hA : A ≠ 0) (hC : C ≠ 0)
    (T : StarEmbedding G (fun x => A*x+a) (fun x => B*x+b) (fun x => C*x+c))
    (hn : ¬ ShortCycle G) : C*A = 1 ∧ B/C = 1 ∧ B/A = 1 := by
  refine ⟨?_, ?_, ?_⟩
  · by_contra hd
    obtain ⟨x, hx⟩ := fixed _ (C*a+c) hd
    have e : C*(A*x+a)+c = x := by linear_combination hx
    have h := T.e23 (A*x+a)
    rw [e] at h
    exact hn (T.square 1 2 3 (by decide) x _ (T.e12 x) h)
  · by_contra hd
    obtain ⟨x, hx⟩ := fixed _ ((b-c)/C) hd
    have e : C*x+c = B*x+b := by
      field_simp at hx
      linear_combination -hx
    have h := T.e23 x
    rw [e] at h
    exact hn (T.square 1 3 2 (by decide) x _ (T.e13 x) h.symm)
  · by_contra hd
    obtain ⟨y, hy⟩ := fixed _ (b-B*a/A) hd
    let x := (y-a)/A
    have ep : A*x+a = y := by simp [x, mul_div_cancel₀ _ hA]
    have eq : B*x+b = y := by
      rw [← hy] -- only the right side contains y syntactically
      dsimp [x]
      ring
    have h := T.e12 x
    have k := T.e13 x
    rw [ep] at h
    rw [eq] at k
    exact hn (T.square 2 1 3 (by decide) y x h.symm k)

/-- In characteristic two the first square already closes in at most two
turns. The intermediate sheets differ by the same nonzero translation. -/
private theorem charTwo (a b c : F) (h2 : (2 : F) = 0)
    (T : StarEmbedding G (fun x => x+a) (fun x => x+b) (fun x => x+c)) :
    ShortCycle G := by
  let z := (0:F) + a + c
  by_cases hz : (0:F) = z
  · have h := T.e23 (0+a)
    change G.Adj _ (T.f (3,z)) at h
    rw [← hz] at h
    exact T.square 1 2 3 (by decide) 0 _ (T.e12 0) h
  · have he : z+a+c = 0 := by
      dsimp [z]
      linear_combination (a+c)*h2
    have h := T.e23 (z+a)
    rw [he] at h
    exact T.twice 1 2 3 (by decide) 0 _ z _ hz (fun e => hz (add_right_cancel e))
      (T.e12 0) (T.e23 (0+a)) (T.e12 z) h

/-- No cardinality restriction is needed for the underlying affine graph. -/
theorem affine (A B C a b c : F) (hA : A ≠ 0) (hC : C ≠ 0)
    (T : StarEmbedding G (fun x => A*x+a) (fun x => B*x+b) (fun x => C*x+c)) :
    ShortCycle G := by
  by_contra hn
  obtain ⟨hm, hBC, hBA⟩ := T.square_multipliers A B C a b c hA hC hn
  have hb := (div_eq_one_iff_eq hA).mp hBA
  have hc := (div_eq_one_iff_eq hC).mp hBC
  subst B
  subst C
  have hm' : A = 1 ∨ A = -1 := by
    apply eq_or_eq_neg_of_sq_eq_sq
    simpa [sq] using hm
  rcases hm' with hm' | hm'
  · subst A
    simp only [one_mul] at T
    by_cases h2 : (2 : F) = 0
    · exact hn (T.charTwo a b c h2)
    exact hn (T.translation a b c)
  subst A
  by_cases h2 : (2 : F) = 0
  · have he : (-1 : F) = 1 := by linear_combination -h2
    simp only [he, one_mul] at T
    exact hn (T.charTwo a b c h2)
  simp only [neg_one_mul] at T
  have hab : a ≠ b := by
    rintro rfl
    exact hn (T.square 2 1 3 (by decide) _ 0 (T.e12 0).symm (T.e13 0))
  have hac : a ≠ c := by
    rintro rfl
    have h := T.e23 (-0+a)
    rw [show -(-0+a)+a = 0 by abel] at h
    exact hn (T.square 1 2 3 (by decide) 0 _ (T.e12 0) h)
  have hbc : b ≠ c := by
    rintro rfl
    exact hn (T.square 1 3 2 (by decide) 0 _ (T.e13 0) (T.e23 0).symm)
  exact hn (T.reflections a b c (Reflection.short a b c h2 hab hac hbc))

end StarEmbedding

namespace K4Cover

/-- A common affine coordinate system for the generated subgroup. The
equivalence enforces the exact sheet count, without requiring transitivity. -/
def AffineMonodromy {d : ℕ} (σ : Labels d) (F : Type*) [Field F] : Prop :=
  ∃ e : Fin d ≃ F, ∀ g ∈ monodromyGroup σ, ∃ A b : F, A ≠ 0 ∧ ∀ x, e (g x) = A * e x + b

/-- It suffices that just one invariant set of sheets, in one common
coordinate system, has affine action. The other sheets are unrestricted. -/
theorem exists_short_cycle_of_affine_subset {d : ℕ} (σ : Labels d) (F : Type*) [Field F]
    (s : F → Fin d) (hs : Function.Injective s)
    (h : ∀ g ∈ monodromyGroup σ, ∃ A b : F, A ≠ 0 ∧ ∀ x, g (s x) = s (A*x+b)) :
    ShortCycle (graph σ) := by
  obtain ⟨A, a, hA, hp⟩ := h _ (normalized_mem_monodromy σ (show 1 ≠ 2 by decide))
  obtain ⟨B, b, _, hq⟩ := h _ (normalized_mem_monodromy σ (show 1 ≠ 3 by decide))
  obtain ⟨C, c, hC, hr⟩ := h _ (normalized_mem_monodromy σ (show 2 ≠ 3 by decide))
  exact StarEmbedding.affine A B C a b c hA hC
    (starEmbedding σ s hs _ _ _ hp hq hr)

/-- Every affine cover over any finite field contains a genuine simple
cycle of length 4, 8 or 16 in the original graph. -/
theorem exists_short_cycle_of_affine {d : ℕ} (σ : Labels d) (F : Type*) [Field F] [Finite F]
    (hσ : AffineMonodromy σ F) :
    ∃ (v : Fin 4 × Fin d) (p : (graph σ).Walk v v),
      p.IsCycle ∧ (p.length = 4 ∨ p.length = 8 ∨ p.length = 16) := by
  obtain ⟨e, he⟩ := hσ
  apply exists_short_cycle_of_affine_subset σ F e.symm e.symm.injective
  intro g hg
  obtain ⟨A, b, ha, h⟩ := he g hg
  refine ⟨A, b, ha, fun x => e.injective ?_⟩
  simp only [h, Equiv.apply_symm_apply]

end K4Cover
end Erdos64
