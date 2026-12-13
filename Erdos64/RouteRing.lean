module

public import Erdos64.VariableRing

/-!
# Joining simple paths in disjoint blocks

A visit contributes all vertices of its internal path, possibly just one
when the two contacts coincide. Counting each outgoing link once gives
the sum of these contributions as the length of the resulting cycle.
-/

@[expose] public section

namespace Erdos64

/-- The contacts and linking edges of a cyclic sequence of distinct blocks. -/
structure RouteRing {V W : Type} (G : SimpleGraph V) (π : V → W) (n : ℕ) where
  enter : ℕ → V
  leave : ℕ → V
  within : ∀ i, i < n → π (enter i) = π (leave i)
  separate : ∀ i j, i < n → j < n → π (enter i) = π (enter j) → i = j
  link : ∀ i, i < n → G.Adj (leave i) (enter ((i+1)%n))

namespace RouteRing

variable {V W : Type} {G : SimpleGraph V} {π : V → W} {n : ℕ} (D : RouteRing G π n)

/-- A route of weight `w` visits exactly `w` vertices of the specified block. -/
def route (i w : ℕ) : Prop :=
  ∃ p : G.Walk (D.enter i) (D.leave i), p.IsPath ∧
    (∀ x ∈ p.support, π x = π (D.enter i)) ∧ p.length + 1 = w

/-- Choose the internal paths independently and flatten them with the linking
edges to obtain a Mathlib simple cycle with the specified total length. -/
theorem realize (w : ℕ → ℕ) (good : ∀ i, i < n → D.route i (w i))
    (big : 3 ≤ ∑ i ∈ Finset.range n, w i) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ∑ i ∈ Finset.range n, w i := by
  classical
  unfold route at good
  choose p path loc len using good
  let vertex (i j : ℕ) := if hi : i < n then (p i hi).getVert j else D.enter i
  have at_index (i : ℕ) (hi : i < n) (j : ℕ) : vertex i j = (p i hi).getVert j :=
    dite_eq_left hi
  have start (i : ℕ) (hi : i < n) : vertex i 0 = D.enter i := by
    rw [at_index i hi, SimpleGraph.Walk.getVert_zero]
  let R : VariableRing G π n := {
    length := w
    pos := by
      intro i hi
      rw [← len i hi]
      exact Nat.succ_pos _
    vertex := vertex
    within := by
      intro i hi j _
      rw [at_index i hi, start i hi]
      exact loc i hi _ ((p i hi).getVert_mem_support j)
    separate := by
      intro i j hi hj h
      rw [start i hi, start j hj] at h
      exact D.separate i j hi hj h
    inj := by
      intro i hi j k hj hk h
      rw [at_index i hi, at_index i hi] at h
      rw [← len i hi] at hj hk
      exact (path i hi).getVert_injOn (Nat.le_of_lt_succ hj) (Nat.le_of_lt_succ hk) h
    inside := by
      intro i hi j hj
      rw [at_index i hi, at_index i hi]
      rw [← len i hi] at hj
      exact (p i hi).adj_getVert_succ (Nat.lt_of_succ_lt_succ hj)
    across := by
      intro i hi
      rw [at_index i hi, ← len i hi, Nat.add_sub_cancel, SimpleGraph.Walk.getVert_length,
        start _ (Nat.mod_lt _ (by omega : 0 < n))]
      exact D.link i hi
  }
  exact R.exists_isCycle_of_sum big

end RouteRing
end Erdos64
