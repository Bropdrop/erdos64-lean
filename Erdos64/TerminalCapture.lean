module

public import Erdos64.ResidualCapture
public import Erdos64.TerminalCut

/-!
# Simultaneous residual witnesses for terminal matchings

For some extension X all its witnesses are old, and one of them
survives. Every subpool of the remaining edges can be touched in its
entirety by new witnesses for one further extension. The pool may be
any matching outside triangles, subject only to the initial deficit test.
-/

@[expose] public section

namespace Erdos64.AdmissibleMatching
variable {V : Type} {G : SimpleGraph V} {f : V → V}

/-- The entire pool consists of matched pairs. -/
def inPool (f : V → V) (U : Finset (Sym2 V)) : Prop :=
  ∀ e ∈ U, ∃ x, f x ≠ x ∧ s(x,f x) = e

/-- A family compatible at the same extension, with an actual old
witness that avoids all the added edges. -/
def jointCondition [DecidableEq V] (G : SimpleGraph V) (f : V → V)
    (R U : Finset (Sym2 V)) : Prop :=
  ∃ X, R ⊆ X ∧ X ⊆ U ∧ inherited G f R X ∧
    (∃ n, ∃ C : CycleSequence G.Adj n,
      GapWitness (restrict f R) C ∧ GapWitness (restrict f X) C ∧
      ∀ e ∈ X \ R, ¬ touches C e) ∧
    (∀ T ⊆ U \ X, T.Nonempty → ∃ S ⊆ T, S.Nonempty ∧ captures G f R T (X ∪ S))

theorem joint_of_blocked [DecidableEq V] (M : AdmissibleMatching G f)
    {R U : Finset (Sym2 V)} (hru : R ⊆ U) (hu : inPool f U)
    (blocked : ∀ X, R ⊆ X → X ⊆ U →
      ∃ n, ∃ C : CycleSequence G.Adj n, GapWitness (restrict f X) C) :
    jointCondition G f R U := by
  obtain ⟨X,hr,hx,hi,cap⟩ := maximal_inherited G f R U hru
  obtain ⟨n,C,hc⟩ := blocked X hr hx
  have old := hi n C hc
  refine ⟨X,hr,hx,hi,⟨n,C,old,hc,?_⟩,cap⟩
  intro e he
  obtain ⟨hm,hn⟩ := Finset.mem_sdiff.mp he
  obtain ⟨x,_,rfl⟩ := hu e (hx hm)
  exact M.survivor_avoids hr old hc hm hn

theorem restrict_moved {R : Finset (Sym2 V)} (hr : R.Nonempty) (hp : inPool f R) :
    ∃ x, restrict f R x ≠ x := by
  obtain ⟨e,he⟩ := hr
  obtain ⟨x,hx,rfl⟩ := hp e he
  exact ⟨x, by rw [(restrict_ne hx.symm).mpr ⟨rfl,he⟩]; exact hx⟩

/-- A failure of joint compatibility yields one actual matching with
no witness. There are no degree or minimality assumptions in this direction. -/
theorem escape_of_not_joint [DecidableEq V] (M : AdmissibleMatching G f)
    {R U : Finset (Sym2 V)} (hr : R.Nonempty) (hru : R ⊆ U) (hu : inPool f U)
    (hn : ¬ jointCondition G f R U) :
    ∃ X, R ⊆ X ∧ X ⊆ U ∧ AdmissibleMatching G (restrict f X) ∧
      ∀ n, ∀ C : CycleSequence G.Adj n, ¬ GapWitness (restrict f X) C := by
  by_contra h
  apply hn
  apply M.joint_of_blocked hru hu
  intro X hX hx
  have hok := M.restrict_ok (restrict_moved (hr.mono hX) (fun e he => hu e (hx he)))
  by_contra! hall
  exact h ⟨X,hX,hx,hok,hall⟩

/-- In an ordinary order minimum there is a common selection for the
whole pool. Different edges may require different simple cycles, but
all those cycles work at the very same selection. -/
theorem ordinary_capture [DecidableEq V] [Fintype V] [Nonempty V] [DecidableRel G.Adj]
    (M : AdmissibleMatching G f) (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G)
    {U : Finset (Sym2 V)} (hne : U.Nonempty) (hu : inPool f U) :
    ∃ S ⊆ U, S.Nonempty ∧ ∀ e ∈ U, ∃ n, ∃ C : CycleSequence G.Adj n,
      GapWitness (restrict f S) C ∧ touches C e := by
  have miss (n : ℕ) (C : CycleSequence G.Adj n) : ¬ GapWitness (restrict f ∅) C := by
    intro h
    have hz : selectedSteps (restrict f ∅) C = 0 := by
      classical
      simp only [selectedSteps, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro i hi
      simp only [restrict, Finset.notMem_empty, ↓reduceIte]
      exact (C.adjacent _ (Finset.mem_range.mp hi)).ne
    exact h.2.1.ne (hz.symm.trans h.2.2.1)
  have start : inherited G f ∅ ∅ := fun _ _ => id
  have succ (S : Finset (Sym2 V)) (hs : S ⊆ U) (ht : S.Nonempty) :
      ¬ inherited G f ∅ (∅ ∪ S) := by
    rw [Finset.empty_union]
    intro hold
    obtain ⟨n,C,hc⟩ :=
      (M.restrict_ok (restrict_moved ht (fun _ he => hu _ (hs he)))).gap hd hf hmin
    exact miss n C (hold _ _ hc)
  obtain ⟨S,hs,hn,hcap⟩ := capture_cube start hne succ
  rw [Finset.empty_union] at hcap
  refine ⟨S,hs,hn,?_⟩
  intro e he
  obtain ⟨n,C,hc,_,ht⟩ := hcap _ he
  exact ⟨n,C,hc,ht⟩

/-- Terminal saturation forces joint compatibility on all residual
subpools. The comparison assumption concerns only smaller graphs. -/
theorem terminal_capture [DecidableEq V] [Fintype V] [Nonempty V] [DecidableRel G.Adj]
    (M : AdmissibleMatching G f) (hd : 2 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hbound : OneDeficitBound (Fintype.card V))
    {R U : Finset (Sym2 V)} (hr : R.Nonempty) (hru : R ⊆ U) (hu : inPool f U)
    (hsave : degreeDeficit G ≤ (terminalEdges G (restrict f R)).card + 1) :
    jointCondition G f R U := by
  apply M.joint_of_blocked hru hu
  intro X hX hx
  have hok := M.restrict_ok (restrict_moved (hr.mono hX) (fun e he => hu e (hx he)))
  exact hok.terminal_gap_of_extension hd hf hbound hsave (restrict_extends hX)

end Erdos64.AdmissibleMatching
