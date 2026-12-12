module

public import Erdos64.Separator
public import Mathlib.Combinatorics.SimpleGraph.Operations

/-!
# Completing two terminals prevents separators of size at most two

Every non-spanning component left after deleting at most two vertices
must contain a surviving terminal. In the graph obtained by adding the
terminal edge, any two surviving terminals are connected to one another.
The same reasoning works for a supergraph already containing that edge.
-/

@[expose] public section

namespace Erdos64.Separator

open SimpleGraph

variable {V : Type} [Fintype V] [DecidableEq V] {G : SimpleGraph V} [DecidableRel G.Adj]
  {x y : V}

/-- Two distinct nonadjacent terminals, the first of degree at least two,
already force the order bound needed for 3-vertex-connectivity. -/
theorem four_le_card (hne : x ≠ y) (hxy : ¬ G.Adj x y) (hx : 2 ≤ G.degree x) :
    4 ≤ Fintype.card V := by
  have hn : y ∉ insert x (G.neighborFinset x) := by simp [hne.symm, hxy]
  have h := Finset.card_le_univ (insert y (insert x (G.neighborFinset x)))
  rw [Finset.card_insert_of_notMem hn,
    Finset.card_insert_of_notMem (G.notMem_neighborFinset_self x),
    G.card_neighborFinset_eq_degree] at h
  omega

/-- A component separated from another vertex in a supergraph of G
must contain x or y. No edge of G from this component to a different
surviving component can have been lost. -/
theorem component_hits_terminal
    (hcrit : ∀ W : Finset V, W.Nonempty → W ≠ Finset.univ → 3 ≤ inducedDeficit G W)
    (hd : ∀ v, v ≠ x → v ≠ y → 3 ≤ G.degree v)
    {J : SimpleGraph V} (hG : G ≤ J)
    {C : Finset V} (hc : C.card ≤ 2)
    {u w : {v : V // v ∉ C}} (hn : ¬ (J.induce {v | v ∉ C}).Reachable u w) :
    ∃ z : {v : V // v ∉ C}, (z.val = x ∨ z.val = y) ∧
      (J.induce {v | v ∉ C}).Reachable u z := by
  classical
  let K := J.induce {v | v ∉ C}
  let U := Finset.univ.filter fun z => ∃ h : z ∉ C, K.Reachable u ⟨z,h⟩
  have mem (z : V) : z ∈ U ↔ ∃ h : z ∉ C, K.Reachable u ⟨z,h⟩ := by simp [U]
  have hdis : Disjoint U C := by
    apply Finset.disjoint_left.mpr
    intro z hz
    obtain ⟨h,-⟩ := (mem z).mp hz
    exact h
  have hu : U.Nonempty := ⟨u.val,(mem _).mpr ⟨u.property, .rfl⟩⟩
  have hout : U ∪ C ≠ Finset.univ := by
    intro he
    have hw : w.val ∈ U ∪ C := he.symm ▸ Finset.mem_univ _
    obtain ⟨hwn,hw'⟩ := (mem w.val).mp ((Finset.mem_union.mp hw).resolve_right w.property)
    exact hn hw'
  have hclosed (z : V) (hz : z ∈ U) (v : V) (he : G.Adj z v) : v ∈ U ∨ v ∈ C := by
    by_cases hv : v ∈ C
    · exact .inr hv
    obtain ⟨hz',hr⟩ := (mem z).mp hz
    have hv' : K.Adj ⟨z,hz'⟩ ⟨v,hv⟩ := hG he
    exact .inl ((mem _).mpr ⟨hv,hr.trans hv'.reachable⟩)
  by_contra h
  have hdeg (z : V) (hz : z ∈ U) : 3 ≤ G.degree z := by
    obtain ⟨hz',hr⟩ := (mem _).mp hz
    exact hd z (fun e => h ⟨⟨z,hz'⟩,.inl e,hr⟩) (fun e => h ⟨⟨z,hz'⟩,.inr e,hr⟩)
  have hlarge := separator_count hcrit hdis hu hout hdeg hclosed
  exact (show ¬ 3 ≤ 2 by decide) ((hlarge.trans (Finset.card_filter_le _ _)).trans hc)

/-- An edge between x and y rules out separation after any deletion
of at most two vertices. The deleted vertices may include either or both
terminals. -/
theorem preconnected_of_terminal_edge
    (hcrit : ∀ W : Finset V, W.Nonempty → W ≠ Finset.univ → 3 ≤ inducedDeficit G W)
    (hd : ∀ v, v ≠ x → v ≠ y → 3 ≤ G.degree v)
    {J : SimpleGraph V} (hG : G ≤ J) (hxy : J.Adj x y)
    {C : Finset V} (hc : C.card ≤ 2) :
    (J.induce {v | v ∉ C}).Preconnected := by
  intro u w
  by_contra hn
  have hn' : ¬ (J.induce {v | v ∉ C}).Reachable w u := fun h => hn h.symm
  obtain ⟨p,hp,hup⟩ := component_hits_terminal hcrit hd hG hc hn
  obtain ⟨q,hq,hwq⟩ := component_hits_terminal hcrit hd hG hc hn'
  apply hn
  apply hup.trans
  refine SimpleGraph.Reachable.trans ?_ hwq.symm
  rcases hp with hp | hp <;> rcases hq with hq | hq
  · rw [show p = q from Subtype.ext (hp.trans hq.symm)]
  · exact (show (J.induce {v | v ∉ C}).Adj p q from
      SimpleGraph.induce_adj.mpr (by rw [hp,hq]; exact hxy)).reachable
  · exact (show (J.induce {v | v ∉ C}).Adj p q from
      SimpleGraph.induce_adj.mpr (by rw [hp,hq]; exact hxy.symm)).reachable
  · rw [show p = q from Subtype.ext (hp.trans hq.symm)]

/-- Completing the terminals gives a graph that remains connected after
deleting any set of at most two vertices. -/
theorem complete_connected
    (hcrit : ∀ W : Finset V, W.Nonempty → W ≠ Finset.univ → 3 ≤ inducedDeficit G W)
    (hd : ∀ v, v ≠ x → v ≠ y → 3 ≤ G.degree v) (hne : x ≠ y)
    (hcard : 4 ≤ Fintype.card V) (C : Finset V) (hc : C.card ≤ 2) :
    ((G ⊔ SimpleGraph.edge x y).induce {v | v ∉ C}).Connected := by
  obtain ⟨z,-,hz⟩ := Finset.exists_mem_notMem_of_card_lt_card
    (show C.card < (Finset.univ : Finset V).card by rw [Finset.card_univ]; omega)
  let : Nonempty ↥({v : V | v ∉ C} : Set V) := ⟨⟨z,hz⟩⟩
  refine SimpleGraph.Connected.mk
    (preconnected_of_terminal_edge hcrit hd le_sup_left ?_ hc)
  exact (SimpleGraph.sup_adj ..).mpr (.inr ((SimpleGraph.edge_adj ..).mpr
    ⟨.inl ⟨rfl,rfl⟩,hne⟩))

/-- In the two-terminal setting the order hypothesis is automatic. -/
theorem three_connected
    (hcrit : ∀ W : Finset V, W.Nonempty → W ≠ Finset.univ → 3 ≤ inducedDeficit G W)
    (hd : ∀ v, v ≠ x → v ≠ y → 3 ≤ G.degree v) (hne : x ≠ y)
    (hxy : ¬ G.Adj x y) (hx : 2 ≤ G.degree x) :
    4 ≤ Fintype.card V ∧ ∀ C : Finset V, C.card ≤ 2 →
      ((G ⊔ SimpleGraph.edge x y).induce {v | v ∉ C}).Connected := by
  have hcard := four_le_card hne hxy hx
  exact ⟨hcard, complete_connected hcrit hd hne hcard⟩

/-- Even before completing the terminals, any disconnection caused by
deleting at most two vertices leaves exactly two components. Both
terminals survive, one in each component. -/
theorem terminals_separated
    (hcrit : ∀ W : Finset V, W.Nonempty → W ≠ Finset.univ → 3 ≤ inducedDeficit G W)
    (hd : ∀ v, v ≠ x → v ≠ y → 3 ≤ G.degree v)
    {C : Finset V} (hc : C.card ≤ 2) (hs : ¬ (G.induce {v | v ∉ C}).Preconnected) :
    ∃ (hx : x ∉ C) (hy : y ∉ C),
      ¬ (G.induce {v | v ∉ C}).Reachable ⟨x,hx⟩ ⟨y,hy⟩ ∧
      ∀ u, (G.induce {v | v ∉ C}).Reachable u ⟨x,hx⟩ ∨
           (G.induce {v | v ∉ C}).Reachable u ⟨y,hy⟩ := by
  let K := G.induce {v | v ∉ C}
  unfold SimpleGraph.Preconnected at hs
  push Not at hs
  obtain ⟨u,w,hn⟩ := hs
  have hn' : ¬ K.Reachable w u := fun h => hn h.symm
  obtain ⟨p,hp,hup⟩ := component_hits_terminal hcrit hd le_rfl hc hn
  obtain ⟨q,hq,hwq⟩ := component_hits_terminal hcrit hd le_rfl hc hn'
  have hsep : ¬ K.Reachable p q := fun h => hn (hup.trans (h.trans hwq.symm))
  have hne : p.val ≠ q.val := by
    intro h
    apply hsep
    rw [show p = q from Subtype.ext h]
  have hx : x ∉ C := by
    have hp' := p.property
    have hq' := q.property
    grind
  have hy : y ∉ C := by
    have hp' := p.property
    have hq' := q.property
    grind
  refine ⟨hx,hy,?_,?_⟩
  · intro h
    apply hsep
    rcases hp with hp | hp <;> rcases hq with hq | hq
    · exact (hne (hp.trans hq.symm)).elim
    · rw [show p = ⟨x,hx⟩ from Subtype.ext hp, show q = ⟨y,hy⟩ from Subtype.ext hq]
      exact h
    · rw [show p = ⟨y,hy⟩ from Subtype.ext hp, show q = ⟨x,hx⟩ from Subtype.ext hq]
      exact h.symm
    · exact (hne (hp.trans hq.symm)).elim
  · intro z
    by_cases hz : K.Reachable z ⟨x,hx⟩
    · exact .inl hz
    obtain ⟨r,hr,hzr⟩ := component_hits_terminal hcrit hd le_rfl hc hz
    rcases hr with hr | hr
    · exact .inl (by rw [← show r = ⟨x,hx⟩ from Subtype.ext hr]; exact hzr)
    · exact .inr (by rw [← show r = ⟨y,hy⟩ from Subtype.ext hr]; exact hzr)

end Erdos64.Separator
