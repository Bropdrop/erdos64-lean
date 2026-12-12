module

public import Erdos64.CommonInvolution

/-!
# One nontrivial central square suffices

If a single chord p squares to a nonidentity permutation commuting with both
neighbors, the absence of short cycles would force the neighbors to act by
powers of p on a moving orbit. Translation coordinates there give a contradiction.
-/

@[expose] public section

namespace Erdos64.StarEmbedding

variable {S V : Type*} {G : SimpleGraph V} {p q r : Equiv.Perm S}
    (T : StarEmbedding G p q r) (hn : ¬ ShortCycle G)
    (hc : ∀ x, q (p (p x)) = p (p (q x)))

include T hn hc in
private theorem options (x : S) (hx : p (p x) ≠ x) :
    q x = x ∨ q x = p (p x) ∨ q (p x) = x := by
  by_contra! h
  exact hn (T.central_word p.injective x (q.symm x) (q.apply_symm_apply x)
    hx h.1 h.2.1 h.2.2 (by rw [hc, q.apply_symm_apply]))

include T hn hc in
private theorem fixed_step (x : S) (hx : p (p x) ≠ x) (h : q x = x) :
    q (p x) = p x := by
  have hne : p x ≠ x := by intro e; exact hx (by rw [e,e])
  rcases T.options hn hc (p x) (p.injective.ne hx) with e | e | e
  · exact e
  · have he : q (p.symm x) = p x := by
      apply p.injective
      apply p.injective
      rw [← hc, p.apply_symm_apply, e]
    apply False.elim ∘ hn
    refine T.twice 2 1 3 (by decide) (p x) x x (p.symm x) hne
      (fun eq => hne (by rw [eq, p.apply_symm_apply, ← eq])) (T.e12 x).symm ?_ ?_ ?_
    · simpa only [h] using T.e13 x
    · simpa only [p.apply_symm_apply] using (T.e12 (p.symm x)).symm
    · simpa only [he] using T.e13 (p.symm x)
  · rw [hc,h] at e
    exact False.elim (hne (p.injective e))

include T hn hc in
private theorem moving_step (x : S) (hx : p (p x) ≠ x) :
    q (p x) = p (q x) := by
  by_cases h : q x = x
  · rw [h]
    exact T.fixed_step hn hc x hx h
  have hu : q (p x) ≠ p x := by
    intro e
    have hf := T.fixed_step hn hc _ (p.injective.ne hx) e
    rw [hc] at hf
    exact h (p.injective (p.injective hf))
  by_cases k : q x = p (p x)
  · rw [k]
    rcases T.options hn hc _ (p.injective.ne hx) with e | e | e
    · exact (hu e).elim
    · exact e
    · have he := e
      rw [hc,k] at he
      calc
        q (p x) = q (p (p (p (p x)))) := congrArg q he.symm
        _ = p (p (p x)) := by rw [hc,e]
  have hy := (T.options hn hc x hx).resolve_left h |>.resolve_left k
  have hm : p (p (p.symm x)) ≠ p.symm x := by
    intro e
    have := congrArg p e
    rw [p.apply_symm_apply] at this
    exact hx this
  have hor := T.options hn hc (p.symm x) hm
  have hz := hc (p.symm x)
  rw [p.apply_symm_apply, hy] at hz
  rw [p.apply_symm_apply] at hor
  rcases hor with e | e | e
  · rw [e, p.apply_symm_apply] at hz
    exact (hx (by rw [← hz, ← hz])).elim
  · rw [e] at hz
    exact (k (by rw [hz, hc, hy, ← hz])).elim
  · rw [e, p.apply_symm_apply, hy]

include T hn hc in
/-- A moving p-orbit is preserved and the second label agrees there
with a single power of p. -/
private theorem on_orbit (x : S) (hx : p (p x) ≠ x) :
    ∃ u ∈ Subgroup.zpowers p, ∀ g ∈ Subgroup.zpowers p, q (g x) = u (g x) := by
  have he : ∃ u ∈ Subgroup.zpowers p, q x = u x := by
    have hp := Subgroup.mem_zpowers p
    rcases T.options hn hc x hx with h | h | h
    · exact ⟨1, Subgroup.one_mem _, h⟩
    · exact ⟨p*p, Subgroup.mul_mem _ hp hp, h⟩
    · rw [T.moving_step hn hc x hx] at h
      exact ⟨p⁻¹, Subgroup.inv_mem _ hp, (p.symm_apply_eq.mpr h.symm).symm⟩
  obtain ⟨u, hu, he⟩ := he
  have comm {g h : Equiv.Perm S} (hg : g ∈ Subgroup.zpowers p)
      (hh : h ∈ Subgroup.zpowers p) : g*h = h*g :=
    congrArg Subtype.val (mul_comm' (⟨g,hg⟩ : Subgroup.zpowers p) ⟨h,hh⟩)
  have moves {g : Equiv.Perm S} (hg : g ∈ Subgroup.zpowers p)
      (y : S) (hy : p (p y) ≠ y) : p (p (g y)) ≠ g y := by
    have e := comm (Subgroup.mul_mem _ (Subgroup.mem_zpowers p) (Subgroup.mem_zpowers p)) hg
    change ((p*p)*g) y ≠ _
    rw [e]
    exact g.injective.ne hy
  have aux (g : Equiv.Perm S) (hg : g ∈ Subgroup.zpowers p)
      (y : S) (hy : p (p y) ≠ y) : q (g y) = g (q y) := by
    rw [Subgroup.zpowers_eq_closure] at hg
    induction hg using Subgroup.closure_induction generalizing y with
    | mem g hg =>
      obtain rfl : g = p := hg
      exact T.moving_step hn hc _ hy
    | one => rfl
    | mul g h _ hh ig ih =>
      rw [← Subgroup.zpowers_eq_closure] at hh
      rw [Equiv.Perm.mul_apply, Equiv.Perm.mul_apply, ig _ (moves hh y hy), ih _ hy]
    | inv g hg ig =>
      rw [← Subgroup.zpowers_eq_closure] at hg
      have e := ig _ (moves (Subgroup.inv_mem _ hg) y hy)
      simp only [Equiv.Perm.inv_def, Equiv.apply_symm_apply] at e
      exact (g.symm_apply_eq.mpr e).symm
  refine ⟨u, hu, fun g hg => ?_⟩
  rw [aux g hg x hx, he, ← Equiv.Perm.mul_apply, comm hg hu, Equiv.Perm.mul_apply]

/-- The square of a single normalized label is nontrivial and central.
No transitivity, commutativity of the whole action, or finiteness is needed. -/
theorem central_square (T : StarEmbedding G p q r)
    (x : S) (hx : p (p x) ≠ x)
    (hq : ∀ y, q (p (p y)) = p (p (q y)))
    (hr : ∀ y, r (p (p y)) = p (p (r y))) : ShortCycle G := by
  by_contra hn
  obtain ⟨u,hu,h₁⟩ := T.on_orbit hn hq x hx
  have hi (y : S) : r (p.symm (p.symm y)) = p.symm (p.symm (r y)) := by
    apply p.injective
    apply p.injective
    rw [← hr, p.apply_symm_apply, p.apply_symm_apply, p.apply_symm_apply, p.apply_symm_apply]
  have hxi : p.symm (p.symm x) ≠ x := by
    intro h
    exact hx (by rw [← h, p.apply_symm_apply, p.apply_symm_apply, h])
  have h₂ := on_orbit (p := p⁻¹) (q := r) (r := q)
    (T.swap12 p.symm p.apply_symm_apply) hn hi x hxi
  rw [Subgroup.zpowers_inv] at h₂
  obtain ⟨v,hv,h₂⟩ := h₂
  let H := Subgroup.zpowers p
  let : CommGroup H := { (inferInstance : Group H) with mul_comm := mul_comm' }
  let A := AbelianAction.OrbitGroup (G := H) x
  let e : A → S := AbelianAction.eval x
  let shift (g : H) : A := Additive.ofMul (QuotientGroup.mk g)
  have he (g : H) (s : A) : e (s + shift g) = g.val (e s) :=
    AbelianAction.eval_add x s g
  have hor (s : A) : q (e s) = u (e s) ∧ r (e s) = v (e s) := by
    unfold e AbelianAction.eval
    induction s.toMul using Quotient.inductionOn' with
    | h g => exact ⟨h₁ g.val g.property, h₂ g.val g.property⟩
  let a : H := ⟨p, Subgroup.mem_zpowers p⟩
  let b : H := ⟨u, hu⟩
  let c : H := ⟨v, hv⟩
  apply hn
  refine translation (shift a) (shift b) (shift c) {
    f := T.f ∘ Prod.map id e
    inj := T.inj.comp (Function.injective_id.prodMap (AbelianAction.eval_injective x))
    star := fun i hi s => T.star i hi (e s)
    e12 := fun s => ?_
    e13 := fun s => ?_
    e23 := fun s => ?_
  }
  · change G.Adj (T.f (1,e s)) (T.f (2,e (s + shift a)))
    rw [he]
    exact T.e12 (e s)
  · change G.Adj (T.f (1,e s)) (T.f (3,e (s + shift b)))
    rw [he]
    simpa only [(hor s).1] using T.e13 (e s)
  · change G.Adj (T.f (2,e s)) (T.f (3,e (s + shift c)))
    rw [he]
    simpa only [(hor s).2] using T.e23 (e s)

end Erdos64.StarEmbedding

namespace Erdos64.K4Cover

/-- The nontrivial square of the normalized 12 transport commutes with
both neighbors. This criterion does not constrain their mutual commutator. -/
theorem exists_short_cycle_of_central_square {d : ℕ} (σ : Labels d)
    (x : Fin d) (hx : normalized σ 1 2 (normalized σ 1 2 x) ≠ x)
    (hq : Commute (normalized σ 1 3) (normalized σ 1 2 ^ 2))
    (hr : Commute (normalized σ 2 3) (normalized σ 1 2 ^ 2)) :
    ∃ (v : Fin 4 × Fin d) (w : (graph σ).Walk v v),
      w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16) := by
  rw [pow_two] at hq hr
  exact StarEmbedding.central_square (p := normalized σ 1 2) (q := normalized σ 1 3)
    (r := normalized σ 2 3)
    (starEmbedding σ id Function.injective_id _ _ _ (fun _ => rfl) (fun _ => rfl) (fun _ => rfl))
    x hx (fun y => congrArg (fun g : Equiv.Perm (Fin d) => g y) hq.eq)
    (fun y => congrArg (fun g : Equiv.Perm (Fin d) => g y) hr.eq)

end Erdos64.K4Cover
