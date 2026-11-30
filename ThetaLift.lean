module

public import GraphCover
public import FiniteModel
public import ThetaCover
public import CycleTransfer

@[expose] public section

namespace Erdos64
namespace UniformTheta

variable {V : Type} {B : SimpleGraph V} {L d : Nat}

def labels (U : UniformTheta B L) (C : PermutationCover B (Fin d)) :
    Fin 3 → Equiv.Perm (Fin d) := fun e => C.along (U.path e) L

def embed (U : UniformTheta B L) (v : Fin 2 × Fin d) : V × Fin d :=
  (U.branch v.1, v.2)

theorem embed_injective (U : UniformTheta B L) :
    Function.Injective (U.embed (d := d)) := by
  intro v w h
  exact Prod.ext (U.branch_injective (congrArg Prod.fst h))
    (congrArg (fun z : V × Fin d => z.2) h)

def seed (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v : Fin 2 × Fin d) : Fin d :=
  if v.1 = 0 then v.2 else (U.labels C e).symm v.2

def position (_U : UniformTheta B L) (v : Fin 2 × Fin d) (j : Nat) : Nat :=
  if v.1 = 0 then j else L - j

def edgePath (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v : Fin 2 × Fin d) (j : Nat) : V × Fin d :=
  C.liftPath (U.path e) (U.seed C e v) (U.position v j)

theorem position_le (U : UniformTheta B L) (v : Fin 2 × Fin d)
    {j : Nat} (hj : j ≤ L) : U.position v j ≤ L := by
  unfold position
  split <;> omega

theorem position_interior (U : UniformTheta B L) (v : Fin 2 × Fin d)
    {j : Nat} (hj0 : 0 < j) (hj : j < L) :
    0 < U.position v j ∧ U.position v j < L := by
  unfold position
  split <;> omega

theorem edgePath_start (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v : Fin 2 × Fin d) : U.edgePath C e v 0 = U.embed v := by
  rcases v with ⟨a, s⟩
  fin_cases a <;>
    simp [edgePath, seed, position, embed, PermutationCover.liftPath, labels,
      U.start, U.finish]

theorem edgePath_finish (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v : Fin 2 × Fin d) :
    U.edgePath C e v L = U.embed (ThetaCover.step (U.labels C) e v) := by
  rcases v with ⟨a, s⟩
  fin_cases a <;>
    simp [edgePath, seed, position, embed, ThetaCover.step, PermutationCover.liftPath,
      labels, U.start, U.finish]

theorem edgePath_adj (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v : Fin 2 × Fin d) (j : Nat) (hj : j < L) :
    C.graph.Adj (U.edgePath C e v j) (U.edgePath C e v (j + 1)) := by
  by_cases hv : v.1 = 0
  · simpa [edgePath, position, hv] using
      C.liftPath_adj (U.path e) (U.seed C e v) j (U.path_adj e j hj)
  · have hlt : L - (j + 1) < L := by omega
    have heq : L - (j + 1) + 1 = L - j := by omega
    have h := (C.liftPath_adj (U.path e) (U.seed C e v) (L - (j + 1))
      (U.path_adj e _ hlt)).symm
    simpa [edgePath, position, hv, heq] using h

theorem edgePath_injective (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v : Fin 2 × Fin d) {j k : Nat} (hj : j ≤ L) (hk : k ≤ L)
    (h : U.edgePath C e v j = U.edgePath C e v k) : j = k := by
  have hp := U.path_inj e (U.position v j) (U.position v k)
    (U.position_le v hj) (U.position_le v hk) (congrArg Prod.fst h)
  unfold position at hp
  split at hp <;> omega

theorem edgePath_avoids (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v w : Fin 2 × Fin d) {j : Nat} (hj0 : 0 < j) (hj : j < L) :
    U.edgePath C e v j ≠ U.embed w := by
  intro h
  have hp := U.position_interior v hj0 hj
  exact U.interior_avoids e (U.position v j) hp.1 hp.2 w.1 (congrArg Prod.fst h)

theorem same_seed_endpoints (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e : Fin 3) (v w : Fin 2 × Fin d) (h : U.seed C e v = U.seed C e w) :
    (v = w ∧ ThetaCover.step (U.labels C) e v = ThetaCover.step (U.labels C) e w) ∨
    (v = ThetaCover.step (U.labels C) e w ∧ ThetaCover.step (U.labels C) e v = w) := by
  rcases v with ⟨a, s⟩
  rcases w with ⟨b, t⟩
  fin_cases a <;> fin_cases b
  · simp [seed] at h
    subst t
    exact Or.inl ⟨rfl, rfl⟩
  · have hs : s = (U.labels C e).symm t := by simpa [seed] using h
    right
    constructor
    · simp [ThetaCover.step, hs]
    · simp [ThetaCover.step, hs]
  · have ht : (U.labels C e).symm s = t := by simpa [seed] using h
    right
    constructor
    · have hs : s = U.labels C e t := by rw [← ht]; simp
      simp [ThetaCover.step, hs]
    · simp [ThetaCover.step, ht]
  · have ht : (U.labels C e).symm s = (U.labels C e).symm t := by
      simpa [seed] using h
    have heq := (U.labels C e).symm.injective ht
    subst t
    exact Or.inl ⟨rfl, rfl⟩

/-- A common interior vertex determines the same underlying lifted theta edge,
including its two endpoints. -/
theorem interior_endpoints (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    (e f : Fin 3) (v w : Fin 2 × Fin d) {j k : Nat}
    (hj0 : 0 < j) (hj : j < L) (hk0 : 0 < k) (hk : k < L)
    (h : U.edgePath C e v j = U.edgePath C f w k) :
    e = f ∧ ((v = w ∧ ThetaCover.step (U.labels C) e v = ThetaCover.step (U.labels C) f w) ∨
      (v = ThetaCover.step (U.labels C) f w ∧ ThetaCover.step (U.labels C) e v = w)) := by
  have hp := U.position_interior v hj0 hj
  have hq := U.position_interior w hk0 hk
  have he := U.interior_separation e f (U.position v j) (U.position w k)
    hp.1 hp.2 hq.1 hq.2 (congrArg Prod.fst h)
  obtain ⟨hef, hpos⟩ := he
  subst f
  have hh : C.along (U.path e) (U.position v j) (U.seed C e v) =
      C.along (U.path e) (U.position v j) (U.seed C e w) := by
    simpa only [edgePath, PermutationCover.liftPath_snd, ← hpos] using congrArg Prod.snd h
  have hseed := (C.along (U.path e) (U.position v j)).injective hh
  exact ⟨rfl, U.same_seed_endpoints C e v w hseed⟩

/-- Choose the matching label used at each position of a contracted cycle. -/
noncomputable def cycleEdge (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    {m : Nat} (Q : CycleSequence (ThetaCover.graph (U.labels C)).Adj m) (i : Nat) : Fin 3 :=
  if hi : i < m then ThetaCover.chooseEdge (U.labels C) (Q.adjacent i hi) else 0

theorem cycleEdge_spec (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    {m : Nat} (Q : CycleSequence (ThetaCover.graph (U.labels C)).Adj m)
    (i : Nat) (hi : i < m) :
    ThetaCover.step (U.labels C) (U.cycleEdge C Q i) (Q.vertex i) =
      Q.vertex ((i + 1) % m) := by
  simp only [cycleEdge, dite_eq_left hi]
  exact ThetaCover.chooseEdge_spec _ _

/-- Lift the actual edges of a simple contracted cycle.  Interior disjointness
uses prefix bijectivity and the prohibition on repeated unordered cycle edges. -/
noncomputable def pathRing (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    {m : Nat} (Q : CycleSequence (ThetaCover.graph (U.labels C)).Adj m) :
    UniformPathRing C.graph.Adj m L where
  length_pos := U.length_pos
  branch i := U.embed (Q.vertex i)
  branch_injective := by
    intro i k hi hk h
    exact Q.vertex_injective hi hk (U.embed_injective h)
  path i j := U.edgePath C (U.cycleEdge C Q i) (Q.vertex i) j
  start := by
    intro i _
    exact U.edgePath_start C _ _
  finish := by
    intro i hi
    rw [U.edgePath_finish, U.cycleEdge_spec C Q i hi]
  adjacent := by
    intro i _ j hj
    exact U.edgePath_adj C _ _ j hj
  path_injective := by
    intro i _ j k hj hk h
    exact U.edgePath_injective C _ _ hj hk h
  interior_avoids_branch := by
    intro i _ j hj0 hj k _
    exact U.edgePath_avoids C _ _ _ hj0 hj
  interiors_disjoint := by
    intro i hi k hk hik j hj0 hj t ht0 ht h
    have hend := (U.interior_endpoints C _ _ _ _ hj0 hj ht0 ht h).2
    rw [U.cycleEdge_spec C Q i hi, U.cycleEdge_spec C Q k hk] at hend
    exact hik (Q.edge_index_unique hi hk hend)

/-- A simple cycle of length `m` in the contracted theta cover expands to a
genuine Mathlib simple cycle of length `m*L`. -/
theorem cycle_lifts (U : UniformTheta B L) (C : PermutationCover B (Fin d))
    {m : Nat} (Q : CycleSequence (ThetaCover.graph (U.labels C)).Adj m) :
    ∃ (v : V × Fin d) (p : C.graph.Walk v v), p.IsCycle ∧ p.length = m * L := by
  apply (U.pathRing C Q).exists_isCycle
  have hL := U.length_pos
  have hm := Q.length_ge
  nlinarith

end UniformTheta
end Erdos64
