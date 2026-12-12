module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-! Mathlib-only statement for local cycle transfer and terminal paths. -/
@[expose] public section
namespace Erdos64

universe u
structure CycleSequence {V : Type u} (E : V → V → Prop) (n : ℕ) where
  length_ge : 3 ≤ n
  vertex : ℕ → V
  vertex_injective : ∀ {i j}, i < n → j < n → vertex i = vertex j → i = j
  adjacent : ∀ i, i < n → E (vertex i) (vertex ((i + 1) % n))

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

def degreeDeficit {V : Type} [Fintype V] (H : SimpleGraph V) [DecidableRel H.Adj] : ℕ :=
  ∑ v, (3 - H.degree v)

def OneDeficitBound (n : ℕ) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    Fintype.card U < n → degreeDeficit H ≤ 1 → HasDyadicCycle H

variable {V W : Type}

structure TurnExpansion (G : SimpleGraph V) (Q : SimpleGraph W) where
  proj : V → W
  port : W → W → W → V
  loc : ∀ i j k, Q.Adj i j → Q.Adj j k → i ≠ k → proj (port i j k) = j
  inside : ∀ i j k, Q.Adj i j → Q.Adj j k → i ≠ k → G.Adj (port i j k) (port k j i)
  cross : ∀ i j k l, Q.Adj i j → Q.Adj j k → Q.Adj k l → i ≠ k → j ≠ l →
    G.Adj (port i j k) (port l k j)

structure DetourExpansion (G : SimpleGraph V) (Q : SimpleGraph W) where
  proj : V → W
  port : W → W → V
  loc : ∀ i j, Q.Adj i j → proj (port i j) = i
  cross : ∀ i j, Q.Adj i j → G.Adj (port i j) (port j i)
  routes : ∀ i j k, Q.Adj i j → Q.Adj j k → i ≠ k → port j i ≠ port j k →
    G.Adj (port j i) (port j k) ∧
      ∃ z, proj z = j ∧ G.Adj (port j i) z ∧ G.Adj z (port j k)
  separate : ∀ i j k l, Q.Adj i j → Q.Adj j k → Q.Adj k l → i ≠ k → j ≠ l →
    port j i ≠ port j k ∨ port k j ≠ port k l

theorem TurnExpansion.exists_isCycle {G : SimpleGraph V} {Q : SimpleGraph W}
    (E : TurnExpansion G Q) {n : ℕ} (C : CycleSequence Q.Adj n) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = n * 2 := by
  sorry

theorem DetourExpansion.exists_isCycle {G : SimpleGraph V} {Q : SimpleGraph W}
    (E : DetourExpansion G Q) {n : ℕ} (C : CycleSequence Q.Adj n) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = n * 2 := by
  sorry

def TriangleFibers (G : SimpleGraph V) (π : V → W) : Prop :=
  ∀ a b, π a = π b → a ≠ b → G.Adj a b ∧
    ∃ c, π c = π a ∧ G.Adj a c ∧ G.Adj c b

def branchesAt (G : SimpleGraph V) (π : V → W) (a : V) : Prop :=
  ∃ b c, G.Adj a b ∧ G.Adj a c ∧ π a ≠ π b ∧ π a ≠ π c ∧ π b ≠ π c

def separatedBranches (G : SimpleGraph V) (π : V → W) : Prop :=
  ∀ a b, G.Adj a b → π a ≠ π b → ¬(branchesAt G π a ∧ branchesAt G π b)

variable {G : SimpleGraph V} {π : V → W}

theorem triangle_transfer [Nonempty V] (fibres : TriangleFibers G π)
    (sep : separatedBranches G π) (cycle : HasDyadicCycle (G.map π)) :
    HasDyadicCycle G := by
  sorry

theorem triangle_reduction [Fintype V] [Fintype W] [Nonempty V] [DecidableEq W]
    [DecidableRel G.Adj] (bound : OneDeficitBound (Fintype.card V)) (low : degreeDeficit G ≤ 1)
    (onto : Function.Surjective π) (nontrivial : ¬Function.Injective π)
    (size : ∀ c, (Finset.univ.filter fun x => π x = c).card ≤ 3)
    (fibres : TriangleFibers G π) (sep : separatedBranches G π) : HasDyadicCycle G := by
  sorry

theorem triangle_terminal_path [Fintype V] [Fintype W] [Nonempty V] [DecidableEq W]
    [DecidableRel G.Adj] (bound : OneDeficitBound (Fintype.card V)) (low : degreeDeficit G ≤ 1)
    (onto : Function.Surjective π) (nontrivial : ¬Function.Injective π)
    (size : ∀ c, (Finset.univ.filter fun x => π x = c).card ≤ 3)
    (fibres : TriangleFibers G π) (sep : separatedBranches G π)
    (r : V) (free : ¬HasDyadicCycle (G.induce {x | x ≠ r})) :
    ∃ (k : ℕ) (x y : {a : V // a ≠ r}) (p : (G.induce {a | a ≠ r}).Walk x y),
      2 ≤ k ∧ G.Adj r x.val ∧ G.Adj r y.val ∧ x ≠ y ∧ p.IsPath ∧ p.length + 2 = 2^k := by
  sorry

end Erdos64
