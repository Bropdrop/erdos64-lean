module

public import Erdos64.TerminalCapture
public import Erdos64.TerminalChoice

/-!
# Residual selection in the two terminal cases

The comparison bound comes from minimum order with deficit at most one.
In the two-terminal case a blocked terminal can first be deleted.
-/

@[expose] public section
namespace Erdos64

open AdmissibleMatching
variable {V : Type} [Fintype V]

/-- Each nontrivial pair occurs just once, independently of orientation. -/
def matchingPairs [DecidableEq V] (f : V → V) : Finset (Sym2 V) := by
  classical
  exact (Finset.univ.filter fun x => f x ≠ x).image fun x => s(x,f x)

theorem matchingPairs_pool [DecidableEq V] (f : V → V) : inPool f (matchingPairs f) := by
  intro e he
  obtain ⟨x,hx,h⟩ := Finset.mem_image.mp he
  exact ⟨x,(Finset.mem_filter.mp hx).2,h⟩

variable {G : SimpleGraph V} [DecidableRel G.Adj] {f r : V → V}

omit [DecidableRel G.Adj] in
theorem matchingPairs_restrict [DecidableEq V] (Mr : AdmissibleMatching G r)
    (hext : ∀ x, r x ≠ x → f x = r x) : restrict f (matchingPairs r) = r := by
  classical
  funext x
  by_cases h : r x = x
  · rw [h]
    unfold restrict
    split
    · rename_i hm
      obtain ⟨y,hy,he⟩ := matchingPairs_pool r _ hm
      rcases Sym2.eq_iff.mp he with ⟨rfl,_⟩ | ⟨he,hy'⟩
      · exact (hy h).elim
      · have hi := Mr.inv y
        rw [hy',h] at hi
        exact he.symm.trans hi.symm
    · rfl
  · apply (restrict_ne (Ne.symm h)).mpr
    exact ⟨hext _ h,Finset.mem_image.mpr ⟨x,Finset.mem_filter.mpr ⟨Finset.mem_univ _,h⟩,rfl⟩⟩

/-- One starting matching, every extension, and joint witnesses inside
each extension. A witness cycle is also exported as a Mathlib walk. -/
def ResidualSelection [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] : Prop :=
  ∃ r, AdmissibleMatching G r ∧ degreeDeficit G ≤ (terminalEdges G r).card + 1 ∧
    ∀ f, AdmissibleMatching G f → (∀ x, r x ≠ x → f x = r x) →
      (∃ v, ∃ p : G.Walk v v, p.IsCycle ∧ 4 ≤ p.length ∧ 0 < dyadicGap p.length ∧
        (matchedEdges f p).card = dyadicGap p.length) ∧
      jointCondition G f (matchingPairs r) (matchingPairs f)

theorem residual_selection [DecidableEq V] [Nonempty V]
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    (Mr : AdmissibleMatching G r) (hsave : degreeDeficit G ≤ (terminalEdges G r).card + 1) :
    ResidualSelection G := by
  classical
  refine ⟨r,Mr,hsave,?_⟩
  intro f M hext
  have sub : matchingPairs r ⊆ matchingPairs f := by
    intro e he
    obtain ⟨x,hx,rfl⟩ := matchingPairs_pool r _ he
    have heq := hext x hx
    exact Finset.mem_image.mpr ⟨x,Finset.mem_filter.mpr ⟨Finset.mem_univ _, by rwa [heq]⟩,
      by rw [heq]⟩
  obtain ⟨x,hx⟩ := Mr.moved
  have hn : (matchingPairs r).Nonempty :=
    ⟨_,Finset.mem_image.mpr ⟨x,Finset.mem_filter.mpr ⟨Finset.mem_univ _,hx⟩,rfl⟩⟩
  exact ⟨M.terminal_cycle_gap hd hf hbound
    (hsave.trans (Nat.succ_le_succ (Finset.card_le_card (terminalEdges_mono G hext)))),
    M.terminal_capture hd hf hbound hn sub (matchingPairs_pool f)
      (by rwa [matchingPairs_restrict Mr hext])⟩

omit [Fintype V] [DecidableRel G.Adj] in
private theorem free_delete (hf : ¬ HasDyadicCycle G) (a : V) :
    ¬ HasDyadicCycle (G.induce {v | v ≠ a}) := by
  let e := SimpleGraph.Embedding.induce (G := G) {v | v ≠ a}
  rintro ⟨k,v,p,hk,hp,hl⟩
  exact hf ⟨k,e.toHom v,p.map e.toHom,hk,hp.map e.injective,by simpa using hl⟩

private theorem smaller_delete [DecidableEq V] (a : V) :
    Fintype.card {v : V // v ≠ a} < Fintype.card V :=
  Fintype.card_lt_of_injective_not_surjective Subtype.val Subtype.val_injective
    (fun h => by obtain ⟨x,hx⟩ := h a; exact x.property hx)

/-- C. A suitable choice of the deleted cubic vertex always works. -/
theorem cubic_residual [DecidableEq V] [Nonempty V]
    (hc : ∀ v, G.degree v = 3) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V)) :
    ∃ v, ResidualSelection (G.induce {z | z ≠ v}) := by
  obtain ⟨v,hd,r,Mr,hs⟩ := TerminalChoice.cubic_eligible hc hf
  obtain ⟨x,_⟩ := Mr.moved
  let : Nonempty ↥({z : V | z ≠ v} : Set V) := ⟨x⟩
  exact ⟨v,residual_selection hd (free_delete hf v) (hbound.mono (smaller_delete v).le) Mr hs⟩

/-- R. No upper degree bound. Choose a as the terminal to test.
When blocked by a triangle, pass to its deletion. -/
theorem two_terminal_residual [DecidableEq V] {a b : V}
    (hf : ¬ HasDyadicCycle G) (hbound : OneDeficitBound (Fintype.card V))
    (hab : a ≠ b) (ha : G.degree a = 2) (hb : G.degree b = 2)
    (hd : ∀ z, z ≠ a → z ≠ b → 3 ≤ G.degree z)
    (hn : ∀ z, G.Adj a z → ¬ G.Adj b z) :
    (TerminalChoice.clearAt G a ∧ ResidualSelection G) ∨
      (¬ TerminalChoice.clearAt G a ∧ ResidualSelection (G.induce {z | z ≠ a})) := by
  let : Nonempty V := ⟨a⟩
  let : Nonempty ↥({z : V | z ≠ a} : Set V) := ⟨⟨b,hab.symm⟩⟩
  rcases TerminalChoice.two_terminal_eligible hf hab ha hb hd hn with
    ⟨h,hm,r,Mr,hs⟩ | ⟨h,hm,hsmall | ⟨r,Mr,hs,_⟩⟩
  · exact .inl ⟨h,residual_selection hm hf hbound Mr hs⟩
  · exact (free_delete hf a (hbound _ _ (smaller_delete a) hsmall)).elim
  · exact .inr ⟨h,residual_selection hm (free_delete hf a)
      (hbound.mono (smaller_delete a).le) Mr hs⟩

end Erdos64
