module

public import Mathlib.Combinatorics.SimpleGraph.Finite
public import Mathlib.Combinatorics.SimpleGraph.Paths
public import Mathlib.Data.Nat.Log
public import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/-!
Independent statement for simultaneous contraction. This challenge uses
only Mathlib. Its one placeholder is outside all solution dependencies.
-/

@[expose] public section
namespace Erdos64

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2^k

def CounterexampleOrderMinimal {V : Type} [Fintype V] (_G : SimpleGraph V) : Prop :=
  ∀ (U : Type) [Fintype U] [Nonempty U] (H : SimpleGraph U) [DecidableRel H.Adj],
    3 ≤ H.minDegree → ¬ HasDyadicCycle H → Fintype.card V ≤ Fintype.card U

structure AdmissibleMatching {V : Type} (G : SimpleGraph V) (f : V → V) : Prop where
  inv : Function.Involutive f
  edge : ∀ x, f x ≠ x → G.Adj x (f x)
  triangle : ∀ x, f x ≠ x → ∀ z, G.Adj x z → ¬ G.Adj (f x) z
  moved : ∃ x, f x ≠ x

noncomputable def matchedEdges {V : Type} (f : V → V) {G : SimpleGraph V} {u v : V}
    (p : G.Walk u v) : Finset (Sym2 V) := by
  classical
  exact p.edges.toFinset.filter (fun e => ∃ a, f a ≠ a ∧ s(a, f a) = e)

noncomputable def cutEdges {V : Type} {G : SimpleGraph V} (b : V → Bool)
    {u v : V} (p : G.Walk u v) : Finset (Sym2 V) := by
  classical
  exact p.edges.toFinset.filter (fun e => ∃ a c, s(a, c) = e ∧ b a ≠ b c)

def dyadicGap (n : ℕ) : ℕ := n - 2 ^ Nat.log 2 n

/-- In an order-minimal counterexample, test the same original graph
for each of the five requirements. In the last requirement each row
must belong to a single cycle, including all the cut counts. -/
theorem contraction_invariants {V : Type} {G : SimpleGraph V} [Fintype V] [Nonempty V]
    [DecidableRel G.Adj] (hd : 3 ≤ G.minDegree) (hf : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) :
    (∀ x y : V, x ≠ y → ∃ (k : ℕ) (p : G.Walk x y), 1 ≤ k ∧ p.IsPath ∧ p.length = 2 ^ k) ∧
    (∀ x y : V, x ≠ y → (∀ z, G.Adj x z → G.Adj y z → 4 ≤ G.degree z) →
      ∃ (k : ℕ) (p : G.Walk x y), 2 ≤ k ∧ p.IsPath ∧ p.length = 2 ^ k) ∧
    (∀ x : V, ∃ (k : ℕ) (p : G.Walk x x), 2 ≤ k ∧ p.IsCycle ∧ p.length = 2 ^ k + 2 ∧
      ∀ i, 2 ≤ i → i + 1 < p.length → ¬ G.Adj x (p.getVert i)) ∧
    (∀ f : V → V, AdmissibleMatching G f → ∃ (x : V) (p : G.Walk x x),
      p.IsCycle ∧ 4 ≤ p.length ∧ 0 < dyadicGap p.length ∧
      (matchedEdges f p).card = dyadicGap p.length) ∧
    (∀ (d : ℕ) (b : Fin d → V → Bool),
      (∀ i, ∃ x y, G.Adj x y ∧ b i x ≠ b i y) →
      (∀ i j x y z, G.Adj x y → b i x ≠ b i y →
        G.Adj x z → b j x ≠ b j z → i = j ∧ y = z) →
      ∃ r : Fin d → ℕ × (Fin d → ℕ), Function.Injective r ∧
        ∀ j, ∃ (T : Finset (Fin d)) (x : V) (p : G.Walk x x),
          T.card = j.val + 1 ∧ p.IsCycle ∧ 4 ≤ p.length ∧ Even p.length ∧
          2 ≤ dyadicGap p.length ∧
          r j = (dyadicGap p.length, fun i => (cutEdges (b i) p).card) ∧
          ∑ i ∈ T, (cutEdges (b i) p).card = dyadicGap p.length) := by
  sorry

end Erdos64
