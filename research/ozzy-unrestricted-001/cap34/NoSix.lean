import CycleTransfer
import Mathlib.Tactic

/-!
Depth-four tree argument for the case without a 6-cycle.
The construction of the tree and the two capacity estimates from a
cubic bipartite graph are written arguments in README.md.
-/

namespace Erdos64.Cap34

variable {V : Type} {G : SimpleGraph V} {S : Finset V}

/-- The two selected branches. For each full outside line in S the path
goes from that line to the branch root in four steps. The bit identifies
which child subtree of the branch root the path enters from. -/
structure Branches (G : SimpleGraph V) (S : Finset V) where
  root : Bool → V
  side : Bool → V → Bool
  path : Bool → V → ℕ → V
  start : ∀ a x, x ∈ S → path a x 0 = x
  finish : ∀ a x, x ∈ S → path a x 4 = root a
  adj : ∀ a x, x ∈ S → ∀ j, j < 4 → G.Adj (path a x j) (path a x (j+1))
  avoid : ∀ a x, x ∈ S → ∀ j, 0 < j → j ≤ 4 → path a x j ∉ S
  meet : ∀ a b x y, x ∈ S → y ∈ S → ∀ i j, 0 < i → i ≤ 4 → 0 < j → j ≤ 4 →
    path a x i = path b y j → a = b ∧ i = j ∧ (i < 4 → side a x = side b y)
  capacity : ∀ a b, (S.filter fun x => side a x = b).card ≤ 8

theorem opposite (D : Branches G S) (many : 8 < S.card) :
    ∃ x ∈ S, ∃ y ∈ S, ∀ a, D.side a x ≠ D.side a y := by
  have varies (a : Bool) (x : V) : ∃ y ∈ S, D.side a x ≠ D.side a y := by
    by_contra! h
    have sub : S ⊆ S.filter (fun y => D.side a y = D.side a x) :=
      fun y hy => Finset.mem_filter.mpr ⟨hy, (h y hy).symm⟩
    exact (not_le.mpr many) ((Finset.card_le_card sub).trans (D.capacity a _))
  obtain ⟨x,hx⟩ := Finset.card_pos.mp (by omega : 0 < S.card)
  obtain ⟨y,hy,ha⟩ := varies false x
  by_cases hb : D.side true x = D.side true y
  · obtain ⟨z,hz,hc⟩ := varies true x
    by_cases hd : D.side false x = D.side false z
    · exact ⟨y,hy,z,hz,by
        intro a
        cases a
        · exact fun h => ha (hd.trans h.symm)
        · exact fun h => hc (hb.trans h)⟩
    · exact ⟨x,hx,z,hz,by intro a; cases a <;> assumption⟩
  · exact ⟨x,hx,y,hy,by intro a; cases a <;> assumption⟩

private def sideIndex (i : ℕ) : Bool := decide (i = 1)
private def pos (j : ℕ) := if j ≤ 4 then j else 8-j

/-- Opposite choices in both branches give an actual simple 16-cycle. -/
theorem cycle16 (D : Branches G S) {v : ℕ} (lo : 31 ≤ v) (hi : v ≤ 34)
    (outside : v - 15 ≤ S.card + 3*(v-31)) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = 16 := by
  obtain ⟨x,hx,y,hy,hopp⟩ := opposite D (by omega)
  have hne : x ≠ y := fun h => hopp false (congrArg (D.side false) h)
  let tip (i : ℕ) := if i = 0 then x else y
  have mem (i : ℕ) : tip i ∈ S := by unfold tip; split <;> assumption
  let endAt (i j : ℕ) := if j ≤ 4 then tip i else tip ((i+1)%2)
  have endmem (i j : ℕ) : endAt i j ∈ S := by unfold endAt; split <;> exact mem _
  let walk (i j : ℕ) := D.path (sideIndex i) (endAt i j) (pos j)
  have start (i : ℕ) : walk i 0 = tip i := D.start _ _ (mem _)
  have finish (i : ℕ) : walk i 8 = tip ((i+1)%2) := D.start _ _ (mem _)
  have interior (i j : ℕ) (hj : 0 < j) (hj' : j < 8) : walk i j ∉ S :=
    D.avoid _ _ (endmem i j) _ (by unfold pos; split <;> omega) (by unfold pos; split <;> omega)
  suffices Nonempty (UniformPathRing G.Adj 2 8) by
    obtain ⟨ring⟩ := this
    exact ring.exists_isCycle (by decide)
  refine ⟨{
    length_pos := by decide
    branch := tip
    branch_injective := ?_
    path := walk
    start := fun i _ => start i
    finish := fun i _ => finish i
    adjacent := ?_
    path_injective := ?_
    interior_avoids_branch := ?_
    interiors_disjoint := ?_ }⟩
  · intro i k hi hk heq
    interval_cases i <;> interval_cases k <;> simp_all [tip, Ne.symm hne]
  · intro i _ j hj
    by_cases h : j < 4
    · simpa [walk, endAt, pos, show j ≤ 4 by omega, show j+1 ≤ 4 by omega] using
        D.adj (sideIndex i) (tip i) (mem _) j h
    · let t := tip ((i+1)%2)
      have tail : walk i j = D.path (sideIndex i) t (8-j) := by
        by_cases he : j = 4
        · subst j
          exact (D.finish _ _ (mem _)).trans (D.finish _ _ (mem _)).symm
        simp [walk, endAt, pos, t, show ¬j ≤ 4 by omega]
      rw [tail, show 8-j = (8-(j+1))+1 by omega]
      simpa [walk, endAt, pos, t, show ¬j+1 ≤ 4 by omega] using
        (D.adj (sideIndex i) t (mem _) (8-(j+1)) (by omega)).symm
  · intro i hi j k hj hk eq
    by_cases hjb : j = 0 ∨ j = 8
    · rcases hjb with rfl | rfl <;> first | rw [start] at eq | rw [finish] at eq
      all_goals
        by_cases hkb : k = 0 ∨ k = 8
        · rcases hkb with rfl | rfl <;> interval_cases i <;>
            simp_all [tip, Ne.symm hne]
        · exact False.elim (interior i k (by omega) (by omega) (eq ▸ mem _))
    by_cases hkb : k = 0 ∨ k = 8
    · rcases hkb with rfl | rfl
      · exact False.elim (interior i j (by omega) (by omega) (by rw [eq, start]; exact mem _))
      · exact False.elim (interior i j (by omega) (by omega) (by rw [eq, finish]; exact mem _))
    have hpos (s : ℕ) (hs : 0 < s) (ht : s < 8) : 0 < pos s ∧ pos s ≤ 4 := by
      unfold pos
      split <;> omega
    obtain ⟨_,same,hs⟩ := D.meet _ _ _ _ (endmem i j) (endmem i k) (pos j) (pos k)
      (hpos j (by omega) (by omega)).1 (hpos j (by omega) (by omega)).2
      (hpos k (by omega) (by omega)).1 (hpos k (by omega) (by omega)).2 eq
    by_contra hn
    unfold pos at same
    have hc := hs (by unfold pos; split_ifs at * <;> omega)
    unfold endAt at hc
    split_ifs at same hc <;> try omega
    all_goals interval_cases i <;> simp [tip] at hc <;>
      first | exact hopp _ hc | exact hopp _ hc.symm
  · intro i _ j hj ht k _ he
    apply interior i j hj ht
    rw [he]
    exact mem _
  · intro i hi k hk hne' j hj ht u hu hv eq
    have posBound (s : ℕ) (hs : 0 < s) (ht' : s < 8) : 0 < pos s ∧ pos s ≤ 4 := by
      unfold pos
      split <;> omega
    have same := (D.meet _ _ _ _ (endmem i j) (endmem k u) (pos j) (pos u)
      (posBound j hj ht).1 (posBound j hj ht).2 (posBound u hu hv).1 (posBound u hu hv).2 eq).1
    interval_cases i <;> interval_cases k <;> simp_all [sideIndex]

#print axioms opposite
#print axioms cycle16
end Erdos64.Cap34
