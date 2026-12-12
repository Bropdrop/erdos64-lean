module

public import Erdos64.TerminalDeficit
public import Erdos64.MatchingObstruction

/-!
# Compulsory cycle witnesses after terminal selection

The bound used here quantifies over all smaller graphs with total deficit
at most one. A matching saving all but at most one unit of deficit makes
the quotient eligible. A dyadic cycle there then forces a simple cycle
with exactly the selected-edge count in the original graph. The same
condition persists when the matching is enlarged.
-/

@[expose] public section

namespace Erdos64

/-- Every nonempty simple graph of order strictly below n and total
shortfall from degree three at most one has a dyadic simple cycle.
This is the minimality hypothesis on the comparison graphs. -/
def OneDeficitBound (n : ℕ) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    Fintype.card U < n → degreeDeficit H ≤ 1 → HasDyadicCycle H

theorem OneDeficitBound.mono {m n : ℕ} (h : OneDeficitBound n) (hmn : m ≤ n) :
    OneDeficitBound m := by
  intro U _ _ H _ hU
  exact h U H (hU.trans_le hmn)

variable {V : Type} [Fintype V] {r f : V → V}

/-- Preserving every moved pair of r cannot lose a terminal edge. -/
theorem terminalEdges_mono (G : SimpleGraph V) [DecidableRel G.Adj]
    (hext : ∀ x, r x ≠ x → f x = r x) : terminalEdges G r ⊆ terminalEdges G f := by
  intro e he
  obtain ⟨x,⟨hdeg,hm⟩,rfl⟩ := mem_terminalEdges_iff.mp he
  have hx := hext x hm
  exact mem_terminalEdges_iff.mpr ⟨x, ⟨hdeg, by rwa [hx]⟩, by rw [hx]⟩

namespace AdmissibleMatching

variable {G : SimpleGraph V} [DecidableRel G.Adj]

/-- An eligible matching forces a dyadic cycle in its actual quotient.
Strict decrease of order uses nonemptiness of the matching. -/
theorem terminal_quotient_cycle (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    (hsave : degreeDeficit G ≤ (terminalEdges G f).card + 1)
    {W : Type} [Fintype W] [Nonempty W] {π : V → W} (hs : Function.Surjective π)
    (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) : HasDyadicCycle (G.map π) := by
  classical
  have hsmall : Fintype.card W < Fintype.card V := by
    apply Fintype.card_lt_of_surjective_not_injective π hs
    obtain ⟨x,hx⟩ := M.moved
    exact fun h => hx (h ((hπ _ _).mpr (.inr (M.inv x))))
  apply hbound W (G.map π) hsmall
  have he := M.quotient_deficit hd hf hs hπ
  omega

variable [Nonempty V]

/-- The original graph has a simple cycle with positive dyadic gap,
exactly that many matching edges and no additional matching chord. -/
theorem terminal_gap (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    (hsave : degreeDeficit G ≤ (terminalEdges G f).card + 1) :
    ∃ n, ∃ C : CycleSequence G.Adj n, GapWitness f C := by
  classical
  obtain ⟨W,π,hs,hπ⟩ := M.projection
  let : Fintype W := Fintype.ofSurjective π hs
  let : Nonempty W := Nonempty.map π inferInstance
  have hedge (u v : W) (huv : (G.map π).Adj u v) : ∃ x y, π x = u ∧ π y = v ∧ G.Adj x y := by
    obtain ⟨x,y,hxy,hx,hy⟩ := ((SimpleGraph.map_adj' π G u v).mp huv).2
    exact ⟨x,y,hx,hy,hxy⟩
  obtain ⟨k,v,p,hk,hp,hl⟩ := M.terminal_quotient_cycle hd hf hbound hsave hs hπ
  obtain ⟨n,C,hC,_⟩ := M.lift_gap hf hπ hedge (CycleSequence.ofWalk p hp) hk hl
  exact ⟨n,C,hC⟩

/-- A preselection that suffices for the deficit test works for all of
its admissible extensions. The gap must match the entire selection. -/
theorem terminal_gap_of_extension (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    (hsave : degreeDeficit G ≤ (terminalEdges G r).card + 1)
    (hext : ∀ x, r x ≠ x → f x = r x) :
    ∃ n, ∃ C : CycleSequence G.Adj n, GapWitness f C :=
  M.terminal_gap hd hf hbound
    (hsave.trans (Nat.succ_le_succ (Finset.card_le_card (terminalEdges_mono G hext))))

/-- A Mathlib simple cycle in the original graph with the exact count
of distinct, unoriented matching edges. -/
theorem terminal_cycle_gap (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    (hsave : degreeDeficit G ≤ (terminalEdges G f).card + 1) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ 4 ≤ p.length ∧
      0 < dyadicGap p.length ∧ (matchedEdges f p).card = dyadicGap p.length := by
  obtain ⟨n,C,h4,hpos,he,_⟩ := M.terminal_gap hd hf hbound hsave
  obtain ⟨v,p,hp,hl,hc⟩ := selectedSteps_exists_isCycle C M.inv
  exact ⟨v,p,hp,hl.symm ▸ h4,hl.symm ▸ hpos,(hc.trans he).trans (congrArg _ hl.symm)⟩

/-- A matching cut forces an even gap of at least two. -/
theorem terminal_even_gap (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    (hsave : degreeDeficit G ≤ (terminalEdges G f).card + 1)
    (side : V → Bool) (hcut : ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y)) :
    ∃ n, ∃ C : CycleSequence G.Adj n,
      GapWitness f C ∧ Even n ∧ Even (dyadicGap n) ∧ 2 ≤ dyadicGap n := by
  obtain ⟨n,C,hC⟩ := M.terminal_gap hd hf hbound hsave
  exact ⟨n,C,hC,hC.even_of_cut side hcut⟩

/-- The full parity and matching count on the same Mathlib simple cycle. -/
theorem terminal_even_cycle_gap (M : AdmissibleMatching G f)
    (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    (hsave : degreeDeficit G ≤ (terminalEdges G f).card + 1)
    (side : V → Bool) (hcut : ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y)) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ 4 ≤ p.length ∧ Even p.length ∧
      Even (dyadicGap p.length) ∧ 2 ≤ dyadicGap p.length ∧
      (matchedEdges f p).card = dyadicGap p.length := by
  obtain ⟨n,C,hC,hn,he,hl⟩ := M.terminal_even_gap hd hf hbound hsave side hcut
  obtain ⟨v,p,hp,hlen,hc⟩ := selectedSteps_exists_isCycle C M.inv
  refine ⟨v,p,hp,?_⟩
  rw [hlen,hc]
  exact ⟨hC.1,hn,he,hl,hC.2.2.1⟩

end AdmissibleMatching
end Erdos64
