module

public import Erdos64.PentagonExpansion

/-!
# A path with specified links between successive pentagons

Only the internal turns of a path have a prescribed type. On extending a
path we may change the contact at its endpoint for the last incoming link
while keeping the contact at the preceding block fixed.
-/

@[expose] public section

namespace Erdos64

structure PentagonTrace {V W : Type} {G : SimpleGraph V} {π : V → W}
    (D : PentagonSystem G π) (r : W) (t : ℕ) where
  v : ℕ → W
  enter : ℕ → Fin 5
  leave : ℕ → Fin 5
  pos : 1 ≤ t
  start : v 0 = r
  inj : ∀ i j, i ≤ t → j ≤ t → v i = v j → i = j
  link : ∀ i, i < t → G.Adj (D.node (v i) (leave i)) (D.node (v (i+1)) (enter (i+1)))
  rule : ∀ i, 1 ≤ i → i < t → enter i ≠ leave i ∧ (¬pentagonNear (enter i) (leave i) ↔ i%3 = 0)

variable {V W : Type} {G : SimpleGraph V} {π : V → W}
  {D : PentagonSystem G π} {r : W} {t : ℕ}

/-- The vertex bound also controls paths with arbitrary link choices. -/
theorem PentagonTrace.bound [Fintype W] (P : PentagonTrace D r t) :
    t ≤ Fintype.card W := by
  have h := Fintype.card_le_of_injective (fun i : Fin (t+1) => P.v i.val) (by
    intro i j hij
    exact Fin.ext (P.inj _ _ (Nat.le_of_lt_succ i.isLt) (Nat.le_of_lt_succ j.isLt) hij))
  rw [Fintype.card_fin] at h
  omega

/-- Choose a longest path among all choices of the blocks and linking edges. -/
theorem PentagonSystem.maxTrace [Fintype W] (D : PentagonSystem G π) (r : W)
    (start : ∃ w i j, r ≠ w ∧ G.Adj (D.node r i) (D.node w j)) :
    ∃ t, Nonempty (PentagonTrace D r t) ∧ ∀ t', PentagonTrace D r t' → t' ≤ t := by
  classical
  let ok := fun t => Nonempty (PentagonTrace D r t)
  have first : ok 1 := by
    obtain ⟨w, i, j, h, e⟩ := start
    refine ⟨fun k => if k = 0 then r else w, fun _ => j, fun _ => i, le_rfl, rfl, ?_, ?_, ?_⟩
    · intro a b ha hb hab
      rcases (show a = 0 ∨ a = 1 by omega) with rfl | rfl <;>
        rcases (show b = 0 ∨ b = 1 by omega) with rfl | rfl
      · rfl
      · exact (h hab).elim
      · exact (h hab.symm).elim
      · rfl
    · intro k hk
      rw [show k = 0 by omega]
      exact e
    · intro k hk hk'
      omega
  obtain ⟨P⟩ := first
  refine ⟨Nat.findGreatest ok (Fintype.card W), Nat.findGreatest_spec (P := ok) P.bound ⟨P⟩, ?_⟩
  exact fun _ P' => Nat.le_findGreatest (P := ok) P'.bound ⟨P'⟩

/-- Append a fresh block, with permission to change the final arrival corner. -/
def PentagonTrace.snoc (P : PentagonTrace D r t) (x : W) (a b c : Fin 5)
    (prev : G.Adj (D.node (P.v (t-1)) (P.leave (t-1))) (D.node (P.v t) a))
    (turn : a ≠ b ∧ (¬pentagonNear a b ↔ t%3 = 0))
    (e : G.Adj (D.node (P.v t) b) (D.node x c))
    (fresh : ∀ i, i ≤ t → P.v i ≠ x) : PentagonTrace D r (t+1) where
  v := fun i => if i ≤ t then P.v i else x
  enter := fun i => if i < t then P.enter i else if i = t then a else c
  leave := fun i => if i < t then P.leave i else b
  pos := by omega
  start := by simp [P.start]
  inj := by
    intro i j hi hj h
    split at h <;> split at h
    · exact P.inj i j (by omega) (by omega) h
    · exact (fresh i (by omega) h).elim
    · exact (fresh j (by omega) h.symm).elim
    · omega
  link := by
    intro i hi
    have ht := P.pos
    rcases lt_trichotomy (i+1) t with h | h | h
    · simp only [ite_eq_left (show i ≤ t by omega), ite_eq_left (show i < t by omega),
        ite_eq_left h.le, ite_eq_left h]
      exact P.link i (by omega)
    · rw [h]
      simp only [ite_eq_left (show i ≤ t by omega), ite_eq_left (show i < t by omega),
        ite_eq_left (le_refl t), ite_eq_right (lt_irrefl t)]
      rw [show i = t-1 by omega]
      exact prev
    · rw [show i = t by omega]
      simp
      exact e
  rule := by
    intro i hi hi'
    by_cases h : i < t
    · simp only [ite_eq_left h]
      exact P.rule i hi h
    · rw [show i = t by omega]
      simpa using turn

theorem PentagonTrace.extend (P : PentagonTrace D r t) (x : W) (a b c : Fin 5)
    (prev : G.Adj (D.node (P.v (t-1)) (P.leave (t-1))) (D.node (P.v t) a))
    (turn : a ≠ b ∧ (¬pentagonNear a b ↔ t%3 = 0))
    (e : G.Adj (D.node (P.v t) b) (D.node x c))
    (fresh : ∀ i, i ≤ t → P.v i ≠ x) : Nonempty (PentagonTrace D r (t+1)) :=
  ⟨P.snoc x a b c prev turn e fresh⟩

theorem PentagonTrace.append (P : PentagonTrace D r t) (x : W) (a b c : Fin 5)
    (prev : G.Adj (D.node (P.v (t-1)) (P.leave (t-1))) (D.node (P.v t) a))
    (turn : a ≠ b ∧ (¬pentagonNear a b ↔ t%3 = 0))
    (e : G.Adj (D.node (P.v t) b) (D.node x c))
    (fresh : ∀ i, i ≤ t → P.v i ≠ x) :
    ∃ S : PentagonTrace D r (t+1), S.v (t+1) = x ∧ S.enter (t+1) = c ∧
      ∀ i, i < t → S.v i = P.v i ∧ S.leave i = P.leave i := by
  refine ⟨P.snoc x a b c prev turn e fresh, ?_, ?_, ?_⟩
  · simp [PentagonTrace.snoc]
  · simp [PentagonTrace.snoc]
  · intro i hi
    simp [PentagonTrace.snoc, hi, hi.le]

/-- Skip the penultimate block using a link at the same departure corner. -/
theorem PentagonTrace.shorten (P : PentagonTrace D r t) (ht : 2 ≤ t) (a : Fin 5)
    (e : G.Adj (D.node (P.v (t-2)) (P.leave (t-2))) (D.node (P.v t) a)) :
    ∃ S : PentagonTrace D r (t-1), S.v (t-1) = P.v t ∧ S.enter (t-1) = a ∧
      ∀ i, i ≤ t-2 → S.v i = P.v i ∧ S.leave i = P.leave i := by
  let S : PentagonTrace D r (t-1) := {
    v := fun i => if i < t-1 then P.v i else P.v t
    enter := fun i => if i < t-1 then P.enter i else a
    leave := P.leave
    pos := by omega
    start := (ite_eq_left (show 0 < t-1 by omega)).trans P.start
    inj := by
      intro i j hi hj h
      split at h <;> split at h
      · exact P.inj i j (by omega) (by omega) h
      · have := P.inj i t (by omega) le_rfl h
        omega
      · have := P.inj t j le_rfl (by omega) h
        omega
      · omega
    link := by
      intro i hi
      rw [ite_eq_left hi]
      by_cases h : i+1 < t-1
      · simp only [ite_eq_left h]
        exact P.link i (by omega)
      · simp only [ite_eq_right h]
        rw [show i = t-2 by omega]
        exact e
    rule := by
      intro i hi hi'
      simp only [ite_eq_left hi']
      exact P.rule i hi (by omega)
  }
  refine ⟨S, ?_, ?_, ?_⟩
  · simp [S]
  · simp [S]
  · intro i hi
    simp [S, show i < t-1 by omega]

end Erdos64
