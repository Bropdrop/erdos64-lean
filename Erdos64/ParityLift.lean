module

public import Erdos64.TerminalCut

/-!
# Lifting cycles through pairs of selected incidences

A middle vertex selects zero or two branch vertices. Along a simple
cycle of the graph represented by these pairs, an occurrence of the
same middle vertex would repeat the same unoriented edge. Consequently
the length-two routes form a uniform path ring in the host graph.
-/

@[expose] public section

namespace Erdos64

/-- A dyadic cycle in a graph represented by pairs of neighbors gives
a simple cycle of twice that length in the original graph. The
representation need not use every available middle vertex. -/
theorem parity_lift {V X Y : Type} (G : SimpleGraph V) (Q : SimpleGraph X)
    (a : X → V) (b : Y → V)
    (ha : Function.Injective a) (hb : Function.Injective b)
    (sep : ∀ x y, a x ≠ b y)
    (T : Y → Finset X) (pairs : ∀ y, (T y).card = 0 ∨ (T y).card = 2)
    (edges : ∀ y x, x ∈ T y → G.Adj (a x) (b y))
    (repr : ∀ x x', Q.Adj x x' → ∃ y, x ∈ T y ∧ x' ∈ T y)
    (cycle : HasDyadicCycle Q) : HasDyadicCycle G := by
  classical
  obtain ⟨k, w, c, hk, hc, hl⟩ := cycle
  let C := CycleSequence.ofWalk c hc
  have hn := C.length_ge
  let : Nonempty Y := ⟨Classical.choose (repr _ _ (C.adjacent 0 (by omega)))⟩
  have pick (i : ℕ) (hi : i < c.length) :
      ∃ y, C.vertex i ∈ T y ∧ C.vertex ((i+1) % c.length) ∈ T y :=
    repr _ _ (C.adjacent i hi)
  choose! mid hmid using pick
  -- Equality of two selected middles determines the same pair of endpoints.
  have unique (i j : ℕ) (hi : i < c.length) (hj : j < c.length)
      (he : mid i = mid j) : i = j := by
    have hpair : ({C.vertex i, C.vertex ((i+1) % c.length)} : Finset X) = T (mid i) := by
      refine Finset.eq_of_subset_of_card_le ?_ ?_
      · intro u hu
        simp only [Finset.mem_insert, Finset.mem_singleton] at hu
        rcases hu with rfl | rfl
        · exact (hmid i hi).1
        · exact (hmid i hi).2
      · rw [Finset.card_pair (C.adjacent i hi).ne]
        have := pairs (mid i)
        omega
    have hm := hmid j hj
    rw [← he, ← hpair] at hm
    simp only [Finset.mem_insert, Finset.mem_singleton] at hm
    rcases hm with ⟨h₁ | h₁, h₂ | h₂⟩
    · exact ((C.adjacent j hj).ne (h₁.trans h₂.symm)).elim
    · exact C.edge_index_unique hi hj (.inl ⟨h₁.symm, h₂.symm⟩)
    · exact C.edge_index_unique hi hj (.inr ⟨h₂.symm, h₁.symm⟩)
    · exact ((C.adjacent j hj).ne (h₁.trans h₂.symm)).elim
  let R : UniformPathRing G.Adj c.length 2 := {
    length_pos := by decide
    branch := fun i => a (C.vertex i)
    branch_injective := fun hi hj h => C.vertex_injective hi hj (ha h)
    path := fun i j => match j with
      | 0 => a (C.vertex i)
      | 1 => b (mid i)
      | _ => a (C.vertex ((i+1) % c.length))
    start := fun _ _ => rfl
    finish := fun _ _ => rfl
    adjacent := by
      intro i hi j hj
      interval_cases j
      · exact edges _ _ (hmid i hi).1
      · exact (edges _ _ (hmid i hi).2).symm
    path_injective := by
      intro i hi j t hj ht h
      have h₀₁ := sep (C.vertex i) (mid i)
      have h₂₁ := sep (C.vertex ((i+1) % c.length)) (mid i)
      have h₀₂ := ha.ne (C.adjacent i hi).ne
      interval_cases j <;> interval_cases t <;>
        first | rfl | exact (h₀₁ h).elim | exact (h₀₁ h.symm).elim
                  | exact (h₂₁ h).elim | exact (h₂₁ h.symm).elim
                  | exact (h₀₂ h).elim | exact (h₀₂ h.symm).elim
    interior_avoids_branch := by
      intro i _ j hj hj' t _
      obtain rfl : j = 1 := by omega
      exact (sep (C.vertex t) (mid i)).symm
    interiors_disjoint := by
      intro i hi j hj hne u hu hu' v hv hv'
      obtain rfl : u = 1 := by omega
      obtain rfl : v = 1 := by omega
      exact fun h => hne (unique i j hi hj (hb h))
  }
  obtain ⟨v, p, hp, hlen⟩ := R.exists_dyadicCycle (by omega) hl (b := 1) (by decide)
  exact ⟨k+1, v, p, by omega, hp, hlen⟩

end Erdos64
