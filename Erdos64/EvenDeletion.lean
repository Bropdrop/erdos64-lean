module

public import Erdos64.TerminalCut

/-!
# Simultaneous edge deletions at a matching cut

A spanning subgraph keeps the matching edges and any chosen subset of
the other edges. Eligibility is tested on the actual remaining quotient.
There is no lower degree requirement on the retained graph itself.
-/

@[expose] public section

namespace Erdos64.AdmissibleMatching

variable {V W : Type} [Fintype V] [Fintype W] [Nonempty V]
  {G H : SimpleGraph V} {f : V → V} {π : V → W}

/-- In a smaller eligible quotient, arbitrary deletions of nonmatching
edges cannot simultaneously meet every witness. -/
theorem retained_gap (M : AdmissibleMatching G f) (hf : ¬ HasDyadicCycle G)
    (hb : OneDeficitBound (Fintype.card V))
    (sub : H ≤ G) (keep : ∀ x, f x ≠ x → H.Adj x (f x))
    (hs : Function.Surjective π) (hp : ∀ x y, π x = π y ↔ x = y ∨ f x = y)
    [DecidableRel (H.map π).Adj] (hd : degreeDeficit (H.map π) ≤ 1) :
    ∃ n, ∃ C : CycleSequence H.Adj n, GapWitness f C := by
  have small : Fintype.card W < Fintype.card V := by
    apply Fintype.card_lt_of_surjective_not_injective π hs
    obtain ⟨v,hv⟩ := M.moved
    exact fun hi => hv (hi ((hp _ _).mpr (.inr (M.inv v))))
  let : Nonempty W := Nonempty.map π inferInstance
  have N : AdmissibleMatching H f :=
    ⟨M.inv,keep,fun x hx z hz hw => M.triangle x hx z (sub hz) (sub hw),M.moved⟩
  have free : ¬ HasDyadicCycle H := by
    rintro ⟨k,x,p,hk,hc,hl⟩
    exact hf ⟨k,x,p.map (SimpleGraph.Hom.ofLE sub),hk,
      hc.map (show Function.Injective (SimpleGraph.Hom.ofLE sub) from fun _ _ e => e),
      by simpa using hl⟩
  have hedge (u v : W) (h : (H.map π).Adj u v) :
      ∃ x y, π x = u ∧ π y = v ∧ H.Adj x y := by
    obtain ⟨x,y,hxy,hx,hy⟩ := ((SimpleGraph.map_adj' π H u v).mp h).2
    exact ⟨x,y,hx,hy,hxy⟩
  obtain ⟨k,v,p,hk,hc,hl⟩ := hb W (H.map π) small hd
  obtain ⟨n,C,hC,_⟩ := N.lift_gap free hp hedge (CycleSequence.ofWalk p hc) hk hl
  exact ⟨n,C,hC⟩

/-- At a cut the surviving cycle and its positive gap are both even.
The gap counts the actual matching steps on that same simple cycle. -/
theorem even_after_deletion (M : AdmissibleMatching G f) (hf : ¬ HasDyadicCycle G)
    (hb : OneDeficitBound (Fintype.card V))
    (sub : H ≤ G) (keep : ∀ x, f x ≠ x → H.Adj x (f x))
    (hs : Function.Surjective π) (hp : ∀ x y, π x = π y ↔ x = y ∨ f x = y)
    [DecidableRel (H.map π).Adj] (hd : degreeDeficit (H.map π) ≤ 1)
    (side : V → Bool) (cut : ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y)) :
    ∃ n, ∃ C : CycleSequence H.Adj n,
      GapWitness f C ∧ Even n ∧ Even (dyadicGap n) ∧ 2 ≤ dyadicGap n := by
  obtain ⟨n,C,hC⟩ := M.retained_gap hf hb sub keep hs hp hd
  exact ⟨n,C,hC,hC.even_of_cut side fun x y h => cut x y (sub h)⟩

end Erdos64.AdmissibleMatching
