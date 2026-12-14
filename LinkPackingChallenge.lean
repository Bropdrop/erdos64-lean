module

public import Mathlib.Combinatorics.SimpleGraph.Metric
public import Mathlib.Combinatorics.SimpleGraph.Matching

/-! Independent specification of path lengths and packing coverage under lifting. -/

@[expose] public section
namespace Erdos64
open SimpleGraph

def pathCapacity {V : Type*} (G : SimpleGraph V) (k b : ℕ) : Prop :=
  ∀ m ≤ k, ∀ (s t : Fin m → V) (p : ∀ i, G.Walk (s i) (t i)),
    (∀ i, (p i).IsPath) →
    (∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support) →
    {v | ∃ i, v ∈ (p i).support}.ncard ≤ b

variable {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W}

theorem link_chain_dist {n : ℕ} (A : Fin (n + 1) → Set V)
    (T : ∀ i, SimpleGraph (A i))
    (inside : ∀ i, T i ≤ G.induce (A i)) (connected : ∀ i, (T i).Connected)
    (disjoint : ∀ i j, i ≠ j → Disjoint (A i) (A j))
    (s t : ∀ i, A i)
    (step : ∀ i : Fin n, G.Adj (t i.castSucc).val (s i.succ).val) :
    ∃ w : G.Walk (s 0).val (t (Fin.last n)).val, w.IsPath ∧
      w.length = n + ∑ i, (T i).dist (s i) (t i) ∧
      (∀ i, (s i).val ∈ w.support ∧ (t i).val ∈ w.support) ∧
      (∀ v ∈ w.support, ∃ i, v ∈ A i) ∧
      ∀ i : Fin n, s((t i.castSucc).val, (s i.succ).val) ∈ w.edges := by
  sorry

theorem link_chain_path {n : ℕ} (A : Fin (n + 1) → Set V)
    (connected : ∀ i, (G.induce (A i)).Connected)
    (disjoint : ∀ i j, i ≠ j → Disjoint (A i) (A j))
    (step : ∀ i : Fin n, ∃ u : A i.castSucc, ∃ v : A i.succ, G.Adj u.val v.val)
    (s : A 0) (t : A (Fin.last n)) :
    ∃ w : G.Walk s.val t.val, w.IsPath ∧ n ≤ w.length ∧
      (∀ i, ∃ v ∈ w.support, v ∈ A i) ∧
      ∀ v ∈ w.support, ∃ i, v ∈ A i := by
  sorry

theorem link_chain_packing {m : ℕ} (d : Fin m → ℕ)
    (A : ∀ i, Fin (d i + 1) → Set V)
    (connected : ∀ i j, (G.induce (A i j)).Connected)
    (disjoint : ∀ i j l, j ≠ l → Disjoint (A i j) (A i l))
    (across : ∀ i r, i ≠ r → ∀ j l, Disjoint (A i j) (A r l))
    (step : ∀ i, ∀ j : Fin (d i), ∃ x : A i j.castSucc, ∃ y : A i j.succ,
      G.Adj x.val y.val) :
    ∃ (s t : Fin m → V) (w : ∀ i, G.Walk (s i) (t i)),
      (∀ i, (w i).IsPath) ∧
      (∀ i r, i ≠ r → List.Disjoint (w i).support (w r).support) ∧
      (∀ i j, ∃ v ∈ (w i).support, v ∈ A i j) ∧
      (∀ i, ∀ v ∈ (w i).support, ∃ j, v ∈ A i j) ∧
      (∑ i, (d i + 1)) ≤ {v | ∃ i, v ∈ (w i).support}.ncard := by
  sorry

theorem link_chain_capacity {m k b : ℕ} (cap : pathCapacity G k b) (le : m ≤ k)
    (d : Fin m → ℕ) (A : ∀ i, Fin (d i + 1) → Set V)
    (connected : ∀ i j, (G.induce (A i j)).Connected)
    (disjoint : ∀ i j l, j ≠ l → Disjoint (A i j) (A i l))
    (across : ∀ i r, i ≠ r → ∀ j l, Disjoint (A i j) (A r l))
    (step : ∀ i, ∀ j : Fin (d i), ∃ x : A i j.castSucc, ∃ y : A i j.succ,
      G.Adj x.val y.val) :
    (∑ i, (d i + 1)) ≤ b := by
  sorry

theorem link_minor_path (A : W → Set V) (connected : ∀ i, (G.induce (A i)).Connected)
    (disjoint : ∀ i j, i ≠ j → Disjoint (A i) (A j))
    (step : ∀ ⦃i j⦄, H.Adj i j → ∃ u : A i, ∃ v : A j, G.Adj u.val v.val)
    {i j : W} (p : H.Walk i j) (path : p.IsPath) (s : A i) (t : A j) :
    ∃ w : G.Walk s.val t.val, w.IsPath ∧ p.length ≤ w.length ∧
      (∀ r ∈ p.support, ∃ v ∈ w.support, v ∈ A r) ∧
      ∀ v ∈ w.support, ∃ r ∈ p.support, v ∈ A r := by
  sorry

theorem link_minor_packing (A : W → Set V) (connected : ∀ i, (G.induce (A i)).Connected)
    (disjoint : ∀ i j, i ≠ j → Disjoint (A i) (A j))
    (step : ∀ ⦃i j⦄, H.Adj i j → ∃ u : A i, ∃ v : A j, G.Adj u.val v.val)
    {m : ℕ} {s t : Fin m → W} (p : ∀ i, H.Walk (s i) (t i))
    (paths : ∀ i, (p i).IsPath)
    (split : ∀ i j, i ≠ j → List.Disjoint (p i).support (p j).support)
    (x : ∀ i, A (s i)) (y : ∀ i, A (t i)) :
    ∃ w : ∀ i, G.Walk (x i).val (y i).val,
      (∀ i, (w i).IsPath) ∧
      (∀ i j, i ≠ j → List.Disjoint (w i).support (w j).support) ∧
      (∀ i, (p i).length ≤ (w i).length) ∧
      (∀ i, ∀ r ∈ (p i).support, ∃ v ∈ (w i).support, v ∈ A r) ∧
      (∀ i, ∀ v ∈ (w i).support, ∃ r ∈ (p i).support, v ∈ A r) ∧
      {u | ∃ i, u ∈ (p i).support}.ncard ≤ {v | ∃ i, v ∈ (w i).support}.ncard := by
  sorry

theorem link_minor_capacity (A : W → Set V) (connected : ∀ i, (G.induce (A i)).Connected)
    (disjoint : ∀ i j, i ≠ j → Disjoint (A i) (A j))
    (step : ∀ ⦃i j⦄, H.Adj i j → ∃ u : A i, ∃ v : A j, G.Adj u.val v.val)
    {k b : ℕ} (cap : pathCapacity G k b) : pathCapacity H k b := by
  sorry

end Erdos64
