module

public import Erdos64.TerminalCut

/-!
# Opening a dyadic cycle at a deleted root

If the induced graph away from a root is dyadic-free, a dyadic cycle in
the full graph yields a simple path in that induced graph between two
distinct neighbors of the root.
-/

@[expose] public section

namespace Erdos64

open SimpleGraph

private theorem length_induce {V : Type} {G : SimpleGraph V} {a b : V} {S : Set V}
    (p : G.Walk a b) (hs : ∀ z ∈ p.support, z ∈ S) : (p.induce S hs).length = p.length :=
  (Walk.length_map (Embedding.induce S).toHom _).symm.trans
    (congrArg Walk.length (p.map_induce hs))

/-- Open a dyadic cycle at the root and keep the path in the actual
induced graph. No degree assumptions are needed. -/
theorem terminal_opening {V : Type} {B : SimpleGraph V} (r : V)
    (hB : HasDyadicCycle B) (free : ¬ HasDyadicCycle (B.induce {v | v ≠ r})) :
    ∃ (k : ℕ) (x y : {v : V // v ≠ r}) (p : (B.induce {v | v ≠ r}).Walk x y),
      2 ≤ k ∧ B.Adj r x.val ∧ B.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  classical
  let S := {v : V | v ≠ r}
  let e := (Embedding.induce (G := B) S).toHom
  obtain ⟨k,v,p,hk,hp,hl⟩ := hB
  have hr : r ∈ p.support := by
    by_contra h
    have hs : ∀ z ∈ p.support, z ∈ S := fun z hz he => h (he ▸ hz)
    refine free ⟨k,_,p.induce S hs,hk,Walk.IsCycle.of_map (f := e) ?_,?_⟩
    · exact (p.map_induce (s := S) hs).symm ▸ hp
    · exact (length_induce p hs).trans hl
  let c := p.rotate r hr
  have hc : c.IsCycle := hp.rotate hr
  have hlen : c.length = 2^k := (p.length_rotate _ _).trans hl
  let t := c.tail.reverse
  have ht : t.IsPath := hc.isPath_tail.reverse
  have htlen : t.length = c.length - 1 := by simp [t]
  have hg := hc.three_le_length
  have hn : ¬ t.Nil := fun h => by have := h.length_eq_zero; omega
  have he : r ∉ t.tail.support := by
    rw [t.support_tail_of_not_nil hn]
    have h := ht.support_nodup
    rw [← t.cons_tail_support,List.nodup_cons] at h
    exact h.1
  have hs : ∀ z ∈ t.tail.support, z ∈ S := fun z hz h => he (h ▸ hz)
  have hxy : t.snd ≠ c.snd := by
    intro h
    have h0 := (ht.tail.nil_iff_eq.mpr h).length_eq_zero
    rw [t.length_tail] at h0
    omega
  refine ⟨k,_,_,t.tail.induce S hs,hk,t.adj_snd hn,c.adj_snd hc.not_nil,
    fun h => hxy (congrArg Subtype.val h), Walk.IsPath.of_map (f := e) ?_,?_⟩
  · exact (t.tail.map_induce (s := S) hs).symm ▸ ht.tail
  · rw [length_induce, t.length_tail]
    omega

end Erdos64
