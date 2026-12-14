module

public import Erdos64.DetourRing
public import Mathlib.Combinatorics.SimpleGraph.Clique
import Mathlib.Combinatorics.SimpleGraph.DegreeSum

/-!
# Three simultaneous replacements on a simple cycle

Nine marked edges suffice when the graph of potential conflicts is
K₄-free. Only interiors matter for conflicts, so adjacent edges can
be marked together. With nine-edge replacements on a forty-cycle the
new simple cycle has length sixty-four.
-/

@[expose] public section
namespace Erdos64
open Finset SimpleGraph

variable {I : Type}

/-- At least three neighbors in S give either a triangle through
the chosen vertex or three mutually nonadjacent vertices in S. -/
private theorem three_neighbors (H : SimpleGraph I) (S A : Finset I) (x : I)
    (hx : x ∈ S) (ha : A ⊆ S) (large : 3 ≤ A.card) (adj : ∀ y ∈ A, H.Adj x y) :
    ∃ T ⊆ S, H.IsNClique 3 T ∨ Hᶜ.IsNClique 3 T := by
  classical
  obtain ⟨T, ht, size⟩ := exists_subset_card_eq large
  by_cases edge : ∃ y ∈ T, ∃ z ∈ T, H.Adj y z
  · obtain ⟨y, hy, z, hz, e⟩ := edge
    refine ⟨{x, y, z}, ?_, .inl (is3Clique_triple_iff.mpr ⟨adj _ (ht hy), adj _ (ht hz), e⟩)⟩
    exact insert_subset hx (insert_subset (ha (ht hy)) (singleton_subset_iff.mpr (ha (ht hz))))
  · refine ⟨T, ht.trans ha, .inr ⟨?_, size⟩⟩
    intro y hy z hz ne
    exact (H.compl_adj y z).mpr ⟨ne, fun e => edge ⟨y, hy, z, hz, e⟩⟩

private theorem six_marks (H : SimpleGraph I) (S : Finset I) (large : 6 ≤ S.card) :
    ∃ T ⊆ S, H.IsNClique 3 T ∨ Hᶜ.IsNClique 3 T := by
  classical
  obtain ⟨x, hx⟩ := card_pos.mp (show 0 < S.card by omega)
  let A := (S.erase x).filter (H.Adj x)
  let B := (S.erase x).filter (fun y => ¬ H.Adj x y)
  have sum : A.card + B.card = S.card - 1 :=
    (card_filter_add_card_filter_not (H.Adj x)).trans (card_erase_of_mem hx)
  by_cases la : 3 ≤ A.card
  · apply three_neighbors H S A x hx ((filter_subset ..).trans (erase_subset ..)) la
    exact fun _ h => (mem_filter.mp h).2
  · have lb : 3 ≤ B.card := by omega
    have adj (y : I) (hy : y ∈ B) : Hᶜ.Adj x y := by
      obtain ⟨h, n⟩ := mem_filter.mp hy
      exact (H.compl_adj x y).mpr ⟨(mem_erase.mp h).1.symm, n⟩
    obtain ⟨T, ht, t⟩ := three_neighbors Hᶜ S B x hx
      ((filter_subset ..).trans (erase_subset ..)) lb adj
    exact ⟨T, ht, by simpa only [compl_compl, or_comm] using t⟩

/-- The upper bound R(3,4) ≤ 9, expressed in terms of conflicts. -/
theorem independent_marks [Fintype I] (H : SimpleGraph I) (large : 9 ≤ Fintype.card I)
    (free : H.CliqueFree 4) : ∃ T : Finset I, Hᶜ.IsNClique 3 T := by
  classical
  by_contra no
  have low (x : I) : H.degree x ≤ 5 := by
    by_contra! big
    rw [← card_neighborFinset_eq_degree] at big
    obtain ⟨T, sub, t | t⟩ := six_marks H (H.neighborFinset x) big
    · exact free _ (t.insert (a := x) fun y hy => (H.mem_neighborFinset x y).mp (sub hy))
    · exact no ⟨T, t⟩
  have three (x : I) : Hᶜ.degree x = 3 := by
    have high : Hᶜ.degree x ≤ 3 := by
      by_contra! big
      rw [← card_neighborFinset_eq_degree] at big
      obtain ⟨T, sub, card⟩ := exists_subset_card_eq (show 4 ≤ _ from big)
      apply free T
      refine ⟨?_, card⟩
      intro y hy z hz ne
      by_contra miss
      have a := (Hᶜ.mem_neighborFinset x y).mp (sub hy)
      have b := (Hᶜ.mem_neighborFinset x z).mp (sub hz)
      exact no ⟨{x, y, z}, is3Clique_triple_iff.mpr
        ⟨a, b, (H.compl_adj y z).mpr ⟨ne, miss⟩⟩⟩
    have := low x
    have := H.degree_compl x
    omega
  obtain ⟨x⟩ := Fintype.card_pos_iff.mp (show 0 < Fintype.card I by omega)
  have size : Fintype.card I = 9 := by
    have := H.degree_compl x
    have := low x
    have := three x
    omega
  have count := Hᶜ.sum_degrees_eq_twice_card_edges
  rw [sum_const_nat (fun y _ => three y), card_univ, size] at count
  omega


/-- Replace three distinct edges of a simple n-cycle simultaneously.
The auxiliary graph H may overestimate conflicts between the
replacement paths. No disjointness assumption on paths indexed by
adjacent vertices of H is required. -/
theorem three_mark_detours {V : Type} [Fintype I] (G : SimpleGraph V) (H : SimpleGraph I)
    (n d : ℕ) (c : ℕ → V) (hn : 3 ≤ n)
    (inj : ∀ i j, i < n → j < n → c i = c j → i = j)
    (edges : ∀ i < n, G.Adj (c i) (c ((i+1)%n)))
    (large : 9 ≤ Fintype.card I) (free : H.CliqueFree 4)
    (mark : I → ℕ) (distinct : Function.Injective mark) (inRange : ∀ a, mark a < n)
    (p : ∀ a, G.Walk (c (mark a)) (c ((mark a+1)%n)))
    (simple : ∀ a, (p a).IsPath) (length : ∀ a, (p a).length = d+1)
    (outside : ∀ a t, 0 < t → t < d+1 → ∀ i < n, (p a).getVert t ≠ c i)
    (separate : ∀ a b, a ≠ b → ¬ H.Adj a b →
      ∀ t u, 0 < t → t < d+1 → 0 < u → u < d+1 → (p a).getVert t ≠ (p b).getVert u) :
    ∃ (x : V) (w : G.Walk x x), w.IsCycle ∧ w.length = n + 3*d := by
  classical
  obtain ⟨T, good⟩ := independent_marks H large free
  -- Give each vertex on the new cycle the index of its outgoing
  -- segment, assigning the last vertex to the next segment.
  let owns (v : V) (i : ℕ) : Prop := (i < n ∧ v = c i) ∨
    ∃ a ∈ T, mark a = i ∧ ∃ t, 0 < t ∧ t < d+1 ∧ v = (p a).getVert t
  have unique (v : V) (i j : ℕ) (hi : owns v i) (hj : owns v j) : i = j := by
    rcases hi with ⟨hi, vi⟩ | ⟨a, ha, ai, t, ht, lt, vt⟩ <;>
      rcases hj with ⟨hj, vj⟩ | ⟨b, hb, bj, u, hu, lu, vu⟩
    · exact inj i j hi hj (vi.symm.trans vj)
    · exact (outside b u hu lu i hi (vu.symm.trans vi)).elim
    · exact (outside a t ht lt j hj (vt.symm.trans vj)).elim
    · by_cases h : a = b
      · exact ai.symm.trans ((congrArg mark h).trans bj)
      have nonadj := ((H.compl_adj a b).mp (good.isClique ha hb h)).2
      exact (separate _ _ h nonadj t u ht lt hu lu (vt.symm.trans vu)).elim
  let tag := fun v => if h : ∃ i, owns v i then h.choose else 0
  have loc (v : V) (i : ℕ) (h : owns v i) : tag v = i := by
    have e : ∃ i, owns v i := ⟨i, h⟩
    rw [show tag v = e.choose from dite_eq_left e]
    exact unique v _ _ e.choose_spec h
  let D : DetourRing G n := ⟨c, tag⟩
  have marked (a : I) (ha : a ∈ T) : D.arc (mark a) (d+1) := by
    refine ⟨p a, simple a, length a, Nat.succ_pos _, ?_⟩
    intro t ht
    apply loc
    by_cases h : t = 0
    · subst t
      exact .inl ⟨inRange a, (p a).getVert_zero⟩
    · exact .inr ⟨a, ha, rfl, t, by omega, ht, rfl⟩
  let S := T.image mark
  let weight := fun i => (if i ∈ S then d else 0) + 1
  have paths (i : ℕ) (hi : i < n) : D.arc i (weight i) := by
    unfold weight
    split
    · rename_i mem
      obtain ⟨a, ha, rfl⟩ := mem_image.mp mem
      exact marked a ha
    · have edge := edges i hi
      refine ⟨edge.toWalk, edge.isPath_toWalk, edge.length_toWalk, by decide, ?_⟩
      intro t ht
      obtain rfl : t = 0 := by omega
      exact loc _ _ (.inl ⟨hi, edge.toWalk.getVert_zero⟩)
  have sub : S ⊆ range n := by
    intro i hi
    obtain ⟨a, _, rfl⟩ := mem_image.mp hi
    exact mem_range.mpr (inRange a)
  have total : (∑ i ∈ range n, weight i) = n + 3*d := by
    unfold weight
    rw [sum_add_distrib, sum_ite_mem (range n) S (fun _ => d), inter_eq_right.mpr sub,
      sum_const_nat (m := d) (fun _ _ => rfl), sum_const_nat (m := 1) (fun _ _ => rfl),
      card_range, mul_one, card_image_of_injective _ distinct, good.card_eq, add_comm]
  rw [← total]
  exact D.realize weight paths (by rw [total]; omega)

end Erdos64
