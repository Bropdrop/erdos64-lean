module

public import Erdos64.PentagonTrace
public import Erdos64.PeriodicCount
public import Erdos64.ThirdSum

/-!
# Closing a suffix using specified contacts

At the last block we can choose a new arrival corner while keeping
the departure corner of the preceding block. Closing the suffix then
uses the specified link back to an earlier block. Only that earlier
block can have coincident contacts.
-/

@[expose] public section

namespace Erdos64

theorem PentagonTrace.bad {V W : Type} {G : SimpleGraph V} {π : V → W}
    {D : PentagonSystem G π} {r : W} {t : ℕ} (P : PentagonTrace D r t)
    (free : ¬HasDyadicCycle G) (s : ℕ) (hs : s+1<t) (a b c : Fin 5)
    (prev : G.Adj (D.node (P.v (t-1)) (P.leave (t-1))) (D.node (P.v t) a))
    (turn : a ≠ b ∧ (¬pentagonNear a b ↔ t%3=0))
    (e : G.Adj (D.node (P.v t) b) (D.node (P.v s) c)) :
    (s+4=t ∧ c ≠ P.leave s ∧ t%3 ≠ 0) ∨
    (s+2=t ∧ (c = P.leave s ∨ (pentagonNear c (P.leave s) ∧ s%3 = 0))) := by
  classical
  let n := t-s+1
  have hn : 3 ≤ n := by dsimp [n]; omega
  have endEq : s+(n-1) = t := by dsimp [n]; omega
  let next := fun i => (i+1)%n
  have ns (i) : next i < n := Nat.mod_lt _ (by omega)
  have normal (i) (h : i<n-1) : next i = i+1 := Nat.mod_eq_of_lt (by omega)
  have last : next (n-1) = 0 := by simp [next, Nat.sub_add_cancel (show 1 ≤ n by omega)]
  let block := fun i => P.v (s+next i)
  let enter := fun i => if i=n-2 then a else if i=n-1 then c else P.enter (s+i+1)
  let leave := fun i => if i=n-2 then b else if i=n-1 then P.leave s else P.leave (s+i+1)
  have block_eq (i) (h : i<n-1) : block i = P.v (s+i+1) := by
    simp [block, normal i h, Nat.add_assoc]
  have earlier (i) (h : i<n-2) :
      enter i = P.enter (s+i+1) ∧ leave i = P.leave (s+i+1) := by
    simp [enter,leave,show i ≠ n-2 by omega,show i ≠ n-1 by omega]
  have tip : block (n-2) = P.v t ∧ enter (n-2) = a ∧ leave (n-2) = b := by
    rw [block_eq _ (by omega), show s+(n-2)+1=t by omega]
    simp [enter,leave]
  have closing : block (n-1) = P.v s ∧ enter (n-1) = c ∧ leave (n-1) = P.leave s := by
    simp [block,last,enter,leave,show n-1 ≠ n-2 by omega]
  let R : PentagonRun D n := {
    block := block
    enter := enter
    leave := leave
    distinct := by
      intro i j hi hj eq
      have he := P.inj (s+next i) (s+next j)
        (by have := ns i; omega) (by have := ns j; omega) eq
      have mod : i+1 ≡ j+1 [MOD n] := Nat.add_left_cancel he
      exact (Nat.ModEq.add_right_cancel' 1 mod).eq_of_lt_of_lt hi hj
    link := by
      intro i hi
      change G.Adj (D.node (block i) (leave i)) (D.node (block (next i)) (enter (next i)))
      by_cases h : i=n-1
      · rw [h,last,closing.1,closing.2.2,block_eq _ (by omega),(earlier 0 (by omega)).1]
        exact P.link s (by omega)
      rw [normal i (by omega)]
      by_cases h' : i=n-2
      · rw [show i+1=n-1 by omega,h',tip.1,tip.2.2,closing.1,closing.2.1]
        exact e
      rw [block_eq i (by omega),(earlier i (by omega)).2]
      by_cases h'' : i+1=n-2
      · rw [h'',tip.1,tip.2.1,show s+i+1=t-1 by omega]
        exact prev
      rw [block_eq (i+1) (by omega),(earlier (i+1) (by omega)).1]
      exact P.link (s+i+1) (by omega)
  }
  let near := fun i => pentagonNear (R.enter i) (R.leave i)
  let same := c = P.leave s
  have sched (i) (hi : i<n-1) :
      R.enter i ≠ R.leave i ∧ (¬near i ↔ (s+i+1)%3 = 0) := by
    change enter i ≠ leave i ∧ (¬pentagonNear (enter i) (leave i) ↔ (s+i+1)%3 = 0)
    by_cases h : i=n-2
    · rw [h,tip.2.1,tip.2.2,show s+(n-2)+1=t by omega]
      exact turn
    rw [(earlier i (by omega)).1,(earlier i (by omega)).2]
    exact P.rule (s+i+1) (by omega) (by omega)
  obtain ⟨lo,hi⟩ := third_count n s (fun i => ¬near i) (fun i h => (sched i h).2)
  rcases third_weights hn near lo hi same with ⟨w,k,hw,hk,len⟩ | ⟨h,hne,hlim⟩ | ⟨h,hbad⟩
  · have good (i) (hi : i<n) : R.valid i (w i) := by
      have eq : R.enter i = R.leave i ↔ i=n-1 ∧ same := by
        by_cases h : i=n-1
        · rw [h]; simp [R,closing.2.1,closing.2.2,same]
        · simp [h, (sched i (by omega)).1]
      exact ⟨fun he => (hw i hi).1 (eq.mp he),fun he => (hw i hi).2 (mt eq.mpr he)⟩
    have big : 2^2 ≤ 2^k := Nat.pow_le_pow_right (by decide) hk
    obtain ⟨v,q,hq,lq⟩ := R.realize w good (by omega)
    exact (free ⟨k,v,q,hk,hq,lq.trans len⟩).elim
  · refine .inl ⟨by omega,hne,?_⟩
    intro ht
    have eq : 0 = 3 := Finset.card_le_one.mp hlim 0
      (Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), (sched 0 (by omega)).2.mpr (by omega)⟩)
      3 (Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), (sched 3 (by omega)).2.mpr (by omega)⟩)
    omega
  · refine .inr ⟨by omega, ?_⟩
    rcases hbad with he | hall
    · exact .inl he
    · have m0 := mt (sched 0 (by omega)).2.mpr (not_not.mpr (hall 0 (by omega)))
      have m1 := mt (sched 1 (by omega)).2.mpr (not_not.mpr (hall 1 (by omega)))
      have hh := hall (n-1) (by omega)
      change pentagonNear (enter (n-1)) (leave (n-1)) at hh
      rw [closing.2.1,closing.2.2] at hh
      exact .inr ⟨hh,by omega⟩

end Erdos64
