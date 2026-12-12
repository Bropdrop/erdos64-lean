module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Nat.Log
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Independent Mathlib-only statement. No solution imports this file. -/
@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

def CounterexampleOrderMinimal {V : Type} [Fintype V] (_G : SimpleGraph V) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    3 ≤ H.minDegree → ¬ HasDyadicCycle H → Fintype.card V ≤ Fintype.card U

def degreeDeficit {V : Type} [Fintype V] (H : SimpleGraph V) [DecidableRel H.Adj] : ℕ :=
  ∑ v, (3 - H.degree v)

def OneDeficitBound (n : ℕ) : Prop :=
  ∀ (W : Type) [Fintype W] [Nonempty W] (H : SimpleGraph W) [DecidableRel H.Adj],
    Fintype.card W < n → degreeDeficit H ≤ 1 → HasDyadicCycle H

universe u

structure CycleSequence {V : Type u} (E : V → V → Prop) (n : ℕ) where
  length_ge : 3 ≤ n
  vertex : ℕ → V
  vertex_injective : ∀ {i j}, i < n → j < n → vertex i = vertex j → i = j
  adjacent : ∀ i, i < n → E (vertex i) (vertex ((i+1)%n))

structure AdmissibleMatching {V : Type} (G : SimpleGraph V) (f : V → V) : Prop where
  inv : Function.Involutive f
  edge : ∀ v, f v ≠ v → G.Adj v (f v)
  triangle : ∀ v, f v ≠ v → ∀ w, G.Adj v w → ¬ G.Adj (f v) w
  moved : ∃ v, f v ≠ v

def dyadicGap (n : ℕ) : ℕ := n - 2 ^ Nat.log 2 n

variable {V : Type}

noncomputable def matchedEdges (f : V → V) {G : SimpleGraph V} {u v : V}
    (p : G.Walk u v) : Finset (Sym2 V) := by
  classical
  exact p.edges.toFinset.filter (fun e => ∃ x, f x ≠ x ∧ s(x, f x) = e)

noncomputable def selectedSteps (f : V → V) {n : ℕ} {G : SimpleGraph V}
    (C : CycleSequence G.Adj n) : ℕ := by
  classical
  exact ((Finset.range n).filter (fun i => f (C.vertex i) = C.vertex ((i+1)%n))).card

def NoMatchingChord {G : SimpleGraph V} (f : V → V) {n : ℕ} (C : CycleSequence G.Adj n) : Prop :=
  ∀ i j, i < j → j < n → f (C.vertex i) = C.vertex j → j = i+1

def GapWitness {G : SimpleGraph V} (f : V → V) {n : ℕ} (C : CycleSequence G.Adj n) : Prop :=
  4 ≤ n ∧ 0 < dyadicGap n ∧ selectedSteps f C = dyadicGap n ∧ NoMatchingChord f C

noncomputable def terminalEdges [Fintype V] (G : SimpleGraph V)
    [DecidableRel G.Adj] (f : V → V) : Finset (Sym2 V) := by
  classical
  exact (Finset.univ.filter fun v => G.degree v = 2 ∧ f v ≠ v).image fun v => s(v,f v)

def matchingPairs [Fintype V] [DecidableEq V] (f : V → V) : Finset (Sym2 V) :=
  (Finset.univ.filter fun v => f v ≠ v).image fun v => s(v,f v)

namespace AdmissibleMatching

noncomputable def restrict (f : V → V) (S : Finset (Sym2 V)) (v : V) : V := by
  classical
  exact if s(v,f v) ∈ S then f v else v

def inPool (f : V → V) (U : Finset (Sym2 V)) : Prop :=
  ∀ e ∈ U, ∃ v, f v ≠ v ∧ s(v,f v) = e

def touches {G : SimpleGraph V} {n : ℕ} (C : CycleSequence G.Adj n) (e : Sym2 V) : Prop :=
  ∃ p q, p < n ∧ q < n ∧ p ≠ q ∧ s(C.vertex p,C.vertex q) = e

def inherited (H : SimpleGraph V) (f : V → V) (A X : Finset (Sym2 V)) : Prop :=
  ∀ n, ∀ C : CycleSequence H.Adj n, GapWitness (restrict f X) C → GapWitness (restrict f A) C

def captures (H : SimpleGraph V) (f : V → V) (A T Y : Finset (Sym2 V)) : Prop :=
  ∀ e ∈ T, ∃ n, ∃ C : CycleSequence H.Adj n,
    GapWitness (restrict f Y) C ∧ ¬ GapWitness (restrict f A) C ∧ touches C e

def jointCondition [DecidableEq V] (H : SimpleGraph V) (f : V → V)
    (A U : Finset (Sym2 V)) : Prop :=
  ∃ X, A ⊆ X ∧ X ⊆ U ∧ inherited H f A X ∧
    (∃ n, ∃ C : CycleSequence H.Adj n,
      GapWitness (restrict f A) C ∧ GapWitness (restrict f X) C ∧
      ∀ e ∈ X \ A, ¬ touches C e) ∧
    (∀ T ⊆ U \ X, T.Nonempty → ∃ Y ⊆ T, Y.Nonempty ∧ captures H f A T (X ∪ Y))

theorem ordinary_capture {H : SimpleGraph V} {m : V → V} [DecidableEq V] [Fintype V]
    [Nonempty V] [DecidableRel H.Adj] (M : AdmissibleMatching H m)
    (degree : 3 ≤ H.minDegree) (free : ¬ HasDyadicCycle H) (minimum : CounterexampleOrderMinimal H)
    {U : Finset (Sym2 V)} (hne : U.Nonempty) (sub : inPool m U) :
    ∃ Y ⊆ U, Y.Nonempty ∧ ∀ e ∈ U, ∃ n, ∃ C : CycleSequence H.Adj n,
      GapWitness (restrict m Y) C ∧ touches C e := by
  sorry

theorem escape_of_not_joint {H : SimpleGraph V} {m : V → V} [DecidableEq V]
    (M : AdmissibleMatching H m) {A U : Finset (Sym2 V)} (hne : A.Nonempty)
    (sub : A ⊆ U) (legal : inPool m U) (fail : ¬jointCondition H m A U) :
    ∃ X, A ⊆ X ∧ X ⊆ U ∧ AdmissibleMatching H (restrict m X) ∧
      ∀ n, ∀ C : CycleSequence H.Adj n, ¬GapWitness (restrict m X) C := by
  sorry

theorem even_after_deletion {W : Type} [Fintype V] [Fintype W] [Nonempty V]
    {G H : SimpleGraph V} {m : V → V} {q : V → W} (M : AdmissibleMatching G m)
    (free : ¬HasDyadicCycle G) (bound : OneDeficitBound (Fintype.card V))
    (sub : H ≤ G) (retain : ∀ v, m v ≠ v → H.Adj v (m v))
    (onto : Function.Surjective q) (classes : ∀ x y, q x = q y ↔ x = y ∨ m x = y)
    [DecidableRel (H.map q).Adj] (small : degreeDeficit (H.map q) ≤ 1)
    (color : V → Bool) (cut : ∀ x y, G.Adj x y → (m x = y ↔ color x ≠ color y)) :
    ∃ n, ∃ C : CycleSequence H.Adj n,
      GapWitness m C ∧ Even n ∧ Even (dyadicGap n) ∧ 2 ≤ dyadicGap n := by
  sorry

end AdmissibleMatching

def TerminalChoice.clearAt (G : SimpleGraph V) (a : V) : Prop :=
  ∀ x y, G.Adj a x → G.Adj a y → ¬ G.Adj x y

def ResidualSelection [Fintype V] [DecidableEq V] (H : SimpleGraph V) [DecidableRel H.Adj] : Prop :=
  ∃ g, AdmissibleMatching H g ∧ degreeDeficit H ≤ (terminalEdges H g).card + 1 ∧
    ∀ f, AdmissibleMatching H f → (∀ v, g v ≠ v → f v = g v) →
      (∃ v, ∃ p : H.Walk v v, p.IsCycle ∧ 4 ≤ p.length ∧ 0 < dyadicGap p.length ∧
        (matchedEdges f p).card = dyadicGap p.length) ∧
      AdmissibleMatching.jointCondition H f (matchingPairs g) (matchingPairs f)

theorem cubic_residual [Fintype V] {B : SimpleGraph V} [DecidableRel B.Adj]
    [DecidableEq V] [Nonempty V] (hc : ∀ v, B.degree v = 3)
    (free : ¬ HasDyadicCycle B) (minimum : OneDeficitBound (Fintype.card V)) :
    ∃ r, ResidualSelection (B.induce {v | v ≠ r}) := by
  sorry

theorem two_terminal_residual [Fintype V] {K : SimpleGraph V} [DecidableRel K.Adj]
    [DecidableEq V] {x y : V} (free : ¬ HasDyadicCycle K)
    (minimum : OneDeficitBound (Fintype.card V)) (hne : x ≠ y)
    (hx : K.degree x = 2) (hy : K.degree y = 2)
    (other : ∀ v, v ≠ x → v ≠ y → 3 ≤ K.degree v)
    (sep : ∀ w, K.Adj x w → ¬ K.Adj y w) :
    (TerminalChoice.clearAt K x ∧ ResidualSelection K) ∨
      (¬ TerminalChoice.clearAt K x ∧ ResidualSelection (K.induce {v | v ≠ x})) := by
  sorry

end Erdos64
