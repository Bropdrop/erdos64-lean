module

public import Mathlib.Combinatorics.SimpleGraph.Metric

/-! Independent specification of costs in a complete bipartite minor. -/

@[expose] public section
namespace Erdos64
open SimpleGraph

def HasDyadicCycle {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ (k : ℕ) (x : V) (w : G.Walk x x), 2 ≤ k ∧ w.IsCycle ∧ w.length = 2 ^ k

variable {V I J : Type*} {G : SimpleGraph V}

/-- Vertex sets of a complete bipartite minor, its chosen attachment
vertices, paths inside rows, and routes between rows through columns.
The two edges incident with a column count in its route length. -/
def minorRoutes (G : SimpleGraph V) (R : I → Set V) (C : J → Set V)
    (a : I → J → V) (r : ∀ i x y, G.Walk (a i x) (a i y))
    (q : ∀ x i j, G.Walk (a i x) (a j x)) : Prop :=
  (∀ {i j}, i ≠ j → ∀ {v}, v ∈ R i → v ∈ R j → False) ∧
  (∀ {x y}, x ≠ y → ∀ {v}, v ∈ C x → v ∈ C y → False) ∧
  (∀ {i x v}, v ∈ R i → v ∈ C x → False) ∧
  (∀ i x, a i x ∈ R i) ∧
  (∀ i x y, (r i x y).IsPath ∧ ∀ v ∈ (r i x y).support, v ∈ R i) ∧
  (∀ x {i j}, i ≠ j → (q x i j).IsPath ∧ 2 ≤ (q x i j).length ∧
    ∀ v ∈ (q x i j).support, v ≠ a i x → v ≠ a j x → v ∈ C x)

variable {R : I → Set V} {C : J → Set V} {a : I → J → V}
    {r : ∀ i x y, G.Walk (a i x) (a i y)} {q : ∀ x i j, G.Walk (a i x) (a j x)}
    {i j k : I} {x y z : J}

theorem minor_two (model : minorRoutes G R C a r q) (ij : i ≠ j) (xy : x ≠ y) :
    ∃ w : G.Walk (a i x) (a i x), w.IsCycle ∧
      w.length = (q x i j).length + (r i x y).length + (q y i j).length +
        (r j y x).length ∧
      ∀ v, v ∈ w.support ↔ v ∈ (q x i j).support ∨ v ∈ (r i x y).support ∨
        v ∈ (q y i j).support ∨ v ∈ (r j y x).support := by
  sorry

theorem minor_three (model : minorRoutes G R C a r q)
    (ij : i ≠ j) (ik : i ≠ k) (jk : j ≠ k)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z) :
    ∃ w : G.Walk (a i x) (a i x), w.IsCycle ∧
      w.length = (q x i j).length + (r i x y).length + (q y i k).length +
        (r k y z).length + (q z k j).length + (r j z x).length ∧
      ∀ v, v ∈ w.support ↔ v ∈ (q x i j).support ∨ v ∈ (r i x y).support ∨
        v ∈ (q y i k).support ∨ v ∈ (r k y z).support ∨
        v ∈ (q z k j).support ∨ v ∈ (r j z x).support := by
  sorry

theorem minor_two_dyadic (model : minorRoutes G R C a r q) (ij : i ≠ j) (xy : x ≠ y)
    (e : ℕ) (cost : (q x i j).length + (r i x y).length + (q y i j).length +
      (r j y x).length = 2 ^ e) : HasDyadicCycle G := by
  sorry

theorem minor_three_dyadic (model : minorRoutes G R C a r q)
    (ij : i ≠ j) (ik : i ≠ k) (jk : j ≠ k)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (e : ℕ) (cost : (q x i j).length + (r i x y).length + (q y i k).length +
      (r k y z).length + (q z k j).length + (r j z x).length = 2 ^ e) :
    HasDyadicCycle G := by
  sorry

theorem minor_routes (G : SimpleGraph V) (R : I → Set V) (C : J → Set V)
    (rows : ∀ {i j}, i ≠ j → ∀ {v}, v ∈ R i → v ∈ R j → False)
    (cols : ∀ {x y}, x ≠ y → ∀ {v}, v ∈ C x → v ∈ C y → False)
    (cross : ∀ {i x v}, v ∈ R i → v ∈ C x → False)
    (H : ∀ i, SimpleGraph (R i)) (K : ∀ x, SimpleGraph (C x))
    (hR : ∀ i, H i ≤ G.induce (R i)) (hC : ∀ x, K x ≤ G.induce (C x))
    (connR : ∀ i, (H i).Connected) (connC : ∀ x, (K x).Connected)
    (links : ∀ i x, ∃ u : R i, ∃ v : C x, G.Adj u.val v.val) :
    ∃ (u : ∀ i, J → R i) (v : ∀ x, I → C x)
      (p : ∀ i x y, G.Walk (u i x).val (u i y).val)
      (s : ∀ x i j, G.Walk (u i x).val (u j x).val),
      minorRoutes G R C (fun i x => (u i x).val) p s ∧
      (∀ i x, G.Adj (u i x).val (v x i).val) ∧
      (∀ i x y, (p i x y).length = (H i).dist (u i x) (u i y)) ∧
      ∀ x i j, (s x i j).length = (K x).dist (v x i) (v x j) + 2 := by
  sorry

end Erdos64
