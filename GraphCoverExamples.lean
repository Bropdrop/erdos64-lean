module

public import GraphCover

@[expose] public section

/-!
# Scope of the arbitrary-permutation cover model

An entirely unrestricted permutation may be assigned to each increasing
undirected edge. Reversal supplies its inverse, and unused diagonal labels are
the identity. Every existing `PermutationCover` has the same graph as a cover
constructed this way. The local-neighbor equivalence and fiber cardinality
make the graph-cover meaning explicit.
-/

namespace Erdos64.PermutationCover

universe u v
variable {V : Type u} {S : Type v} {B : SimpleGraph V}

/-- Arbitrary forward labels, with no compatibility or commutativity
condition. Only increasing pairs are read from `T`; reverse labels are their
inverses and diagonal labels are immaterial to the simple base graph. -/
def ofForward [LinearOrder V] (T : V → V → Equiv.Perm S) : PermutationCover B S where
  transport a b :=
    if a < b then T a b else if b < a then (T b a).symm else Equiv.refl _
  reverse a b := by
    by_cases hab : a < b
    · have hba : ¬ b < a := not_lt_of_ge (le_of_lt hab)
      simp [hab, hba]
    · by_cases hba : b < a
      · simp [hab, hba]
      · simp [hab, hba]

@[simp] theorem ofForward_transport_of_lt [LinearOrder V]
    (T : V → V → Equiv.Perm S) {a b : V} (h : a < b) :
    (ofForward (B := B) T).transport a b = T a b := by simp [ofForward, h]

@[simp] theorem ofForward_transport_of_gt [LinearOrder V]
    (T : V → V → Equiv.Perm S) {a b : V} (h : b < a) :
    (ofForward (B := B) T).transport a b = (T b a).symm := by
  have h' : ¬ a < b := not_lt_of_ge (le_of_lt h)
  simp [ofForward, h, h']

/-- Reconstructing a cover from its forward labels retains every transport
between distinct base vertices. -/
theorem ofForward_transport_agrees [LinearOrder V] (C : PermutationCover B S)
    {a b : V} (hab : a ≠ b) :
    (ofForward (B := B) C.transport).transport a b = C.transport a b := by
  rcases lt_or_gt_of_ne hab with hlt | hgt
  · exact ofForward_transport_of_lt _ hlt
  · rw [ofForward_transport_of_gt _ hgt]
    exact (C.reverse b a).symm

/-- The arbitrary-forward-label constructor loses no cover graphs. Its
identity labels on diagonals impose no restriction because the base is simple. -/
theorem ofForward_graph_eq [LinearOrder V] (C : PermutationCover B S) :
    (ofForward (B := B) C.transport).graph = C.graph := by
  ext x y
  change (B.Adj x.1 y.1 ∧
    (ofForward (B := B) C.transport).transport x.1 y.1 x.2 = y.2) ↔
    (B.Adj x.1 y.1 ∧ C.transport x.1 y.1 x.2 = y.2)
  by_cases h : B.Adj x.1 y.1
  · rw [ofForward_transport_agrees C h.ne]
  · simp only [h, false_and]

/-- Increasing representatives of the actual unordered base edges. -/
abbrev ForwardEdge (B : SimpleGraph V) [LinearOrder V] :=
  {p : V × V // B.Adj p.1 p.2 ∧ p.1 < p.2}

/-- An unrestricted function on the actual unordered edges suffices; labels
on nonedges need not be supplied by the user. -/
def ofEdgeLabels [LinearOrder V] [DecidableRel B.Adj]
    (T : ForwardEdge B → Equiv.Perm S) : PermutationCover B S :=
  ofForward (fun a b => if h : B.Adj a b ∧ a < b then T ⟨(a, b), h⟩ else Equiv.refl _)

@[simp] theorem ofEdgeLabels_transport [LinearOrder V] [DecidableRel B.Adj]
    (T : ForwardEdge B → Equiv.Perm S) (e : ForwardEdge B) :
    (ofEdgeLabels T).transport e.val.1 e.val.2 = T e := by
  rcases e with ⟨⟨a, b⟩, hab, hlt⟩
  simp [ofEdgeLabels, ofForward, hab, hlt]

/-- Projection from the neighborhood of a lifted vertex to the neighborhood
of its base vertex is a bijection. This is the graph-cover property. -/
def neighborEquiv (C : PermutationCover B S) (x : V × S) :
    C.graph.neighborSet x ≃ B.neighborSet x.1 where
  toFun y := ⟨y.val.1, y.property.1⟩
  invFun z := ⟨(z.val, C.transport x.1 z.val x.2), ⟨z.property, rfl⟩⟩
  left_inv y := by
    apply Subtype.ext
    exact Prod.ext rfl y.property.2
  right_inv z := by
    rfl

/-- Every lifted vertex has exactly the degree of its base vertex. -/
theorem degree_eq_base [Fintype V] [Fintype S] [DecidableEq S]
    [DecidableRel B.Adj] (C : PermutationCover B S) (x : V × S) :
    C.graph.degree x = B.degree x.1 := by
  rw [← SimpleGraph.card_neighborSet_eq_degree,
    ← SimpleGraph.card_neighborSet_eq_degree,
    Fintype.card_congr (C.neighborEquiv x)]

/-- The fiber above a base vertex is exactly one copy of the sheet type. -/
def fiberEquiv (a : V) : {x : V × S // x.1 = a} ≃ S where
  toFun x := x.val.2
  invFun s := ⟨(a, s), rfl⟩
  left_inv x := by
    apply Subtype.ext
    exact Prod.ext x.property.symm rfl
  right_inv s := rfl

theorem fiber_card (n d : Nat) (a : Fin n) :
    Fintype.card {x : Fin n × Fin d // x.1 = a} = d := by
  rw [Fintype.card_congr (fiberEquiv a)]
  exact Fintype.card_fin d

/-- The total order is the base order times the number of sheets. -/
theorem card_vertices (n d : Nat) : Fintype.card (Fin n × Fin d) = n * d := by simp

theorem eight_sheet_order : Fintype.card (Fin 24 × Fin 8) = 192 := by simp

theorem twelve_sheet_order : Fintype.card (Fin 24 × Fin 12) = 288 := by simp

end Erdos64.PermutationCover
