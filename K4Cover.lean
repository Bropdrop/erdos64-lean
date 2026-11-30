module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Tactic
public import CycleTransfer

@[expose] public section

/-!
# Arbitrary permutation covers of K₄ and the external finite cubic bound

This module proves that the contracted graph is an actual simple cubic graph.
Edge permutations need not commute and the cover need not be connected.
The published finite-graph theorem is represented by `CubicBound48`, an explicit
hypothesis.  It is not asserted as an axiom or supplied with a placeholder proof.
-/

namespace Erdos64

/-- A dyadic simple cycle, using Mathlib's actual graph walks. -/
def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (v : V) (c : G.Walk v v),
    2 ≤ k ∧ c.IsCycle ∧ c.length = 2 ^ k

/-- The cubic order-48 clause of the external finite-computation theorem.
Nonemptiness prevents the empty, vacuously cubic graph from entering the claim.
No connectivity or girth hypothesis is imposed.

Published source: Guillaume Ducoffe and Bogdan Dumitru, "Towards a more structured
search for Erdős-Gyárfás counter-examples", arXiv:2609.28594v1, Theorem 5.1,
https://arxiv.org/html/2609.28594v1.  This records the published cubic-graph
clause for nonempty graphs of order at most 48.  The external finite
computation has not been translated into a Lean proof in this project. -/
def CubicBound48 : Prop :=
  ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V)
    [DecidableRel G.Adj],
    Fintype.card V ≤ 48 →
    (∀ v, G.degree v = 3) →
    HasDyadicCycle G

/-- An injective enumeration of a simple cycle cannot exceed the vertex count. -/
theorem sequence_length_le_card {V : Type*} [Fintype V] {G : SimpleGraph V}
    {n : ℕ} (C : CycleSequence G.Adj n) : n ≤ Fintype.card V := by
  have hinj : Function.Injective (fun i : Fin n => C.vertex i.val) := by
    intro i j h
    exact Fin.ext (C.vertex_injective i.isLt j.isLt h)
  simpa using Fintype.card_le_of_injective (fun i : Fin n => C.vertex i.val) hinj

/-- Generic interface for applying the external bound to a contracted graph. -/
theorem sequence_of_cubic_bound (bound : CubicBound48) {V : Type}
    [Fintype V] [Nonempty V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hcard : Fintype.card V ≤ 48) (hcubic : ∀ v, G.degree v = 3) :
    ∃ k, 2 ≤ k ∧ Nonempty (CycleSequence G.Adj (2 ^ k)) := by
  obtain ⟨k, v, c, hk, hc, hlength⟩ := bound V G hcard hcubic
  refine ⟨k, hk, ?_⟩
  have C := CycleSequence.ofWalk c hc
  rw [hlength] at C
  exact ⟨C⟩

/-- The same interface records the exact order bound on the cycle length. -/
theorem boundedSequence_of_cubic_bound (bound : CubicBound48) {V : Type}
    [Fintype V] [Nonempty V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (hcard : Fintype.card V ≤ 48) (hcubic : ∀ v, G.degree v = 3) :
    ∃ k, 2 ≤ k ∧ 2 ^ k ≤ Fintype.card V ∧
      Nonempty (CycleSequence G.Adj (2 ^ k)) := by
  obtain ⟨k, hk, ⟨C⟩⟩ := sequence_of_cubic_bound bound G hcard hcubic
  exact ⟨k, hk, sequence_length_le_card C, ⟨C⟩⟩

namespace K4Cover

/-- Reversing an oriented base edge reverses its sheet transport. -/
structure Labels (d : ℕ) where
  perm : Fin 4 → Fin 4 → Equiv.Perm (Fin d)
  inverse : ∀ a b, perm b a = (perm a b).symm

/-- Specify the transport only in the increasing orientation of each pair.
The decreasing orientation is its inverse; diagonal labels are the identity. -/
def Labels.ofForward {d : ℕ}
    (T : Fin 4 → Fin 4 → Equiv.Perm (Fin d)) : Labels d where
  perm a b := if a < b then T a b else if b < a then (T b a).symm else Equiv.refl _
  inverse a b := by
    by_cases hab : a < b
    · have hba : ¬ b < a := by omega
      simp [hab, hba]
    · by_cases hba : b < a
      · simp [hab, hba]
      · simp [hab, hba]

@[simp] theorem Labels.ofForward_perm_of_lt {d : ℕ}
    (T : Fin 4 → Fin 4 → Equiv.Perm (Fin d)) {a b : Fin 4} (h : a < b) :
    (Labels.ofForward T).perm a b = T a b := by simp [Labels.ofForward, h]

@[simp] theorem Labels.ofForward_perm_of_gt {d : ℕ}
    (T : Fin 4 → Fin 4 → Equiv.Perm (Fin d)) {a b : Fin 4} (h : b < a) :
    (Labels.ofForward T).perm a b = (T b a).symm := by
  have h' : ¬ a < b := by omega
  simp [Labels.ofForward, h, h']

/-- The contraction of an arbitrary cover of a uniform K₄ subdivision.
Distinct branch colors exclude loops; each target color determines one neighbor. -/
def graph {d : ℕ} (σ : Labels d) : SimpleGraph (Fin 4 × Fin d) where
  Adj u v := u.1 ≠ v.1 ∧ σ.perm u.1 v.1 u.2 = v.2
  symm := ⟨by
    intro u v h
    refine ⟨Ne.symm h.1, ?_⟩
    rw [σ.inverse, ← h.2]
    exact (σ.perm u.1 v.1).symm_apply_apply u.2⟩
  loopless := ⟨by
    intro v h
    exact h.1 rfl⟩

instance graphDecidable {d : ℕ} (σ : Labels d) : DecidableRel (graph σ).Adj :=
  fun u v => inferInstanceAs (Decidable (u.1 ≠ v.1 ∧ σ.perm u.1 v.1 u.2 = v.2))

@[simp] theorem graph_adj {d : ℕ} (σ : Labels d) (u v : Fin 4 × Fin d) :
    (graph σ).Adj u v ↔ u.1 ≠ v.1 ∧ σ.perm u.1 v.1 u.2 = v.2 := Iff.rfl

/-- Neighbors are in bijection with the three other branch colors. -/
def neighborEquiv {d : ℕ} (σ : Labels d) (v : Fin 4 × Fin d) :
    (graph σ).neighborSet v ≃ {a : Fin 4 // a ≠ v.1} where
  toFun w := ⟨w.val.1, Ne.symm w.property.1⟩
  invFun a := ⟨(a.val, σ.perm v.1 a.val v.2), ⟨Ne.symm a.property, rfl⟩⟩
  left_inv := by
    intro w
    apply Subtype.ext
    exact Prod.ext rfl w.property.2
  right_inv := by
    intro a
    rfl

/-- Every vertex has degree three, even when the permutation labels do not commute. -/
theorem degree_eq_three {d : ℕ} (σ : Labels d) (v : Fin 4 × Fin d) :
    (graph σ).degree v = 3 := by
  rw [← SimpleGraph.card_neighborSet_eq_degree,
    Fintype.card_congr (neighborEquiv σ v)]
  simp [Fintype.card_subtype_compl]

theorem cubic {d : ℕ} (σ : Labels d) : (graph σ).IsRegularOfDegree 3 :=
  degree_eq_three σ

@[simp] theorem card_vertices (d : ℕ) :
    Fintype.card (Fin 4 × Fin d) = 4 * d := by simp

/-- Covers on at most twelve sheets meet the external cubic order bound. -/
theorem hasDyadicCycle_of_small (bound : CubicBound48) {d : ℕ}
    (hd : 1 ≤ d) (hd12 : d ≤ 12) (σ : Labels d) :
    HasDyadicCycle (graph σ) := by
  let : Nonempty (Fin 4 × Fin d) := ⟨(0, ⟨0, by omega⟩)⟩
  apply bound (Fin 4 × Fin d) (graph σ)
  · rw [card_vertices]
    omega
  · exact degree_eq_three σ

/-- The requested eight-sheet instance.  The finite-graph bound is visible
in the statement and is the only external mathematical hypothesis. -/
theorem eight_sheet_hasDyadicCycle (bound : CubicBound48) (σ : Labels 8) :
    HasDyadicCycle (graph σ) :=
  hasDyadicCycle_of_small bound (by decide) (by decide) σ

/-- Convert the actual Mathlib cycle into the sequence interface used by
the proved uniform-path expansion theorem. -/
theorem hasCycleSequence_of_small (bound : CubicBound48) {d : ℕ}
    (hd : 1 ≤ d) (hd12 : d ≤ 12) (σ : Labels d) :
    ∃ k, 2 ≤ k ∧ Nonempty (CycleSequence (graph σ).Adj (2 ^ k)) := by
  obtain ⟨k, v, c, hk, hc, hlength⟩ := hasDyadicCycle_of_small bound hd hd12 σ
  refine ⟨k, hk, ?_⟩
  have C := CycleSequence.ofWalk c hc
  rw [hlength] at C
  exact ⟨C⟩

end K4Cover
end Erdos64
