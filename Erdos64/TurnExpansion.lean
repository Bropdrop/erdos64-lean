module

public import Erdos64.TerminalCut

/-!
# Doubling cycles by turns

Each visit to a vertex of the base cycle uses two adjacent vertices in
its fibre. Their choice can depend on both neighboring vertices. The
crossing condition joins successive visits, including the last and first.
-/

@[expose] public section

namespace Erdos64

variable {V W : Type}

/-- On a turn `a → b → c`, the exit port in the fibre of `b` is
`port a b c`. Reversing the turn gives the entrance port. -/
structure TurnExpansion (G : SimpleGraph V) (Q : SimpleGraph W) where
  proj : V → W
  port : W → W → W → V
  loc : ∀ a b c, Q.Adj a b → Q.Adj b c → a ≠ c → proj (port a b c) = b
  inside : ∀ a b c, Q.Adj a b → Q.Adj b c → a ≠ c → G.Adj (port a b c) (port c b a)
  cross : ∀ a b c d, Q.Adj a b → Q.Adj b c → Q.Adj c d → a ≠ c → b ≠ d →
    G.Adj (port a b c) (port d c b)

namespace TurnExpansion

variable {G : SimpleGraph V} {Q : SimpleGraph W}

/-- A simple cycle of length `n` expands to a Mathlib simple cycle of
length exactly `n * 2`. Distinct turns on the cycle have distinct centres,
so their entrance and exit pairs lie in disjoint fibres. -/
theorem exists_isCycle (E : TurnExpansion G Q) {n : ℕ} (C : CycleSequence Q.Adj n) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = n * 2 := by
  let s := fun i : ℕ => (i+1) % n
  have hs (i : ℕ) : s i < n := Nat.mod_lt _ (by have := C.length_ge; omega)
  have turn (i : ℕ) (hi : i < n) : C.vertex i ≠ C.vertex (s (s i)) := by
    intro h
    have he : i = s i := C.edge_index_unique hi (hs i) (.inr ⟨h, rfl⟩)
    exact (C.adjacent i hi).ne (congrArg C.vertex he)
  let enter := fun i => E.port (C.vertex (s (s i))) (C.vertex (s i)) (C.vertex i)
  let leave := fun i => E.port (C.vertex i) (C.vertex (s i)) (C.vertex (s (s i)))
  have loc (i : ℕ) (hi : i < n) : E.proj (enter i) = C.vertex (s i) :=
    E.loc _ _ _ (C.adjacent _ (hs i)).symm (C.adjacent i hi).symm (turn i hi).symm
  have edge (i : ℕ) (hi : i < n) : G.Adj (enter i) (leave i) :=
    (E.inside _ _ _ (C.adjacent i hi) (C.adjacent _ (hs i)) (turn i hi)).symm
  let R : PairRing G E.proj n := {
    size := C.length_ge
    enter := enter
    leave := leave
    within := fun i hi => (loc i hi).trans
      (E.loc _ _ _ (C.adjacent i hi) (C.adjacent _ (hs i)) (turn i hi)).symm
    separate := by
      intro i j hi hj h
      rw [loc i hi, loc j hj] at h
      have he : i+1 ≡ j+1 [MOD n] := C.vertex_injective (hs i) (hs j) h
      exact (Nat.ModEq.add_right_cancel' 1 he).eq_of_lt_of_lt hi hj
    inside := fun i hi _ => edge i hi
    across := fun i hi => E.cross _ _ _ _ (C.adjacent i hi) (C.adjacent _ (hs i))
      (C.adjacent _ (hs (s i))) (turn i hi) (turn _ (hs i))
  }
  have len (i : ℕ) (hi : i ≤ n) : R.offset i = i * 2 := by
    induction i with
    | zero => simp [PairRing.offset]
    | succ i ih =>
      have ne : R.enter i ≠ R.leave i := (edge i hi).ne
      rw [R.step, ite_eq_right ne, ih (by omega), Nat.succ_mul]
  obtain ⟨v, p, hp, hl⟩ := R.expand.exists_isCycle
  exact ⟨v, p, hp, hl.trans (len n le_rfl)⟩

/-- Doubling preserves the dyadic condition and increases the exponent by one. -/
theorem dyadic (E : TurnExpansion G Q) (h : HasDyadicCycle Q) : HasDyadicCycle G := by
  obtain ⟨k, w, c, hk, hc, hl⟩ := h
  obtain ⟨v, p, hp, hlen⟩ := E.exists_isCycle (CycleSequence.ofWalk c hc)
  exact ⟨k+1, v, p, by omega, hp, by rw [hlen, hl, pow_succ]⟩

end TurnExpansion
end Erdos64
