module

public import Erdos64.VariableRing

/-!
# Consecutive detours

A path owns its first vertex and omits its last, which belongs to the next
path. A single labeling works for all choices at once. Consequently adjacent
replacements may share their junction, and the two alternatives for a single
arc may overlap each other.
-/

@[expose] public section

namespace Erdos64
open Finset

structure DetourRing {V : Type} (G : SimpleGraph V) (n : ℕ) where
  start : ℕ → V
  tag : V → ℕ

namespace DetourRing
variable {V : Type} {G : SimpleGraph V} {n : ℕ} (D : DetourRing G n)

/-- A positive length simple path owning every vertex before the final one. -/
def arc (i l : ℕ) : Prop :=
  ∃ p : G.Walk (D.start i) (D.start ((i+1)%n)), p.IsPath ∧ p.length = l ∧ 0 < l ∧
    ∀ j < l, D.tag (p.getVert j) = i

/-- Flatten one choice of paths, counting an adjacent junction just once. -/
theorem realize (a : ℕ → ℕ) (paths : ∀ i < n, D.arc i (a i))
    (big : 3 ≤ ∑ i ∈ range n, a i) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = ∑ i ∈ range n, a i := by
  classical
  unfold arc at paths
  choose p path len pos loc using paths
  let vertex (i j : ℕ) := if hi : i < n then (p i hi).getVert j else D.start i
  have at_index (i j : ℕ) (hi : i < n) : vertex i j = (p i hi).getVert j :=
    dite_eq_left hi
  have start (i : ℕ) (hi : i < n) : vertex i 0 = D.start i := by
    rw [at_index i 0 hi, SimpleGraph.Walk.getVert_zero]
  have tag (i j : ℕ) (hi : i < n) (hj : j < a i) : D.tag (vertex i j) = i := by
    rw [at_index _ _ hi]
    exact loc i hi j hj
  let R : VariableRing G D.tag n := {
    length := a
    pos := pos
    vertex := vertex
    within := fun i hi j hj => (tag i j hi hj).trans (tag i 0 hi (pos _ hi)).symm
    separate := by
      intro i j hi hj h
      rwa [tag _ _ hi (pos _ hi), tag _ _ hj (pos _ hj)] at h
    inj := by
      intro i hi j k hj hk h
      rw [at_index _ _ hi, at_index _ _ hi] at h
      rw [← len i hi] at hj hk
      exact (path i hi).getVert_injOn hj.le hk.le h
    inside := by
      intro i hi j hj
      rw [at_index _ _ hi, at_index _ _ hi]
      rw [← len i hi] at hj
      exact (p i hi).adj_getVert_succ (Nat.lt_of_succ_lt hj)
    across := by
      intro i hi
      rw [at_index _ _ hi, start _ (Nat.mod_lt _ (by omega : 0 < n)), ← len i hi]
      have hp : 0 < (p i hi).length := (len i hi).symm ▸ pos i hi
      have h := (p i hi).adj_getVert_succ (show (p i hi).length - 1 < (p i hi).length by omega)
      rwa [Nat.sub_add_cancel hp, SimpleGraph.Walk.getVert_length] at h
  }
  exact R.exists_isCycle_of_sum big

/-- Every independent replacement is legal under the same lower bound. -/
theorem choose_arcs (a b : ℕ → ℕ) (paths : ∀ i < n, D.arc i (a i) ∧ D.arc i (b i))
    (big : 3 ≤ ∑ i ∈ range n, min (a i) (b i)) (T : Finset ℕ) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧
      p.length = ∑ i ∈ range n, if i ∈ T then b i else a i := by
  apply D.realize
  · intro i hi
    split
    · exact (paths i hi).2
    · exact (paths i hi).1
  · exact big.trans (sum_le_sum fun i _ => by split <;> omega)

end DetourRing
end Erdos64
