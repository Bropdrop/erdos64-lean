module

public import Erdos64.AbelianGauge
public import Erdos64.Translation

/-!
# Short simple cycles in all finite abelian-monodromy covers of K₄

The theorem starts with arbitrary edge permutations.  Its only algebraic
hypothesis is commutativity of the actual rooted monodromy subgroup.  Star
normalization and the quotient by a sheet stabilizer are performed in the
proof, and the resulting translation graph embeds into the original graph.
The final conclusion uses Mathlib's genuine `SimpleGraph.Walk.IsCycle`.
-/

@[expose] public section

namespace Erdos64.K4Cover

/-- Every positive-sheet finite `K₄` cover with abelian monodromy has an
actual simple cycle of length four, eight, or sixteen.  Neither connectedness
nor a faithful action on every sheet orbit is assumed. -/
theorem exists_short_cycle_of_abelian {d : ℕ} (hd : 0 < d) (σ : Labels d)
    (hσ : AbelianMonodromy σ) :
    ∃ (v : Fin 4 × Fin d) (p : (graph σ).Walk v v),
      p.IsCycle ∧ (p.length = 4 ∨ p.length = 8 ∨ p.length = 16) := by
  classical
  let : CommGroup (monodromyGroup σ) := monodromyCommGroup σ hσ
  let s : Fin d := ⟨0, hd⟩
  let A := AbelianAction.OrbitGroup (G := monodromyGroup σ) s
  let toA (g : monodromyGroup σ) : A :=
    Additive.ofMul (QuotientGroup.mk g)
  let e : A → Fin d := AbelianAction.eval s
  have he_inj : Function.Injective e := AbelianAction.eval_injective s
  have he_add (x : A) (g : monodromyGroup σ) :
      e (x + toA g) = (g : Equiv.Perm (Fin d)) (e x) :=
    AbelianAction.eval_add s x g
  have htoA_one : toA 1 = 0 := rfl
  have htoA_inv (g : monodromyGroup σ) : toA (g⁻¹) = -toA g := rfl
  let a : A := toA (rootedLabel σ 1 2 (by decide))
  let b : A := toA (rootedLabel σ 1 3 (by decide))
  let c : A := toA (rootedLabel σ 2 3 (by decide))
  have hvoltage (i j : Fin 4) (hij : i ≠ j) :
      Translation.voltage a b c i j = toA (rootedLabel σ i j hij) := by
    fin_cases i <;> fin_cases j
    all_goals try exact False.elim (hij rfl)
    all_goals simp [Translation.voltage, a, b, c, htoA_one, htoA_inv,
      rootedLabel_reverse σ 1 2 (by decide),
      rootedLabel_reverse σ 1 3 (by decide),
      rootedLabel_reverse σ 2 3 (by decide)]
  let f : Fin 4 × A → Fin 4 × Fin d :=
    fun x => (x.1, starGauge σ x.1 (e x.2))
  have hf : Function.Injective f := by
    rintro ⟨i, x⟩ ⟨j, y⟩ h
    have hij : i = j := congrArg Prod.fst h
    subst j
    have hxy : x = y := he_inj ((starGauge σ i).injective (congrArg Prod.snd h))
    exact congrArg (Prod.mk i) hxy
  have hf_adj (x y : Fin 4 × A) (h : (Translation.graph a b c).Adj x y) :
      (graph σ).Adj (f x) (f y) := by
    rcases x with ⟨i, x⟩
    rcases y with ⟨j, y⟩
    change i ≠ j ∧ σ.perm i j (starGauge σ i (e x)) =
      starGauge σ j (e y)
    refine ⟨h.1, ?_⟩
    have hy : y = x + Translation.voltage a b c i j := h.2
    rw [hy, hvoltage i j h.1, he_add]
    simp [rootedLabel, normalized, Equiv.trans_apply]
  obtain ⟨v, p, hp, hlength⟩ := Translation.exists_short_cycle a b c
  let C := CycleSequence.ofWalk p hp
  let D : CycleSequence (graph σ).Adj p.length := {
    length_ge := C.length_ge
    vertex := fun i => f (C.vertex i)
    vertex_injective := fun hi hj hij => C.vertex_injective hi hj (hf hij)
    adjacent := fun i hi => hf_adj _ _ (C.adjacent i hi)
  }
  obtain ⟨w, q, hq, hq_length⟩ := D.exists_isCycle
  refine ⟨w, q, hq, ?_⟩
  rw [hq_length]
  exact hlength

/-- The corresponding Erdős–Gyárfás conclusion for abelian-monodromy
`K₄` covers.  No external finite-order bound is a hypothesis. -/
theorem hasDyadicCycle_of_abelian {d : ℕ} (hd : 0 < d) (σ : Labels d)
    (hσ : AbelianMonodromy σ) : HasDyadicCycle (graph σ) := by
  obtain ⟨v, p, hp, hlen⟩ := exists_short_cycle_of_abelian hd σ hσ
  rcases hlen with h4 | h8 | h16
  · exact ⟨2, v, p, by decide, hp, by simpa using h4⟩
  · exact ⟨3, v, p, by decide, hp, by simpa using h8⟩
  · exact ⟨4, v, p, by decide, hp, by simpa using h16⟩

end Erdos64.K4Cover
