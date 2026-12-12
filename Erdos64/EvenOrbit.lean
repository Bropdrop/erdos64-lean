module

public import Erdos64.EvenCover

/-!
# Restriction to a single monodromy orbit

The product of two restricted generators is the restriction of the corresponding
product on the full fiber. Thus commutativity of the even products descends
to a transitive action on any chosen orbit, even if the restriction has a kernel.
-/

@[expose] public section

namespace Erdos64.EvenAction

universe u

variable {S : Type u} {V : Type*} {G : SimpleGraph V}
    {P : Set (Equiv.Perm S)} {p q r : Equiv.Perm S}

/-- One orbit suffices. The ambient cover need not be connected. -/
theorem short_orbit (hi : ∀ p ∈ P, p⁻¹ ∈ P)
    (hc : ∀ g h : pairs P, g*h = h*g)
    (hp : p ∈ P) (hq : q ∈ P) (hr : r ∈ P)
    (z : S) (T : StarEmbedding G p q r) : ShortCycle G := by
  let H := Subgroup.closure P
  let O := MulAction.orbit H z
  let f := MulAction.toPermHom H O
  let Q : Set (Equiv.Perm O) := {s | ∃ g : H, g.val ∈ P ∧ s = f g}
  have hi' : ∀ s ∈ Q, s⁻¹ ∈ Q := by
    rintro _ ⟨g,hg,rfl⟩
    exact ⟨g⁻¹, hi _ hg, (map_inv f g).symm⟩
  have hle : pairs Q ≤ ((pairs P).subgroupOf H).map f := by
    rw [pairs, Subgroup.closure_le]
    rintro _ ⟨_, ⟨g,hg,rfl⟩, _, ⟨h,hh,rfl⟩, rfl⟩
    exact ⟨g*h, pair hg hh, map_mul f g h⟩
  have hc' (g h : pairs Q) : g*h = h*g := by
    apply Subtype.ext
    change g.val * h.val = h.val * g.val
    obtain ⟨a,ha,hg⟩ := hle g.property
    obtain ⟨b,hb,hh⟩ := hle h.property
    have commute := congrArg Subtype.val (hc ⟨a.val, ha⟩ ⟨b.val, hb⟩)
    have hab : a*b = b*a := Subtype.ext commute
    rw [← hg, ← hh, ← map_mul, ← map_mul, hab]
  have hgen (g : Equiv.Perm S) (hg : g ∈ Subgroup.closure P) :
      f ⟨g,hg⟩ ∈ Subgroup.closure Q := by
    induction hg using Subgroup.closure_induction with
    | mem g hg => exact Subgroup.subset_closure ⟨_,hg,rfl⟩
    | one =>
      change f 1 ∈ _
      rw [map_one]
      exact Subgroup.one_mem _
    | mul g k hg hk ig ik =>
      change f (⟨g,hg⟩ * ⟨k,hk⟩) ∈ _
      rw [map_mul]
      exact Subgroup.mul_mem _ ig ik
    | inv g hg ig =>
      change f (⟨g,hg⟩⁻¹) ∈ _
      rw [map_inv]
      exact Subgroup.inv_mem _ ig
  have ht' (x y : O) : ∃ g ∈ Subgroup.closure Q, g x = y := by
    have h : y.val ∈ MulAction.orbit H x.val :=
      MulAction.mem_orbit_trans y.property (MulAction.mem_orbit_symm.mp x.property)
    obtain ⟨g,hg⟩ := MulAction.mem_orbit_iff.mp h
    exact ⟨f g, hgen g.val g.property, Subtype.ext hg⟩
  have hmem (g : Equiv.Perm S) (hg : g ∈ P) :
      f ⟨g, Subgroup.subset_closure hg⟩ ∈ Q := ⟨_, hg, rfl⟩
  refine short hi' hc' ht' (hmem _ hp) (hmem _ hq) (hmem _ hr)
    ⟨z, MulAction.mem_orbit_self z⟩ {
      f := T.f ∘ Prod.map id Subtype.val
      inj := T.inj.comp (Function.injective_id.prodMap Subtype.val_injective)
      star := fun i hi x => T.star i hi x.val
      e12 := fun x => T.e12 x.val
      e13 := fun x => T.e13 x.val
      e23 := fun x => T.e23 x.val
    }

end Erdos64.EvenAction

namespace Erdos64.K4Cover

/-- A single chosen sheet and its orbit supply a short cycle in the original
cover. Only even products of the normalized non-star maps must commute. -/
theorem exists_short_cycle_of_even {d : ℕ} (hd : 0 < d) (σ : Labels d)
    (hc : EvenMonodromy σ) :
    ∃ (v : Fin 4 × Fin d) (w : (graph σ).Walk v v),
      w.IsCycle ∧ (w.length = 4 ∨ w.length = 8 ∨ w.length = 16) := by
  have hn (i j : Fin 4) (hi : i ≠ 0) (hj : j ≠ 0) (hij : i ≠ j) :
      normalized σ i j ∈ nonStar σ := ⟨i,j,hi,hj,hij,rfl⟩
  exact EvenAction.short_orbit (nonStar_inv σ) hc
    (hn 1 2 (by decide) (by decide) (by decide))
    (hn 1 3 (by decide) (by decide) (by decide))
    (hn 2 3 (by decide) (by decide) (by decide)) ⟨0,hd⟩
    (starEmbedding σ id Function.injective_id _ _ _ (fun _ => rfl) (fun _ => rfl) (fun _ => rfl))

end Erdos64.K4Cover
