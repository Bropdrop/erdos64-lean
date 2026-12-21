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
theorem cycle16_many (D : Branches G S) (many : 8 < S.card) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = 16 := by
  obtain ⟨x,hx,y,hy,hopp⟩ := opposite D many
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

theorem cycle16 (D : Branches G S) {v : ℕ} (lo : 31 ≤ v) (hi : v ≤ 34)
    (outside : v - 15 ≤ S.card + 3*(v-31)) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = 16 :=
  cycle16_many D (by omega)

/-- A and B are the outside lines meeting the respective branches.
A line need not meet the third branch. -/
theorem cycle16_inter [DecidableEq V] (A B : Finset V)
    (D : Branches G (A ∩ B)) {v : ℕ} (hi : v ≤ 38)
    (first : A.card = 16) (second : B.card = 16)
    (outside : (A ∪ B).card ≤ v-15) :
    ∃ (x : V) (p : G.Walk x x), p.IsCycle ∧ p.length = 16 := by
  have h := Finset.card_union_add_card_inter A B
  exact cycle16_many D (by omega)

/-- At side 39 the extremal intersection size 8 must occur for every
point and every branch pair. The number of point/ten-cycle incidences
would then be 39 * 24, which is impossible modulo 5. As in the other
lemmas, extracting the finite incidence data is a written argument. -/
theorem cycle16_39 [DecidableEq V] {P E : Type} [Fintype P] [Fintype E]
    (atPoint : P → E → Bool) (size : Fintype.card P = 39)
    (five : ∀ c, (Finset.univ.filter fun p => atPoint p c).card = 5)
    (A B : P → Fin 3 → Finset V)
    (D : ∀ p i, Branches G (A p i ∩ B p i))
    (first : ∀ p i, (A p i).card = 16) (second : ∀ p i, (B p i).card = 16)
    (outside : ∀ p i, (A p i ∪ B p i).card ≤ 24)
    (count : ∀ p, (Finset.univ.filter fun c => atPoint p c).card =
      ∑ i : Fin 3, (A p i ∩ B p i).card) :
    ∃ (x : V) (q : G.Walk x x), q.IsCycle ∧ q.length = 16 := by
  by_contra h
  have eight (p : P) (i : Fin 3) : (A p i ∩ B p i).card = 8 := by
    have upper := mt (cycle16_many (D p i)) h
    have := Finset.card_union_add_card_inter (A p i) (B p i)
    rw [first, second] at this
    have lower := outside p i
    omega
  have point (p : P) : (∑ c : E, if atPoint p c then 1 else 0 : ℕ) = 24 := by
    rw [← Finset.sum_filter]
    simp [count, eight]
  have cycle (c : E) : (∑ p : P, if atPoint p c then 1 else 0 : ℕ) = 5 := by
    rw [← Finset.sum_filter]
    simp [five]
  have eq := Finset.sum_comm (s := (Finset.univ : Finset P))
    (t := (Finset.univ : Finset E)) (f := fun p c => if atPoint p c then (1 : ℕ) else 0)
  simp only [point, cycle, Finset.sum_const, Finset.card_univ, size, smul_eq_mul] at eq
  omega

#print axioms opposite
#print axioms cycle16
#print axioms cycle16_inter
#print axioms cycle16_39
end Erdos64.Cap34
