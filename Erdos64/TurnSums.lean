module

public import Erdos64.PentagonExpansion
public import Mathlib.Data.Nat.Log

/-!
# One or two far turns on rings of pentagons

A two-edge link gives lengths 3 or 6 together with the preceding near
turn, 4 or 5 with a far turn. Each direct link reduces either option
by one. We specify the number of longer arcs of each kind first.
-/

@[expose] public section
namespace Erdos64
open Finset

private theorem turn_power (L : ℕ) (hL : 4 ≤ L) (h3 : 3 ∣ L) :
    ∃ k : ℕ, 2 ≤ k ∧ L < 2^k ∧ 2^k + 2 ≤ 2*L ∧ 2 ∣ 2^k ∧ ¬3 ∣ 2^k := by
  have nonzero : L ≠ 0 := by omega
  have hlog : 2 ≤ Nat.log 2 L :=
    (Nat.le_log_iff_pow_le (by decide : 1 < 2) nonzero).mpr hL
  have hp (j : ℕ) : ¬3 ∣ 2^j :=
    fun h => (by decide : ¬3 ∣ 2) (Nat.prime_three.dvd_of_dvd_pow h)
  have strict : 2 ^ Nat.log 2 L < L :=
    lt_of_le_of_ne (Nat.pow_log_le_self 2 nonzero) (fun e => hp _ (e.symm ▸ h3))
  refine ⟨(Nat.log 2 L).succ, by omega, Nat.lt_pow_succ_log_self (by decide) L,
    ?_, ?_, hp _⟩ <;> rw [pow_succ] <;> omega

/-- In a ring of m pentagons with b direct links and f far turns, x and y
are the numbers of near and far turns respectively using the longer arc. -/
theorem pentagon_turn_counts (m b f : ℕ) (hm : 2 ≤ m) (hb : b ≤ m)
    (div : 3 ∣ b) (turns : f = 1 ∨ f = 2 ∧ 2 ∣ (m-b)) :
    ∃ k x y : ℕ, 2 ≤ k ∧ x ≤ m-f ∧ y ≤ f ∧ 3*m + f + 3*x + y = 2^k + b := by
  obtain ⟨k, hk, hlo, hhi, heven, hthree⟩ :=
    turn_power (3*m-b) (by omega) (by omega)
  let d := 2^k + b - (3*m + f)
  refine ⟨k, d / 3, d % 3, hk, ?_, ?_, ?_⟩ <;>
    dsimp [d] <;> rcases turns with h | ⟨h, hp⟩ <;> omega

private theorem count_sum {m : ℕ} {s : Finset ℕ} (sub : s ⊆ range m) (d : ℕ) :
    (∑ i ∈ range m, if i ∈ s then d else 0) = s.card * d := by
  rw [sum_ite_mem (range m) s (fun _ => d), inter_eq_right.mpr sub, sum_const, smul_eq_mul]

private theorem turn_weights {m : ℕ} (hm : 2 ≤ m)
    (enter leave : ℕ → Fin 5) (direct far : Finset ℕ)
    (hd : direct ⊆ range m) (hf : far ⊆ range m)
    (near : ∀ i, i < m → (pentagonNear (enter i) (leave i) ↔ i ∉ far))
    (div : 3 ∣ direct.card) (turns : far.card = 1 ∨ far.card = 2 ∧ 2 ∣ (m-direct.card)) :
    ∃ (k : ℕ) (w : ℕ → ℕ), 2 ≤ k ∧
      (∀ i, i < m → pentagonWeight (enter i) (leave i) (w i)) ∧
      (∑ i ∈ range m, (w i + if i ∈ direct then 0 else 1)) = 2^k := by
  obtain ⟨k,x,y,hk,hx,hy,balance⟩ :=
    pentagon_turn_counts m direct.card far.card hm (by simpa using card_le_card hd) div turns
  have hn : x ≤ (range m \ far).card := by
    rw [card_sdiff_of_subset hf, card_range]; exact hx
  obtain ⟨S, hS, hs⟩ := exists_subset_card_eq hn
  obtain ⟨T, hT, ht⟩ := exists_subset_card_eq hy
  let w (i : ℕ) := 2 + (if i ∈ far then 1 else 0) +
    (if i ∈ S then 3 else 0) + (if i ∈ T then 1 else 0)
  refine ⟨k,w,hk,?_,?_⟩
  · intro i hi
    have c := near i hi
    by_cases f : i ∈ far
    · have no : i ∉ S := fun j => (mem_sdiff.mp (hS j)).2 f
      by_cases ht : i ∈ T <;> simp [pentagonWeight, c, w, f, no, ht]
    · have no : i ∉ T := fun j => f (hT j)
      by_cases hs : i ∈ S <;> simp [pentagonWeight, c, w, f, no, hs]
  · have ds : (∑ i ∈ range m, if i ∈ direct then 0 else 1) + direct.card = m := by
      have key : (∑ i ∈ range m, ((if i ∈ direct then 0 else 1) +
          (if i ∈ direct then 1 else 0))) = m := by
        rw [sum_congr rfl (g := fun _ => 1) (by intros i _; split <;> rfl)]
        simp
      rw [sum_add_distrib, count_sum hd, mul_one] at key
      exact key
    have ss : S ⊆ range m := hS.trans sdiff_subset
    dsimp only [w]
    rw [sum_add_distrib, sum_add_distrib, sum_add_distrib, sum_add_distrib,
      count_sum hf, count_sum ss, count_sum (hT.trans hf), hs, ht,
      sum_const, smul_eq_mul, card_range]
    omega

/-- Lift a ring of m disjoint pentagons with links of one or two edges.
The tag records each pentagon and the optional interior vertex of its
outgoing link. There are no degree or minimality assumptions. -/
theorem pentagon_turn_cycle {V : Type} (G : SimpleGraph V) (m : ℕ) (hm : 2 ≤ m)
    (tag : V → ℕ) (node : ℕ → Fin 5 → V) (enter leave : ℕ → Fin 5) (middle : ℕ → V)
    (direct far : Finset ℕ) (hd : direct ⊆ range m) (hf : far ⊆ range m)
    (loc : ∀ i, i < m → ∀ a, tag (node i a) = i)
    (inj : ∀ i, i < m → Function.Injective (node i))
    (sides : ∀ i, i < m → ∀ a b, pentagonNear a b → G.Adj (node i a) (node i b))
    (turn : ∀ i, i < m → enter i ≠ leave i)
    (near : ∀ i, i < m → (pentagonNear (enter i) (leave i) ↔ i ∉ far))
    (one : ∀ i ∈ direct, G.Adj (node i (leave i)) (node ((i+1)%m) (enter ((i+1)%m))))
    (two : ∀ i, i < m → i ∉ direct → tag (middle i) = i ∧ (∀ a, middle i ≠ node i a) ∧
      G.Adj (node i (leave i)) (middle i) ∧ G.Adj (middle i) (node ((i+1)%m) (enter ((i+1)%m))))
    (div : 3 ∣ direct.card) (turns : far.card = 1 ∨ far.card = 2 ∧ 2 ∣ (m-direct.card)) :
    HasDyadicCycle G := by
  obtain ⟨k,w,hk,hw,total⟩ := turn_weights hm enter leave direct far hd hf near div turns
  have pos (i : ℕ) (hi : i < m) : 0 < w i := by
    by_cases h : pentagonNear (enter i) (leave i)
    · have := (hw i hi).1 h; omega
    · have := (hw i hi).2 h; omega
  have arc (i : ℕ) : ∃ p : ℕ → Fin 5, i < m → p 0 = enter i ∧ p (w i-1) = leave i ∧
      (∀ j l, j < w i → l < w i → p j = p l → j = l) ∧
      ∀ j, j+1 < w i → pentagonNear (p j) (p (j+1)) := by
    by_cases hi : i < m
    · obtain ⟨p, spec⟩ := pentagon_arc _ _ (turn i hi) (w i) (hw i hi)
      exact ⟨p, fun _ => spec⟩
    · exact ⟨fun _ => 0, fun h => (hi h).elim⟩
  choose p hp using arc
  let len (i : ℕ) := w i + if i ∈ direct then 0 else 1
  let x (i j : ℕ) := if j < w i then node i (p i j) else middle i
  have start (i : ℕ) (hi : i < m) : x i 0 = node i (enter i) := by
    rw [show x i 0 = node i (p i 0) from ite_eq_left (pos i hi), (hp i hi).1]
  have last (i : ℕ) (hi : i < m) : x i (w i-1) = node i (leave i) := by
    have := pos i hi
    simp only [x, ite_eq_left (show w i-1 < w i by omega), (hp i hi).2.1]
  have extra (i j : ℕ) (hj : j < len i) (e : ¬j < w i) : i ∉ direct ∧ j = w i := by
    dsimp only [len] at hj
    split at hj
    · omega
    · exact ⟨by assumption, by omega⟩
  let R : VariableRing G tag m := {
    length := len
    pos := fun i hi => (pos i hi).trans_le (Nat.le_add_right _ _)
    vertex := x
    within := by
      intro i hi j hj
      rw [start i hi, loc i hi]
      by_cases e : j < w i
      · exact (congrArg tag (ite_eq_left e)).trans (loc i hi _)
      · rw [show x i j = middle i from ite_eq_right e]
        exact (two i hi (extra i j hj e).1).1
    separate := by
      intro i j hi hj eq
      rwa [start i hi, start j hj, loc i hi, loc j hj] at eq
    inj := by
      intro i hi j l hj hl eq
      dsimp only [x] at eq
      split at eq <;> rename_i h <;> split at eq <;> rename_i h'
      · exact (hp i hi).2.2.1 _ _ h h' (inj i hi eq)
      · exact ((two i hi (extra i l hl h').1).2.1 _ eq.symm).elim
      · exact ((two i hi (extra i j hj h).1).2.1 _ eq).elim
      · exact (extra i j hj h).2.trans (extra i l hl h').2.symm
    inside := by
      intro i hi j hj
      by_cases e : j+1 < w i
      · have first : j < w i := by omega
        simp only [x, ite_eq_left first, ite_eq_left e]
        exact sides i hi _ _ ((hp i hi).2.2.2 j e)
      · obtain ⟨hd, he⟩ := extra i (j+1) hj e
        rw [show x i (j+1) = middle i from ite_eq_right e, show j = w i-1 by omega, last i hi]
        exact (two i hi hd).2.2.1
    across := by
      intro i hi
      rw [start _ (Nat.mod_lt _ (by omega : 0 < m))]
      by_cases h : i ∈ direct
      · rw [show len i = w i by simp [len,h], last i hi]
        exact one i h
      · rw [show len i - 1 = w i by simp [len,h],
          show x i (w i) = middle i from ite_eq_right (lt_irrefl _)]
        exact (two i hi h).2.2.2
  }
  have len_eq : (∑ i ∈ range m, R.length i) = 2^k := total
  have lower : 2^2 ≤ (2:ℕ)^k := Nat.pow_le_pow_right (by decide) hk
  obtain ⟨v,q,hq,eq⟩ := R.exists_isCycle_of_sum (by omega)
  exact ⟨k,v,q,hk,hq,eq.trans len_eq⟩

end Erdos64
