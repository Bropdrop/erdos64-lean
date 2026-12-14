module

public import Mathlib.Combinatorics.SimpleGraph.Matching

/-! Independent specification of the path packing bound for even selections. -/

@[expose] public section
namespace Erdos64
open SimpleGraph

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2 ^ k

variable {V : Type*} {G H : SimpleGraph V}

def activeComponents (H : SimpleGraph V) : Set H.ConnectedComponent :=
  H.connectedComponentMk '' H.support

def pathCapacity (G : SimpleGraph V) (k b : ℕ) : Prop :=
  ∀ n ≤ k, ∀ (s t : Fin n → V) (p : ∀ i, G.Walk (s i) (t i)),
    (∀ i, (p i).IsPath) →
    (∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support) →
    {v | ∃ i, v ∈ (p i).support}.ncard ≤ b

variable [Finite V]

theorem terminal_component_cycle (le : H ≤ G)
    (deg : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (ev : ∀ v, Even (H.neighborSet v).ncard)
    {C : H.ConnectedComponent} (used : C ∈ activeComponents H) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = C.supp.ncard ∧
      (∀ x, x ∈ p.support ↔ x ∈ C.supp) ∧ ∀ e ∈ p.edges, e ∈ H.edgeSet := by
  sorry

theorem terminal_component_dyadic (le : H ≤ G)
    (deg : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (ev : ∀ v, Even (H.neighborSet v).ncard)
    (C : H.ConnectedComponent) (e : ℕ) (he : 2 ≤ e)
    (size : C.supp.ncard = 2 ^ e) : HasDyadicCycle G := by
  sorry

theorem terminal_path_packing (le : H ≤ G)
    (deg : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (ev : ∀ v, Even (H.neighborSet v).ncard) :
    ∃ (s t : Fin (activeComponents H).ncard → V) (p : ∀ i, G.Walk (s i) (t i)),
      (∀ i, (p i).IsPath) ∧
      (∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support) ∧
      (∀ i, ∀ e ∈ (p i).edges, e ∈ H.edgeSet) ∧
      {v | ∃ i, v ∈ (p i).support} = H.support ∧
      {v | ∃ i, v ∈ (p i).support}.ncard = H.edgeSet.ncard := by
  sorry

theorem terminal_many_components (le : H ≤ G)
    (deg : ∀ v, (H.neighborSet v).ncard ≤ 3)
    (ev : ∀ v, Even (H.neighborSet v).ncard)
    {k b : ℕ} (capacity : pathCapacity G k b) (weight : b < H.edgeSet.ncard) :
    k < (activeComponents H).ncard := by
  sorry

end Erdos64
