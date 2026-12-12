module

public import Erdos64.CutPacking
public import Mathlib.Combinatorics.Hall.Finite

@[expose] public section

/-!
# Simultaneous selection by layers

If every nonempty subset of d switches is blocked by some positive-target
linear equation, then d *different* blocking rows can be assigned to the
d different sizes. The rows may satisfy further conditions depending on
the subset. Fill each omitted layer by a single dummy equation and apply
the Boolean hyperplane bound to obtain Hall's condition.
-/

namespace Erdos64

variable {ι : Type}

abbrev BlockingRow (ι : Type) := ℕ × (ι → ℕ)

def BlockingRow.hits (r : BlockingRow ι) (s : Finset ι) : Prop :=
  0 < r.1 ∧ ∑ i ∈ s, r.2 i = r.1

/-- Even if the listed rows only hit the subsets of sizes in J, their
number is at least the number of those sizes. Layer j means size j+1. -/
theorem layer_bound (u : Finset ι) (J : Finset (Fin u.card))
    (rows : Finset (BlockingRow ι))
    (h : ∀ s ⊆ u, ∀ j ∈ J, s.card = j.val + 1 → ∃ r ∈ rows, r.hits s) :
    J.card ≤ rows.card := by
  classical
  let rest := Finset.univ \ J
  let dummy (j : Fin u.card) : BlockingRow ι := (j.val + 1, fun _ => 1)
  have hcov : u.card ≤ (rows ∪ rest.image dummy).card := by
    apply weighted_cover_card
    intro s hs hne
    have hpos := Finset.card_pos.mpr hne
    have hle := Finset.card_le_card hs
    let j : Fin u.card := ⟨s.card - 1, by omega⟩
    have he : s.card = j.val + 1 := by simp only [j]; omega
    by_cases hj : j ∈ J
    · obtain ⟨⟨g,w⟩, hr, hg, hw⟩ := h s hs j hj he
      exact ⟨g, w, Finset.mem_union_left _ hr, hg, hw⟩
    · have hr : j ∈ rest := Finset.mem_sdiff.mpr ⟨Finset.mem_univ _, hj⟩
      refine ⟨j.val + 1, fun _ => 1, Finset.mem_union_right _
        (Finset.mem_image_of_mem dummy hr), Nat.succ_pos _, ?_⟩
      simpa using he
  have hle := Finset.card_union_le rows (rest.image dummy)
  have him : (rest.image dummy).card ≤ rest.card := Finset.card_image_le
  have hsum : rest.card + J.card = u.card := by
    rw [show rest = _ from rfl, Finset.card_sdiff_add_card_eq_card (Finset.subset_univ J),
      Finset.card_univ, Fintype.card_fin]
  omega

/-- The shortage of rows on even one subfamily of sizes gives a *single*
subset evading all the listed rows, of one of the prescribed sizes. -/
theorem layer_escape (u : Finset ι) (J : Finset (Fin u.card))
    (rows : Finset (BlockingRow ι)) (h : rows.card < J.card) :
    ∃ s ⊆ u, ∃ j ∈ J, s.card = j.val + 1 ∧ ∀ r ∈ rows, ¬ r.hits s := by
  by_contra! hn
  exact h.not_ge (layer_bound u J rows hn)

/-- Select a distinct row for every layer. The extra predicate P can
require that the witness cycle have no selected chord, for example. -/
theorem layer_representatives (u : Finset ι)
    (P : Finset ι → BlockingRow ι → Prop)
    (cover : ∀ s ⊆ u, s.Nonempty → ∃ r, P s r ∧ r.hits s) :
    ∃ row : Fin u.card → BlockingRow ι, Function.Injective row ∧
      ∀ j, ∃ s ⊆ u, s.card = j.val + 1 ∧ P s (row j) ∧ (row j).hits s := by
  classical
  have sel (s : Finset ι) : ∃ r, s ⊆ u → s.Nonempty → P s r ∧ r.hits s := by
    by_cases hs : s ⊆ u ∧ s.Nonempty
    · obtain ⟨r, hr⟩ := cover s hs.1 hs.2
      exact ⟨r, fun _ _ => hr⟩
    · exact ⟨(0, fun _ => 0), fun h h' => False.elim (hs ⟨h,h'⟩)⟩
  choose pick hpick using sel
  let pool := fun j : Fin u.card =>
    (u.powerset.filter (fun s => s.card = j.val + 1)).image pick
  have hall (J : Finset (Fin u.card)) : J.card ≤ (J.biUnion pool).card := by
    apply layer_bound u
    intro s hs j hj he
    have hm : pick s ∈ pool j := Finset.mem_image_of_mem pick
      (Finset.mem_filter.mpr ⟨Finset.mem_powerset.mpr hs, he⟩)
    exact ⟨pick s, Finset.mem_biUnion.mpr ⟨j, hj, hm⟩,
      (hpick s hs (Finset.card_pos.mp (by omega))).2⟩
  obtain ⟨row, hinj, hrow⟩ := (Finset.all_card_le_biUnion_card_iff_existsInjective' pool).mp hall
  refine ⟨row, hinj, ?_⟩
  intro j
  obtain ⟨s, hs, he⟩ := Finset.mem_image.mp (hrow j)
  obtain ⟨hsub, hsize⟩ := Finset.mem_filter.mp hs
  have hu := Finset.mem_powerset.mp hsub
  rw [← he]
  exact ⟨s, hu, hsize, hpick s hu (Finset.card_pos.mp (by omega))⟩

end Erdos64
