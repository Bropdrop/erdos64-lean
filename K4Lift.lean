module

public import FiniteModel
public import GraphCover
public import K4Cover

@[expose] public section

/-!
# Lifting a uniform K₄ subdivision through arbitrary permutation covers

Each undirected replacement path is stored once, in increasing branch order.
A backward traversal reads that same lifted path backward.  Interior
intersections determine the canonical path, its position, and its starting
sheet; they therefore determine the entire contracted edge.  Simplicity of the
contracted cycle then rules out such an intersection between different edges.
-/

namespace Erdos64

namespace UniformK4

universe u
variable {V : Type u} {B : SimpleGraph V} {L d : Nat}

/-- The exact prefix composition along each canonical replacement path. -/
def labels (U : UniformK4 B L) (C : PermutationCover B (Fin d)) : K4Cover.Labels d :=
  K4Cover.Labels.ofForward (fun a b => C.along (U.path a b) L)

def contracted (U : UniformK4 B L) (C : PermutationCover B (Fin d)) :
    SimpleGraph (Fin 4 × Fin d) := K4Cover.graph (U.labels C)

def branchLift (U : UniformK4 B L) (x : Fin 4 × Fin d) : V × Fin d :=
  (U.branch x.1, x.2)

theorem branchLift_injective (U : UniformK4 B L) :
    Function.Injective (U.branchLift (d := d)) := by
  intro x y h
  exact Prod.ext (U.branch_injective (congrArg (fun p : V × Fin d => p.1) h))
    (congrArg (fun p : V × Fin d => p.2) h)

def low (x y : Fin 4 × Fin d) := if x.1 < y.1 then x else y
def high (x y : Fin 4 × Fin d) := if x.1 < y.1 then y else x
def edgeIndex (x y : Fin 4 × Fin d) (j : Nat) :=
  if x.1 < y.1 then j else L - j

private theorem low_lt_high (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y) :
    (low x y).1 < (high x y).1 := by
  have hne := h.1
  by_cases hlt : x.1 < y.1
  · simp [low, high, hlt]
  · have hgt : y.1 < x.1 := by omega
    simpa [low, high, hlt] using hgt

private theorem canonical_transport (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y) :
    C.along (U.path (low x y).1 (high x y).1) L (low x y).2 = (high x y).2 := by
  by_cases hlt : x.1 < y.1
  · have ht := h.2
    simpa [contracted, labels, K4Cover.Labels.ofForward, low, high, hlt] using ht
  · have hgt : y.1 < x.1 := by have := h.1; omega
    have ht := h.symm.2
    simpa [contracted, labels, K4Cover.Labels.ofForward, low, high, hlt, hgt] using ht

/-- The lifted path on a contracted edge, in the requested direction. -/
def edgePath (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    (x y : Fin 4 × Fin d) (j : Nat) : V × Fin d :=
  C.liftPath (U.path (low x y).1 (high x y).1) (low x y).2
    (edgeIndex (L := L) x y j)

private theorem edgePath_of_lt (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : x.1 < y.1) (j : Nat) :
    U.edgePath C x y j = C.liftPath (U.path x.1 y.1) x.2 j := by
  simp [edgePath, low, high, edgeIndex, h]

private theorem edgePath_of_not_lt (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : ¬ x.1 < y.1) (j : Nat) :
    U.edgePath C x y j = C.liftPath (U.path y.1 x.1) y.2 (L - j) := by
  simp [edgePath, low, high, edgeIndex, h]

private theorem canonical_start (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y) :
    C.liftPath (U.path (low x y).1 (high x y).1) (low x y).2 0 =
      U.branchLift (low x y) := by
  rw [C.liftPath_zero, U.start _ _ (U.low_lt_high C h)]
  rfl

private theorem canonical_finish (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y) :
    C.liftPath (U.path (low x y).1 (high x y).1) (low x y).2 L =
      U.branchLift (high x y) := by
  apply Prod.ext
  · exact U.finish _ _ (U.low_lt_high C h)
  · exact U.canonical_transport C h

theorem edgePath_start (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y) :
    U.edgePath C x y 0 = U.branchLift x := by
  by_cases hlt : x.1 < y.1
  · simpa [edgePath, edgeIndex, low, high, hlt] using U.canonical_start C h
  · simpa [edgePath, edgeIndex, low, high, hlt] using U.canonical_finish C h

theorem edgePath_finish (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y) :
    U.edgePath C x y L = U.branchLift y := by
  by_cases hlt : x.1 < y.1
  · simpa [edgePath, edgeIndex, low, high, hlt] using U.canonical_finish C h
  · simpa [edgePath, edgeIndex, low, high, hlt] using U.canonical_start C h

theorem edgePath_adj (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y)
    (j : Nat) (hj : j < L) :
    C.graph.Adj (U.edgePath C x y j) (U.edgePath C x y (j + 1)) := by
  by_cases hlt : x.1 < y.1
  · rw [U.edgePath_of_lt C hlt, U.edgePath_of_lt C hlt]
    exact C.liftPath_adj _ _ _ (U.path_adj _ _ hlt j hj)
  · have hgt : y.1 < x.1 := by have := h.1; omega
    rw [U.edgePath_of_not_lt C hlt, U.edgePath_of_not_lt C hlt]
    have hidx : L - (j + 1) < L := by omega
    have hn : L - (j + 1) + 1 = L - j := by omega
    have hadj := C.liftPath_adj (U.path y.1 x.1) y.2 (L - (j + 1))
      (U.path_adj _ _ hgt _ hidx)
    rw [hn] at hadj
    exact hadj.symm

theorem edgePath_injective (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y)
    {j k : Nat} (hj : j ≤ L) (hk : k ≤ L)
    (heq : U.edgePath C x y j = U.edgePath C x y k) : j = k := by
  by_cases hlt : x.1 < y.1
  · rw [U.edgePath_of_lt C hlt, U.edgePath_of_lt C hlt] at heq
    exact U.path_inj _ _ hlt j k hj hk (congrArg Prod.fst heq)
  · have hgt : y.1 < x.1 := by have := h.1; omega
    rw [U.edgePath_of_not_lt C hlt, U.edgePath_of_not_lt C hlt] at heq
    have hi := U.path_inj _ _ hgt (L - j) (L - k) (by omega) (by omega)
      (congrArg Prod.fst heq)
    omega

theorem edgePath_interior_avoids (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {x y : Fin 4 × Fin d} (h : (U.contracted C).Adj x y)
    {j : Nat} (hj0 : 0 < j) (hjL : j < L) (z : Fin 4 × Fin d) :
    U.edgePath C x y j ≠ U.branchLift z := by
  intro heq
  have hidx0 : 0 < edgeIndex (L := L) x y j := by
    unfold edgeIndex
    split <;> omega
  have hidxL : edgeIndex (L := L) x y j < L := by
    unfold edgeIndex
    split <;> omega
  exact U.interior_avoids _ _ (U.low_lt_high C h) _ hidx0 hidxL z.1
    (congrArg Prod.fst heq)

private theorem interior_eq_canonical_endpoints (U : UniformK4 B L)
    (C : PermutationCover B (Fin d)) {x y z w : Fin 4 × Fin d}
    (hxy : (U.contracted C).Adj x y) (hzw : (U.contracted C).Adj z w)
    {j t : Nat} (hj0 : 0 < j) (hjL : j < L) (ht0 : 0 < t) (htL : t < L)
    (heq : U.edgePath C x y j = U.edgePath C z w t) :
    low x y = low z w ∧ high x y = high z w := by
  have hj0' : 0 < edgeIndex (L := L) x y j := by unfold edgeIndex; split <;> omega
  have hjL' : edgeIndex (L := L) x y j < L := by unfold edgeIndex; split <;> omega
  have ht0' : 0 < edgeIndex (L := L) z w t := by unfold edgeIndex; split <;> omega
  have htL' : edgeIndex (L := L) z w t < L := by unfold edgeIndex; split <;> omega
  have hbase := U.interior_separation _ _ _ _ (U.low_lt_high C hxy)
    (U.low_lt_high C hzw) _ _ hj0' hjL' ht0' htL' (congrArg Prod.fst heq)
  have hsheet := congrArg Prod.snd heq
  change C.along (U.path (low x y).1 (high x y).1) _ (low x y).2 =
    C.along (U.path (low z w).1 (high z w).1) _ (low z w).2 at hsheet
  rw [← hbase.1, ← hbase.2.1, ← hbase.2.2] at hsheet
  have hloSheet := (C.along (U.path (low x y).1 (high x y).1)
    (edgeIndex (L := L) x y j)).injective hsheet
  have hlo : low x y = low z w := Prod.ext hbase.1 hloSheet
  have htrans1 := U.canonical_transport C hxy
  have htrans2 := U.canonical_transport C hzw
  rw [← hbase.1, ← hbase.2.1, ← hloSheet] at htrans2
  exact ⟨hlo, Prod.ext hbase.2.1 (htrans1.symm.trans htrans2)⟩

/-- An interior meeting of two lifted replacement paths forces their
contracted edges to be identical as unordered pairs of lifted endpoints. -/
theorem edgePath_interior_eq_endpoints (U : UniformK4 B L)
    (C : PermutationCover B (Fin d)) {x y z w : Fin 4 × Fin d}
    (hxy : (U.contracted C).Adj x y) (hzw : (U.contracted C).Adj z w)
    {j t : Nat} (hj0 : 0 < j) (hjL : j < L) (ht0 : 0 < t) (htL : t < L)
    (heq : U.edgePath C x y j = U.edgePath C z w t) :
    (x = z ∧ y = w) ∨ (x = w ∧ y = z) := by
  have h := U.interior_eq_canonical_endpoints C hxy hzw hj0 hjL ht0 htL heq
  by_cases hxylt : x.1 < y.1 <;> by_cases hzwlt : z.1 < w.1 <;>
    simp only [low, high, hxylt, hzwlt, ↓reduceIte] at h
  · exact Or.inl h
  · exact Or.inr h
  · exact Or.inr ⟨h.2, h.1⟩
  · exact Or.inl ⟨h.2, h.1⟩

/-- The concrete lifted edge paths around a simple contracted cycle satisfy
all disjointness hypotheses of the generic expansion theorem. -/
def pathRing (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {m : Nat} (Q : CycleSequence (U.contracted C).Adj m) :
    UniformPathRing C.graph.Adj m L where
  length_pos := U.length_pos
  branch i := U.branchLift (Q.vertex i)
  branch_injective := by
    intro i k hi hk h
    exact Q.vertex_injective hi hk (U.branchLift_injective h)
  path i j := U.edgePath C (Q.vertex i) (Q.vertex ((i + 1) % m)) j
  start i hi := U.edgePath_start C (Q.adjacent i hi)
  finish i hi := U.edgePath_finish C (Q.adjacent i hi)
  adjacent i hi j hj := U.edgePath_adj C (Q.adjacent i hi) j hj
  path_injective i hi _ _ hj hk h :=
    U.edgePath_injective C (Q.adjacent i hi) hj hk h
  interior_avoids_branch i hi j hj0 hjL k _ :=
    U.edgePath_interior_avoids C (Q.adjacent i hi) hj0 hjL (Q.vertex k)
  interiors_disjoint := by
    intro i hi k hk hik j hj0 hjL t ht0 htL h
    have hend := U.edgePath_interior_eq_endpoints C (Q.adjacent i hi) (Q.adjacent k hk)
      hj0 hjL ht0 htL h
    exact hik (Q.edge_index_unique hi hk hend)

/-- Expansion in an arbitrary permutation cover preserves simplicity and
multiplies the cycle length by the common subdivision length. -/
def liftCycleSequence (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {m : Nat} (Q : CycleSequence (U.contracted C).Adj m) :
    CycleSequence C.graph.Adj (m * L) :=
  (U.pathRing C Q).expand (by
    have hmul : m ≤ m * L := by
      simpa only [Nat.mul_one] using Nat.mul_le_mul_left m U.length_pos
    exact Q.length_ge.trans hmul)

/-- A statement entirely in Mathlib's standard walk and simple-cycle types. -/
theorem cycle_lifts (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    {v : Fin 4 × Fin d} (p : (U.contracted C).Walk v v) (hp : p.IsCycle) :
    ∃ (w : V × Fin d) (q : C.graph.Walk w w), q.IsCycle ∧ q.length = p.length * L :=
  (U.liftCycleSequence C (CycleSequence.ofWalk p hp)).exists_isCycle

/-- The external cubic bound applies after the contraction proved here.
The original cover, including arbitrary noncommuting labels, receives an
actual dyadic simple cycle. -/
theorem hasDyadicCycle_of_small (bound : CubicBound48)
    (U : UniformK4 B L) (C : PermutationCover B (Fin d))
    (hd : 1 ≤ d) (hd12 : d ≤ 12) {b : Nat} (hL : L = 2 ^ b) :
    HasDyadicCycle C.graph := by
  obtain ⟨k, hk, ⟨Q⟩⟩ := K4Cover.hasCycleSequence_of_small bound hd hd12 (U.labels C)
  obtain ⟨w, p, hp, hlen⟩ := (U.liftCycleSequence C Q).exists_isCycle
  refine ⟨k + b, w, p, by omega, hp, ?_⟩
  exact hlen.trans (dyadic_mul rfl hL)

/-- For the length-four subdivisions in bases 1, 2, and 3, the exact possible
expanded lengths are 16, 32, 64, and 128.  The external cubic bound is the only
remaining hypothesis beyond the checked subdivision and the cover data. -/
theorem hasTargetCycle_of_small (bound : CubicBound48)
    (U : UniformK4 B 4) (C : PermutationCover B (Fin d))
    (hd : 1 ≤ d) (hd12 : d ≤ 12) :
    ∃ (w : V × Fin d) (p : C.graph.Walk w w), p.IsCycle ∧
      (p.length = 16 ∨ p.length = 32 ∨ p.length = 64 ∨ p.length = 128) := by
  obtain ⟨k, hk, ⟨Q⟩⟩ := K4Cover.hasCycleSequence_of_small bound hd hd12 (U.labels C)
  have hcard := sequence_length_le_card Q
  simp only [Fintype.card_prod, Fintype.card_fin] at hcard
  have hsmall : 2 ^ k ≤ 48 := by omega
  have hkmax : k ≤ 5 := by
    by_contra hlarge
    have hk6 : 6 ≤ k := by omega
    have hpow := Nat.pow_le_pow_right (n := 2) (by decide) hk6
    norm_num at hpow
    omega
  obtain ⟨w, p, hp, hlen⟩ := (U.liftCycleSequence C Q).exists_isCycle
  refine ⟨w, p, hp, ?_⟩
  interval_cases k <;> norm_num at hlen ⊢ <;> omega

end UniformK4
end Erdos64
