module

public import Erdos64.TerminalCut

/-!
# Degree deficit under contraction of small vertex classes

At a vertex in a class of size n at most n−1 incidences stay inside.
If the class is nonempty and has size at most three, its external
incidences together with its original deficits therefore total at least
n(4−n) ≥ 3. Distinct external incidences at that class must lead to
distinct other classes. This covers simultaneous contraction of disjoint
triangles when the external edges satisfy the uniqueness hypothesis.
-/

@[expose] public section

namespace Erdos64

/-- A quotient by classes of size at most three cannot increase total
degree deficit provided that at most one edge joins any two classes. -/
theorem small_fiber_deficit {V W : Type} [Fintype V] [Fintype W] [DecidableEq W]
    {G : SimpleGraph V} [DecidableRel G.Adj] {π : V → W} [DecidableRel (G.map π).Adj]
    (hs : Function.Surjective π)
    (hsize : ∀ w, (Finset.univ.filter fun x => π x = w).card ≤ 3)
    (hu : ∀ x y x' y', G.Adj x y → G.Adj x' y' → π x ≠ π y →
      π x = π x' → π y = π y' → x = x' ∧ y = y') :
    degreeDeficit (G.map π) ≤ degreeDeficit G := by
  classical
  rw [degreeDeficit, degreeDeficit,
    ← Finset.sum_fiberwise Finset.univ π (fun x => 3 - G.degree x)]
  apply Finset.sum_le_sum
  intro w _
  let S := Finset.univ.filter fun x => π x = w
  let out (x : V) := (G.neighborFinset x).filter fun y => ¬ π y = w
  have hS : 0 < S.card := by
    obtain ⟨x,hx⟩ := hs w
    exact Finset.card_pos.mpr ⟨x, Finset.mem_filter.mpr ⟨Finset.mem_univ _,hx⟩⟩
  have h3 : 3 ≤ S.card * (4 - S.card) := by
    have hm : S.card ≤ 3 := hsize w
    rcases (show S.card = 1 ∨ S.card = 2 ∨ S.card = 3 by omega) with h|h|h <;> simp [h]
  have hlocal (x) (hx : x ∈ S) : 4 - S.card ≤ (out x).card + (3 - G.degree x) := by
    let I := (G.neighborFinset x).filter fun y => π y = w
    have hi : insert x I ⊆ S := by
      apply Finset.insert_subset hx
      intro y hy
      exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, (Finset.mem_filter.mp hy).2⟩
    have hxI : x ∉ I := fun h =>
      ((G.mem_neighborFinset _ _).mp (Finset.mem_filter.mp h).1).ne rfl
    have hc := Finset.card_le_card hi
    rw [Finset.card_insert_of_notMem hxI] at hc
    have he : I.card + (out x).card = G.degree x :=
      (Finset.card_filter_add_card_filter_not (s := G.neighborFinset x)
        (fun y => π y = w)).trans (G.card_neighborFinset_eq_degree x)
    omega
  have hsum := Finset.sum_le_sum hlocal
  rw [Finset.sum_const, smul_eq_mul, Finset.sum_add_distrib] at hsum
  have hinj : (∑ x ∈ S, (out x).card) ≤ (G.map π).degree w := by
    rw [← Finset.card_sigma (σ := fun _ => V), ← SimpleGraph.card_neighborFinset_eq_degree]
    apply Finset.card_le_card_of_injOn (fun e => π e.2)
    · rintro ⟨x,y⟩ he
      obtain ⟨hx,hy⟩ := Finset.mem_sigma.mp he
      obtain ⟨hxy,hn⟩ := Finset.mem_filter.mp hy
      exact ((G.map π).mem_neighborFinset _ _).mpr ((SimpleGraph.map_adj' _ _ _ _).mpr
        ⟨Ne.symm hn, x, y, (G.mem_neighborFinset _ _).mp hxy, (Finset.mem_filter.mp hx).2, rfl⟩)
    · rintro ⟨x,y⟩ he ⟨u,v⟩ he' h
      obtain ⟨hx,hy⟩ := Finset.mem_sigma.mp he
      obtain ⟨hxy,hn⟩ := Finset.mem_filter.mp hy
      obtain ⟨hu',hv⟩ := Finset.mem_sigma.mp he'
      have hxw : π x = w := (Finset.mem_filter.mp hx).2
      have huw : π u = w := (Finset.mem_filter.mp hu').2
      obtain ⟨hxu,hyv⟩ := hu x y u v ((G.mem_neighborFinset _ _).mp hxy)
        ((G.mem_neighborFinset _ _).mp (Finset.mem_filter.mp hv).1)
        (hxw ▸ Ne.symm hn) (hxw.trans huw.symm) h
      exact Sigma.ext hxu (heq_of_eq hyv)
  change 3 - (G.map π).degree w ≤ ∑ x ∈ S, (3 - G.degree x)
  omega

end Erdos64
