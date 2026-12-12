module

public import Erdos64.CycleCut

@[expose] public section

/-!
# Disjoint cuts and covering the Boolean cube

For a collection of edge-disjoint matching cuts the number of chosen
cycle edges is additive on every subcollection. Witnesses for all
nonempty subcollections must therefore meet a linear lower bound.
-/

namespace Erdos64

variable {ι κ V : Type} {G : SimpleGraph V} {n : ℕ}

/-- Count a union of pairwise edge-disjoint cuts one cut at a time. -/
theorem selectedSteps_union (C : CycleSequence G.Adj n) (s : Finset ι)
    (side : ι → V → Bool) (member : ι → V → V) (f : V → V)
    (hcut : ∀ i x y, G.Adj x y → (member i x = y ↔ side i x ≠ side i y))
    (hdisj : ∀ i j x y, G.Adj x y → side i x ≠ side i y → side j x ≠ side j y → i = j)
    (hall : ∀ x y, G.Adj x y → (f x = y ↔ ∃ i ∈ s, side i x ≠ side i y)) :
    selectedSteps f C = ∑ i ∈ s, selectedSteps (member i) C := by
  classical
  have steps (g : V → V) : selectedSteps g C =
      ∑ k ∈ Finset.range n, if g (C.vertex k) = C.vertex ((k+1)%n) then 1 else 0 := by
    simp only [selectedSteps, Finset.sum_boole, Nat.cast_id]
  simp_rw [steps]
  rw [Finset.sum_comm (s := s)]
  apply Finset.sum_congr rfl
  intro k hk
  have ha := C.adjacent k (Finset.mem_range.mp hk)
  rw [hall _ _ ha]
  split
  next h =>
    obtain ⟨i, hi, hc⟩ := h
    rw [Finset.sum_eq_single_of_mem i hi, ite_eq_left ((hcut i _ _ ha).mpr hc)]
    intro j _ hji
    exact ite_eq_right fun heq => hji (hdisj j i _ _ ha ((hcut j _ _ ha).mp heq) hc)
  next h =>
    symm
    apply Finset.sum_eq_zero
    intro j hj
    exact ite_eq_right fun heq => h ⟨j, hj, (hcut j _ _ ha).mp heq⟩

/-- Alternating signs cancel every product of fewer affine factors than
coordinates. Split the cube on one coordinate and expand the translated
product. All terms except its full product vanish by induction. -/
private theorem affine_cancel (u : Finset ι) (r : Finset κ)
    (a : κ → ℤ) (b : κ → ι → ℤ) (h : r.card < u.card) :
    (∑ s ∈ u.powerset, (-1 : ℤ) ^ s.card * ∏ j ∈ r, (a j + ∑ i ∈ s, b j i)) = 0 := by
  classical
  induction u using Finset.induction_on generalizing r with
  | empty => simp at h
  | @insert i u hi ih =>
    rw [Finset.card_insert_of_notMem hi] at h
    let g (s : Finset ι) (j : κ) := a j + ∑ k ∈ s, b j k
    have shift : (∑ s ∈ u.powerset, (-1 : ℤ)^s.card * ∏ j ∈ r, (g s j + b j i)) =
        ∑ s ∈ u.powerset, (-1 : ℤ)^s.card * ∏ j ∈ r, g s j := by
      simp_rw [Finset.prod_add, Finset.mul_sum]
      rw [Finset.sum_comm, Finset.sum_eq_single_of_mem r (Finset.mem_powerset.mpr Finset.Subset.rfl)]
      · simp
      intro t ht htr
      have ht' : t.card < u.card :=
        lt_of_lt_of_le (Finset.card_lt_card ⟨Finset.mem_powerset.mp ht,
          fun hrt => htr (Finset.Subset.antisymm (Finset.mem_powerset.mp ht) hrt)⟩) (by omega)
      simp_rw [← mul_assoc]
      rw [← Finset.sum_mul]
      change (∑ s ∈ u.powerset, (-1 : ℤ)^s.card * ∏ j ∈ t, g s j) * _ = 0
      exact mul_eq_zero_of_left (ih t ht') _
    rw [Finset.sum_powerset_insert hi]
    apply eq_neg_iff_add_eq_zero.mp
    rw [← Finset.sum_neg_distrib]
    refine shift.symm.trans ?_
    apply Finset.sum_congr rfl
    intro s hs
    have his : i ∉ s := fun hm => hi (Finset.mem_powerset.mp hs hm)
    simp only [Finset.card_insert_of_notMem his, pow_succ, Finset.sum_insert his,
      mul_neg_one, neg_mul, neg_neg]
    congr 1
    apply Finset.prod_congr rfl
    intro j _
    unfold g
    ac_rfl

/-- The Boolean hyperplane bound, in the integer-coefficient form needed
for edge counts. Every nonempty coordinate set is hit and the empty set
is missed. There are at least as many hyperplanes as coordinates. -/
theorem affine_cover_card (u : Finset ι) (r : Finset κ)
    (a : κ → ℤ) (b : κ → ι → ℤ)
    (hne : ∀ j ∈ r, a j ≠ 0)
    (hcover : ∀ s ⊆ u, s.Nonempty → ∃ j ∈ r, a j + ∑ i ∈ s, b j i = 0) :
    u.card ≤ r.card := by
  classical
  by_contra! h
  have hz := affine_cancel u r a b h
  rw [Finset.sum_eq_single_of_mem ∅ (Finset.mem_powerset.mpr (Finset.empty_subset _))] at hz
  · simp only [Finset.card_empty, pow_zero, Finset.sum_empty, add_zero, one_mul] at hz
    exact Finset.prod_ne_zero_iff.mpr hne hz
  · intro s hs hse
    exact mul_eq_zero_of_right _
      (Finset.prod_eq_zero_iff.mpr
        (hcover s (Finset.mem_powerset.mp hs) (Finset.nonempty_iff_ne_empty.mpr hse)))

/-- A family of positive-target weighted sums hitting every nonempty
subset has at least as many distinct rows as coordinates. -/
theorem weighted_cover_card (u : Finset ι) (rows : Finset (ℕ × (ι → ℕ)))
    (hcover : ∀ s ⊆ u, s.Nonempty → ∃ (g : ℕ) (w : ι → ℕ),
      (g, w) ∈ rows ∧ 0 < g ∧ ∑ i ∈ s, w i = g) :
    u.card ≤ rows.card := by
  classical
  refine le_trans (b := (rows.filter (fun t => 0 < t.1)).card) ?_
    (Finset.card_filter_le _ _)
  apply affine_cover_card _ _ (fun t => -(t.1 : ℤ)) (fun t i => (t.2 i : ℤ))
  · intro j hj
    have hgt := (Finset.mem_filter.mp hj).2
    omega
  · intro s hs hne
    obtain ⟨g, w, hrow, hg, hcount⟩ := hcover s hs hne
    refine ⟨(g, w), Finset.mem_filter.mpr ⟨hrow, hg⟩, ?_⟩
    change -(g : ℤ) + ∑ i ∈ s, (w i : ℤ) = 0
    rw [← Nat.cast_sum, hcount, neg_add_cancel]

/-- The selected-step counts of witness cycles define at least one
distinct coefficient row per cut. Repeated cycles or identical vectors of
counts and target are counted just once. -/
theorem cut_witness_card (u : Finset ι) (side : ι → V → Bool) (member : ι → V → V)
    (f : Finset ι → V → V)
    (hcut : ∀ i x y, G.Adj x y → (member i x = y ↔ side i x ≠ side i y))
    (hdisj : ∀ i j x y, G.Adj x y → side i x ≠ side i y → side j x ≠ side j y → i = j)
    (hall : ∀ s ⊆ u, s.Nonempty → ∀ x y, G.Adj x y →
      (f s x = y ↔ ∃ i ∈ s, side i x ≠ side i y))
    (rows : Finset (ℕ × (ι → ℕ)))
    (hcover : ∀ s ⊆ u, s.Nonempty → ∃ (n : ℕ) (C : CycleSequence G.Adj n) (g : ℕ),
      0 < g ∧ selectedSteps (f s) C = g ∧ (g, fun i => selectedSteps (member i) C) ∈ rows) :
    u.card ≤ rows.card := by
  apply weighted_cover_card
  intro s hs hne
  obtain ⟨n, C, g, hg, hcount, hrow⟩ := hcover s hs hne
  rw [selectedSteps_union C _ side member _ hcut hdisj (hall s hs hne)] at hcount
  exact ⟨g, fun i => selectedSteps (member i) C, hrow, hg, hcount⟩

end Erdos64
