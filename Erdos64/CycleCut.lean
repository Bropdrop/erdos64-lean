module

public import Minimality

@[expose] public section

/-!
# Counting chosen steps of a simple cycle

A matching is represented by an involution fixing unmatched vertices.
The cyclic count includes the last edge back to the initial vertex.
-/

namespace Erdos64

variable {V : Type} {G : SimpleGraph V} {f : V → V} {n : ℕ}

/-- The number of directed steps that take a vertex to its mate. -/
noncomputable def selectedSteps {V : Type} (f : V → V) {n : ℕ} {G : SimpleGraph V}
    (C : CycleSequence G.Adj n) : ℕ := by
  classical
  exact ((Finset.range n).filter (fun i => f (C.vertex i) = C.vertex ((i+1)%n))).card

private theorem change_side (a b c : Bool) (r : ℕ)
    (h : r % 2 = if a = b then 0 else 1) (hne : b ≠ c) :
    (r + 1) % 2 = if a = c then 0 else 1 := by
  cases a <;> cases b <;> cases c <;> simp at hne h ⊢ <;> omega

/-- A closed cycle changes sides an even number of times. -/
theorem selectedSteps_even (C : CycleSequence G.Adj n) (side : V → Bool)
    (hcut : ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y)) :
    Even (selectedSteps f C) := by
  classical
  let chosen (i : ℕ) := f (C.vertex i) = C.vertex ((i+1)%n)
  let bit (i : ℕ) := side (C.vertex (i%n))
  have parity (k : ℕ) (hk : k ≤ n) :
      ((Finset.range k).filter chosen).card % 2 = if bit 0 = bit k then 0 else 1 := by
    induction k with
    | zero => simp
    | succ k ih =>
      have hkn : k < n := hk
      have hstep : chosen k ↔ bit k ≠ bit (k+1) := by
        unfold chosen bit
        rw [Nat.mod_eq_of_lt hkn]
        exact hcut _ _ (C.adjacent k hkn)
      specialize ih (by omega)
      rw [Finset.range_add_one, Finset.filter_insert]
      have hmem : k ∉ (Finset.range k).filter chosen := by simp
      split
      next hc =>
        rw [Finset.card_insert_of_notMem hmem]
        exact change_side _ _ _ _ ih (hstep.mp hc)
      next hc =>
        have heq : bit k = bit (k+1) := by by_contra h; exact hc (hstep.mpr h)
        exact heq ▸ ih
  rw [Nat.even_iff]
  simpa only [selectedSteps, chosen, bit, Nat.zero_mod, Nat.mod_self, ↓reduceIte] using parity n le_rfl

/-- The selected unoriented edges of an actual walk. Each edge is counted once. -/
noncomputable def matchedEdges {V : Type} (f : V → V) {G : SimpleGraph V} {u v : V}
    (p : G.Walk u v) : Finset (Sym2 V) := by
  classical
  exact p.edges.toFinset.filter (fun e => ∃ x, f x ≠ x ∧ s(x, f x) = e)

private theorem matched_iff (hf : Function.Involutive f) {x y : V} (hne : x ≠ y) :
    (∃ z, f z ≠ z ∧ s(z, f z) = s(x, y)) ↔ f x = y := by
  constructor
  · rintro ⟨z, -, heq⟩
    rcases Sym2.eq_iff.mp heq with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · rfl
    · exact hf _
  · intro h
    exact ⟨x, by rw [h]; exact hne.symm, by rw [h]⟩

/-- Edgewise membership in the intersection with the matching. -/
theorem mem_matchedEdges_iff {u v x y : V} (p : G.Walk u v) (hf : Function.Involutive f) :
    s(x, y) ∈ matchedEdges f p ↔ s(x, y) ∈ p.edges ∧ f x = y := by
  classical
  unfold matchedEdges
  rw [Finset.mem_filter, List.mem_toFinset]
  exact and_congr_right fun h => matched_iff hf (p.adj_of_mem_edges h).ne

private theorem selectedSteps_walk_aux {m : ℕ} (C : CycleSequence G.Adj (m + 3)) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = m + 3 ∧
      ∀ f, Function.Involutive f → (matchedEdges f p).card = selectedSteps f C := by
  classical
  let p := (SimpleGraph.cycleGraph.cycle m).map C.toCopy.toHom
  have hp : p.IsCycle := SimpleGraph.cycleGraph.isCycle_cycle.map C.toCopy.injective
  have hlen : p.length = m + 3 := by simp [p]
  refine ⟨_, p, hp, hlen, ?_⟩
  let e (i : ℕ) := s(C.vertex i, C.vertex ((i + 1) % (m + 3)))
  have hinj : Set.InjOn e ↑(Finset.range (m + 3)) := by
    intro i hi j hj he
    exact C.edge_index_unique (Finset.mem_range.mp hi) (Finset.mem_range.mp hj)
      (Sym2.eq_iff.mp he)
  have heq : (Finset.range (m + 3)).image e = p.edges.toFinset := by
    refine Finset.eq_of_subset_of_card_le ?_ ?_
    · intro a ha
      obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp ha
      have hi' := Finset.mem_range.mp hi
      apply List.mem_toFinset.mpr
      apply (SimpleGraph.Walk.mk_mem_edges_iff_exists p).mpr
      refine ⟨m + 2 - i, by omega, ?_⟩
      unfold p
      rw [SimpleGraph.Walk.getVert_map, SimpleGraph.Walk.getVert_map,
        SimpleGraph.cycleGraph.getVert_cycle (by omega),
        SimpleGraph.cycleGraph.getVert_cycle (by omega)]
      change s(C.vertex ((m + 3 - (m + 2 - i)) % (m + 3)),
        C.vertex ((m + 3 - (m + 2 - i + 1)) % (m + 3))) = e i
      rw [show m + 3 - (m + 2 - i) = i + 1 by omega,
        show m + 3 - (m + 2 - i + 1) = i by omega, Nat.mod_eq_of_lt hi']
      exact Sym2.eq_swap
    · rw [Finset.card_image_of_injOn hinj, Finset.card_range]
      exact (List.toFinset_card_le _).trans (le_of_eq (p.length_edges.trans hlen))
  intro f hf
  unfold matchedEdges selectedSteps
  rw [← heq, Finset.filter_image, Finset.card_image_of_injOn (hinj.mono ?_)]
  · congr 1
    apply Finset.filter_congr
    intro i hi
    exact matched_iff hf (C.adjacent i (Finset.mem_range.mp hi)).ne
  · exact Finset.filter_subset _ _

/-- The same Mathlib cycle realizes all matching counts simultaneously. -/
theorem selectedSteps_all (C : CycleSequence G.Adj n) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = n ∧
      ∀ f, Function.Involutive f → (matchedEdges f p).card = selectedSteps f C := by
  obtain ⟨m, rfl⟩ : ∃ m : ℕ, n = m + 3 := ⟨n - 3, Nat.sub_add_cancel C.length_ge |>.symm⟩
  exact selectedSteps_walk_aux C

/-- The count refers to the actual set of matching edges traversed by a Mathlib
simple cycle, including the closing step. The proof uses the reverse order in
Mathlib's cycle graph and involutivity to ignore orientation. -/
theorem selectedSteps_exists_isCycle (C : CycleSequence G.Adj n) (hf : Function.Involutive f) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = n ∧
      (matchedEdges f p).card = selectedSteps f C := by
  obtain ⟨v, p, hp, hl, h⟩ := selectedSteps_all C
  exact ⟨v, p, hp, hl, h f hf⟩

end Erdos64
