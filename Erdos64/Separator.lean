module

public import Minimality

/-!
# Counting light attachments of a vertex separator

On a separated side U, retain each separator vertex with at least two
neighbors in U. Discarding a separator vertex costs at most the number of
its edges to U. Retaining it costs at most its deficit relative to U.
Each contribution is therefore at most one, irrespective of the degree
of the separator vertex in the full graph.
-/

@[expose] public section

namespace Erdos64.Separator

variable {V : Type}

/-- The number of neighbors of x in W, whether or not x is in W. -/
def insideDegree (G : SimpleGraph V) [DecidableRel G.Adj] (W : Finset V) (x : V) : ℕ :=
  (W.filter (G.Adj x)).card

/-- Sum of the deficits from degree three in the induced graph on W. -/
def inducedDeficit (G : SimpleGraph V) [DecidableRel G.Adj] (W : Finset V) : ℕ :=
  ∑ x ∈ W, (3 - insideDegree G W x)

variable {G : SimpleGraph V} [DecidableRel G.Adj]

/-- Count edges between two vertex sets by either endpoint. -/
theorem sum_insideDegree_comm (G : SimpleGraph V) [DecidableRel G.Adj] (U T : Finset V) :
    ∑ x ∈ U, insideDegree G T x = ∑ y ∈ T, insideDegree G U y := by
  simp only [insideDegree, Finset.card_filter]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun y _ => Finset.sum_congr rfl fun x _ => ?_
  exact if_congr (G.adj_comm x y) rfl rfl

theorem insideDegree_mono {X Y : Finset V} (h : X ⊆ Y) (x : V) :
    insideDegree G X x ≤ insideDegree G Y x := by
  apply Finset.card_le_card
  intro y hy
  exact Finset.mem_filter.mpr ⟨h (Finset.mem_filter.mp hy).1, (Finset.mem_filter.mp hy).2⟩

variable [Fintype V] [DecidableEq V]

/-- K consists of the retained vertices and T of the omitted vertices.
The original deficit of U may be nonzero. -/
theorem deficit_after_selection {U K T : Finset V} (hd : Disjoint U K)
    (hclosed : ∀ x ∈ U, ∀ y, G.Adj x y → y ∈ U ∪ K ∨ y ∈ T) :
    inducedDeficit G (U ∪ K) ≤ (∑ x ∈ U, (3 - G.degree x)) +
      (∑ y ∈ T, insideDegree G U y) + ∑ y ∈ K, (3 - insideDegree G U y) := by
  rw [inducedDeficit, Finset.sum_union hd, ← sum_insideDegree_comm G U T,
    ← Finset.sum_add_distrib]
  apply Nat.add_le_add
  · apply Finset.sum_le_sum
    intro x hx
    have hs : G.neighborFinset x ⊆ (U ∪ K).filter (G.Adj x) ∪ T.filter (G.Adj x) := by
      intro y hy
      have hxy := (G.mem_neighborFinset _ _).mp hy
      apply Finset.mem_union.mpr
      exact (hclosed x hx y hxy).imp (fun h => Finset.mem_filter.mpr ⟨h,hxy⟩)
        (fun h => Finset.mem_filter.mpr ⟨h,hxy⟩)
    have hcount := (Finset.card_le_card hs).trans (Finset.card_union_le _ _)
    rw [G.card_neighborFinset_eq_degree] at hcount
    unfold insideDegree
    omega
  · apply Finset.sum_le_sum
    intro y _
    exact Nat.sub_le_sub_left (insideDegree_mono Finset.subset_union_left y) _

omit [Fintype V] [DecidableEq V] in
/-- The best of the two separate costs is one for one or two contacts
and zero for all other counts. -/
private theorem cost (G : SimpleGraph V) [DecidableRel G.Adj] (U C : Finset V) :
    (∑ y ∈ C with ¬ 2 ≤ insideDegree G U y, insideDegree G U y) +
    (∑ y ∈ C with 2 ≤ insideDegree G U y, (3 - insideDegree G U y)) =
    (C.filter fun v => insideDegree G U v = 1 ∨ insideDegree G U v = 2).card := by
  rw [Finset.sum_filter, Finset.sum_filter, ← Finset.sum_add_distrib, Finset.card_filter]
  apply Finset.sum_congr rfl
  intro v _
  split_ifs <;> omega

/-- A separator bound that also applies when U contains vertices of
degree less than three. Each such vertex is charged its actual deficit. -/
theorem separator_deficit
    (hcrit : ∀ W : Finset V, W.Nonempty → W ≠ Finset.univ → 3 ≤ inducedDeficit G W)
    {U C : Finset V} (hd : Disjoint U C) (hu : U.Nonempty) (hout : U ∪ C ≠ Finset.univ)
    (hclosed : ∀ x ∈ U, ∀ y, G.Adj x y → y ∈ U ∨ y ∈ C) :
    3 ≤ (∑ x ∈ U, (3 - G.degree x)) +
      (C.filter fun v => insideDegree G U v = 1 ∨ insideDegree G U v = 2).card := by
  let K := C.filter fun v => 2 ≤ insideDegree G U v
  let T := C.filter fun v => ¬ 2 ≤ insideDegree G U v
  have hsub : K ⊆ C := Finset.filter_subset _ _
  have hne : (U ∪ K).Nonempty := hu.mono Finset.subset_union_left
  have hsmall : U ∪ K ≠ Finset.univ := by
    intro h
    apply hout
    exact Finset.Subset.antisymm (Finset.subset_univ _) (h ▸ Finset.union_subset_union_right hsub)
  have hc (x : V) (hx : x ∈ U) (y : V) (hxy : G.Adj x y) : y ∈ U ∪ K ∨ y ∈ T := by
    rcases hclosed x hx y hxy with hy | hy
    · exact .inl (Finset.mem_union_left _ hy)
    by_cases h : 2 ≤ insideDegree G U y
    · exact .inl (Finset.mem_union_right _ (Finset.mem_filter.mpr ⟨hy,h⟩))
    · exact .inr (Finset.mem_filter.mpr ⟨hy,h⟩)
  rw [← cost G U C, ← Nat.add_assoc]
  exact (hcrit _ hne hsmall).trans (deficit_after_selection (hd.mono_right hsub) hc)

/-- Every separated nonempty side with all degrees at least three
needs at least three separator vertices of one or two contacts.
Vertices with three or more contacts do not pay for the separation. -/
theorem separator_count
    (hcrit : ∀ W : Finset V, W.Nonempty → W ≠ Finset.univ → 3 ≤ inducedDeficit G W)
    {U C : Finset V} (hd : Disjoint U C) (hu : U.Nonempty) (hout : U ∪ C ≠ Finset.univ)
    (hdeg : ∀ x ∈ U, 3 ≤ G.degree x)
    (hclosed : ∀ x ∈ U, ∀ y, G.Adj x y → y ∈ U ∨ y ∈ C) :
    3 ≤ (C.filter fun v => insideDegree G U v = 1 ∨ insideDegree G U v = 2).card := by
  have hz : (∑ x ∈ U, (3 - G.degree x)) = 0 :=
    Finset.sum_eq_zero fun x hx => Nat.sub_eq_zero_of_le (hdeg x hx)
  simpa only [hz, Nat.zero_add] using separator_deficit hcrit hd hu hout hclosed

end Erdos64.Separator
