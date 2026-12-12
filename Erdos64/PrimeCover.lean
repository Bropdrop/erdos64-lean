module

public import Erdos64.AffineCover
public import Erdos64.SolvablePrime
public import Mathlib.Algebra.Field.ZMod
public import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected

/-!
# Monodromy orbits and prime-degree solvable covers

In star coordinates, reachability in the cover is exactly the orbit
relation of the rooted monodromy subgroup. In particular, connectedness
supplies transitivity for the solvable permutation group theorem.
-/

@[expose] public section

namespace Erdos64.K4Cover

variable {d : ℕ}

/-- Reading a cover walk from left to right gives the corresponding product
of normalized edge maps, with the last map acting on the left. -/
theorem monodromy_of_walk (σ : Labels d) {u v : Fin 4 × Fin d} (w : (graph σ).Walk u v) :
    ∃ g : monodromyGroup σ,
      g.val ((starGauge σ u.1).symm u.2) = (starGauge σ v.1).symm v.2 := by
  induction w with
  | nil => exact ⟨1, rfl⟩
  | @cons u v _ h _ ih =>
    obtain ⟨g, hg⟩ := ih
    refine ⟨g * rootedLabel σ u.1 v.1 h.1, ?_⟩
    change g.val (normalized σ u.1 v.1 ((starGauge σ u.1).symm u.2)) = _
    simp only [normalized, Equiv.trans_apply, Equiv.apply_symm_apply, h.2]
    exact hg

private theorem reachable_star (σ : Labels d) (i : Fin 4) (x : Fin d) :
    (graph σ).Reachable (0, x) (i, starGauge σ i x) := by
  by_cases hi : i = 0
  · subst i
    rw [starGauge_zero]
    exact .rfl
  · rw [starGauge_of_ne_zero σ hi]
    exact SimpleGraph.Adj.reachable ⟨Ne.symm hi, rfl⟩

/-- Every element of the generated subgroup is realized on the root fiber.
This includes the empty walk and the inverse of every realized transport. -/
theorem reachable_monodromy (σ : Labels d) {g : Equiv.Perm (Fin d)}
    (hg : g ∈ monodromyGroup σ) (x : Fin d) :
    (graph σ).Reachable (0, x) (0, g x) := by
  unfold monodromyGroup at hg
  induction hg using Subgroup.closure_induction generalizing x with
  | mem _ h =>
    obtain ⟨i, j, hij, rfl⟩ := h
    refine (reachable_star σ i x).trans (SimpleGraph.Reachable.trans ?_ (reachable_star σ j (normalized σ i j x)).symm)
    apply SimpleGraph.Adj.reachable
    exact ⟨hij, (Equiv.apply_symm_apply _ _).symm⟩
  | one => exact .rfl
  | mul g h _ _ ihg ihh => exact (ihh x).trans (ihg (h x))
  | inv g _ ih =>
    simpa only [Equiv.Perm.inv_def, Equiv.apply_symm_apply] using (ih (g⁻¹ x)).symm

theorem reachable_iff_monodromy (σ : Labels d) (u v : Fin 4 × Fin d) :
    (graph σ).Reachable u v ↔ ∃ g : monodromyGroup σ,
      g.val ((starGauge σ u.1).symm u.2) = (starGauge σ v.1).symm v.2 := by
  constructor
  · rintro ⟨w⟩
    exact monodromy_of_walk σ w
  rintro ⟨g, hg⟩
  have hs (w : Fin 4 × Fin d) :
      (graph σ).Reachable (0, (starGauge σ w.1).symm w.2) w := by
    simpa only [Equiv.apply_symm_apply, Prod.mk.eta] using
      reachable_star σ w.1 ((starGauge σ w.1).symm w.2)
  have hr := reachable_monodromy σ g.property ((starGauge σ u.1).symm u.2)
  rw [hg] at hr
  exact (hs u).symm.trans (hr.trans (hs v))

/-- Connectedness is equivalent to transitivity for a nonempty cover. -/
theorem connected_iff_transitive (hd : 0 < d) (σ : Labels d) :
    (graph σ).Connected ↔ ∀ x y : Fin d, ∃ g : monodromyGroup σ, g.val x = y := by
  constructor
  · intro hc x y
    simpa using (reachable_iff_monodromy σ (0, x) (0, y)).mp (hc _ _)
  · intro ht
    let : Nonempty (Fin 4 × Fin d) := ⟨(0, ⟨0, hd⟩)⟩
    exact ⟨fun u v => (reachable_iff_monodromy σ u v).mpr (ht _ _)⟩

/-- Connected prime-degree covers with solvable monodromy admit affine
coordinates over the prime field. -/
theorem affine_of_solvable_prime (p : ℕ) [hp : Fact p.Prime] (σ : Labels p)
    (hconn : (graph σ).Connected) [Group.IsSolvable (monodromyGroup σ)] :
    AffineMonodromy σ (ZMod p) :=
  SolvablePrime.exists_affine p (by simp) (monodromyGroup σ)
    ((connected_iff_transitive hp.out.pos σ).mp hconn)

/-- A simple short cycle in the original connected prime-degree cover
with solvable monodromy. No external finite bound is used. -/
theorem exists_short_cycle_of_solvable_prime (p : ℕ) [Fact p.Prime] (σ : Labels p)
    (hconn : (graph σ).Connected) [Group.IsSolvable (monodromyGroup σ)] :
    ∃ (v : Fin 4 × Fin p) (w : (graph σ).Walk v v),
      w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16) :=
  exists_short_cycle_of_affine σ (ZMod p) (affine_of_solvable_prime p σ hconn)

end Erdos64.K4Cover
