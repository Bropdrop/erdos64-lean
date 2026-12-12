module

public import Erdos64.TerminalCut

/-!
# Doubling cycles with occasional coincident ports

A turn with coincident ports saves one step. If such turns are isolated,
each can be compensated by using the longer route at the following turn.
The resulting cycle is simple because every detour stays inside its fibre.
-/

@[expose] public section

namespace Erdos64

variable {V W : Type}

/-- Crossing edges have fixed ports. Distinct ports at a turn admit both
an edge and a two-edge route in the same fibre. Coincident ports are
forbidden at consecutive turns of a nonbacktracking walk. -/
structure DetourExpansion (G : SimpleGraph V) (Q : SimpleGraph W) where
  proj : V → W
  port : W → W → V
  loc : ∀ b c, Q.Adj b c → proj (port b c) = b
  cross : ∀ b c, Q.Adj b c → G.Adj (port b c) (port c b)
  routes : ∀ a b c, Q.Adj a b → Q.Adj b c → a ≠ c → port b a ≠ port b c →
    G.Adj (port b a) (port b c) ∧
      ∃ z, proj z = b ∧ G.Adj (port b a) z ∧ G.Adj z (port b c)
  separate : ∀ a b c d, Q.Adj a b → Q.Adj b c → Q.Adj c d → a ≠ c → b ≠ d →
    port b a ≠ port b c ∨ port c b ≠ port c d

namespace DetourExpansion

variable {G : SimpleGraph V} {Q : SimpleGraph W}

/-- Interleave two disjoint injective lists with alternating cyclic edges. -/
private theorem interleave {n : ℕ} (hn : 3 ≤ n) (a b : ℕ → V)
    (ab : ∀ i, i < n → G.Adj (a i) (b i))
    (ba : ∀ i, i < n → G.Adj (b i) (a ((i+1) % n)))
    (ha : ∀ i j, i < n → j < n → a i = a j → i = j)
    (hb : ∀ i j, i < n → j < n → b i = b j → i = j)
    (hab : ∀ i j, i < n → j < n → a i ≠ b j) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = n * 2 := by
  let R : UniformPathRing G.Adj n 2 := {
    length_pos := by decide
    branch := a
    branch_injective := fun {_ _} => ha _ _
    path := fun i j => match j with
      | 0 => a i
      | 1 => b i
      | _ => a ((i+1) % n)
    start := fun _ _ => rfl
    finish := fun _ _ => rfl
    adjacent := by
      intro i hi j hj
      interval_cases j
      · exact ab i hi
      · exact ba i hi
    path_injective := by
      intro i hi j k hj hk h
      have h₀₁ := (ab i hi).ne
      have h₁₂ := (ba i hi).ne
      have h₀₂ : a i ≠ a ((i+1) % n) := by
        intro he
        have he' := ha _ _ hi (Nat.mod_lt (i+1) (by omega)) he
        by_cases hlast : i+1 = n
        · rw [hlast, Nat.mod_self] at he'; omega
        · rw [Nat.mod_eq_of_lt (by omega : i+1 < n)] at he'; omega
      interval_cases j <;> interval_cases k <;>
        first | rfl | exact (h₀₁ h).elim | exact (h₀₁ h.symm).elim
                  | exact (h₁₂ h).elim | exact (h₁₂ h.symm).elim
                  | exact (h₀₂ h).elim | exact (h₀₂ h.symm).elim
    interior_avoids_branch := by
      intro i hi j hj hj' k hk
      obtain rfl : j = 1 := by omega
      exact (hab k i hk hi).symm
    interiors_disjoint := by
      intro i hi k hk hne j hj hj' t ht ht'
      obtain rfl : j = 1 := by omega
      obtain rfl : t = 1 := by omega
      exact fun h => hne (hb i k hi hk h)
  }
  exact R.exists_isCycle (by omega)

/-- Expand each turn with distinct ports by the direct edge, except just
after a turn with coincident ports, when the detour restores the lost step.
The output is a simple cycle of exactly twice the original length. -/
theorem exists_isCycle (E : DetourExpansion G Q) {n : ℕ} (C : CycleSequence Q.Adj n) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = n * 2 := by
  classical
  let s := fun i : ℕ => (i+1) % n
  have hs (i : ℕ) : s i < n := Nat.mod_lt _ (by have := C.length_ge; omega)
  have inj (i j : ℕ) (hi : i < n) (hj : j < n) (h : s i = s j) : i = j :=
    (Nat.ModEq.add_right_cancel' 1 (show i+1 ≡ j+1 [MOD n] from h)).eq_of_lt_of_lt hi hj
  have turn (i : ℕ) (hi : i < n) : C.vertex i ≠ C.vertex (s (s i)) := by
    intro h
    have he : i = s i := C.edge_index_unique hi (hs i) (.inr ⟨h, rfl⟩)
    exact (C.adjacent i hi).ne (congrArg C.vertex he)
  -- Turn i is centred at s i, with incoming and outgoing ports x i and y i.
  let x := fun i => E.port (C.vertex (s i)) (C.vertex i)
  let y := fun i => E.port (C.vertex (s i)) (C.vertex (s (s i)))
  let short := fun i => x i = y i
  have px (i : ℕ) (hi : i < n) : E.proj (x i) = C.vertex (s i) :=
    E.loc _ _ (C.adjacent i hi).symm
  have py (i : ℕ) : E.proj (y i) = C.vertex (s i) :=
    E.loc _ _ (C.adjacent _ (hs i))
  have cross (i : ℕ) : G.Adj (y i) (x (s i)) := E.cross _ _ (C.adjacent _ (hs i))
  have isolated (i : ℕ) (hi : i < n) (h : short i) : ¬ short (s i) :=
    (E.separate _ _ _ _ (C.adjacent i hi) (C.adjacent _ (hs i))
      (C.adjacent _ (hs (s i))) (turn i hi) (turn _ (hs i))).resolve_left (fun g => g h)
  have direct (i : ℕ) (hi : i < n) (h : ¬ short i) : G.Adj (x i) (y i) :=
    (E.routes _ _ _ (C.adjacent i hi) (C.adjacent _ (hs i)) (turn i hi) h).1
  have detour (i : ℕ) (hi : i < n) (h : ¬ short i) :
      ∃ z, E.proj z = C.vertex (s i) ∧ G.Adj (x i) z ∧ G.Adj z (y i) :=
    (E.routes _ _ _ (C.adjacent i hi) (C.adjacent _ (hs i)) (turn i hi) h).2
  let : Nonempty V := ⟨x 0⟩
  choose! z hz using detour
  -- Pair i belongs to turn s i. A short turn borrows the next entry
  -- as its second vertex. The next pair then starts at its detour vertex.
  let a := fun i => if short i then z (s i) else x (s i)
  let b := fun i => if short (s i) then x (s (s i)) else y (s i)
  have pa (i : ℕ) (hi : i < n) : E.proj (a i) = C.vertex (s (s i)) := by
    unfold a
    split
    · rename_i h
      exact (hz _ (hs i) (isolated i hi h)).1
    · exact px _ (hs i)
  have ab (i : ℕ) (hi : i < n) : G.Adj (a i) (b i) := by
    unfold a b
    by_cases h : short i
    · have hn := isolated i hi h
      rw [ite_eq_left h, ite_eq_right hn]
      exact (hz _ (hs i) hn).2.2
    · rw [ite_eq_right h]
      split
      · rename_i he
        rw [show x (s i) = y (s i) from he]
        exact cross _
      · exact direct _ (hs i) (by assumption)
  have ba (i : ℕ) (_hi : i < n) : G.Adj (b i) (a (s i)) := by
    unfold b a
    split
    · rename_i h
      exact (hz _ (hs (s i)) (isolated _ (hs i) h)).2.1
    · exact cross _
  have same (i j : ℕ) (hi : i < n) (hj : j < n)
      (h : C.vertex (s i) = C.vertex (s j)) : i = j :=
    inj i j hi hj (C.vertex_injective (hs i) (hs j) h)
  have diff (i j : ℕ) (hi : i < n) (hj : j < n) (hg : ¬ short j) : x i ≠ y j := by
    intro h
    obtain rfl := same i j hi hj ((px i hi).symm.trans ((congrArg E.proj h).trans (py j)))
    exact hg h
  refine interleave C.length_ge a b ab ba ?_ ?_ ?_
  · intro i j hi hj h
    exact inj i j hi hj (same _ _ (hs i) (hs j)
      ((pa i hi).symm.trans ((congrArg E.proj h).trans (pa j hj))))
  · intro i j hi hj h
    unfold b at h
    split at h <;> split at h
    · exact inj i j hi hj (inj _ _ (hs i) (hs j) (same _ _ (hs (s i)) (hs (s j))
        ((px _ (hs (s i))).symm.trans ((congrArg E.proj h).trans (px _ (hs (s j)))))))
    · exact (diff _ _ (hs (s i)) (hs j) (by assumption) h).elim
    · exact (diff _ _ (hs (s j)) (hs i) (by assumption) h.symm).elim
    · exact inj i j hi hj (same _ _ (hs i) (hs j)
        ((py _).symm.trans ((congrArg E.proj h).trans (py _))))
  · intro i j hi hj h
    have he := congrArg E.proj h
    rw [pa i hi] at he
    unfold b at he
    split at he
    · rw [px _ (hs (s j))] at he
      have eq := inj i (s j) hi (hs j) (same _ _ (hs i) (hs (s j)) he)
      subst i
      exact (ba j hj).ne h.symm
    · rw [py] at he
      obtain rfl := inj i j hi hj (same _ _ (hs i) (hs j) he)
      exact (ab i hi).ne h

/-- In particular, a dyadic cycle in the base gives one in the expansion. -/
theorem dyadic (E : DetourExpansion G Q) (h : HasDyadicCycle Q) : HasDyadicCycle G := by
  obtain ⟨k, w, c, hk, hc, hl⟩ := h
  obtain ⟨v, p, hp, hlen⟩ := E.exists_isCycle (CycleSequence.ofWalk c hc)
  exact ⟨k+1, v, p, by omega, hp, by rw [hlen, hl, pow_succ]⟩

end DetourExpansion
end Erdos64
