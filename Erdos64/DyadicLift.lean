module

public import GraphCoverExamples
public import Minimality
public import Mathlib.Dynamics.PeriodicPts.Lemmas

/-!
# Dyadic cycles in permutation covers of arbitrary simple graphs

Follow a base cycle repeatedly. A sheet orbit of size m under its return
permutation gives a simple cycle of exactly m times the base length.
In particular, dyadic cycles lift to dyadic cycles in double covers and
whenever a power of two kills the return permutation.
-/

@[expose] public section

namespace Erdos64.PermutationCover

open Function

variable {V S : Type*} {B : SimpleGraph V} {n : ℕ}

/-- Transport once around an oriented, rooted simple cycle. The modulo
ensures that the final edge returns to the initial base vertex. -/
def returnMap (C : PermutationCover B S) (P : CycleSequence B.Adj n) : Equiv.Perm S :=
  C.along (fun i => P.vertex (i % n)) n

/-- After k laps and j further steps, the lifted sheet is obtained by
applying the length-j prefix to the sheet after k full returns. -/
private theorem laps (C : PermutationCover B S) (P : CycleSequence B.Adj n) (s : S)
    (k j : ℕ) :
    let path := fun i => P.vertex (i % n)
    C.along path (k * n + j) s = C.along path j ((C.returnMap P)^[k] s) := by
  let path := fun i => P.vertex (i % n)
  have shift (a b : ℕ) :
      C.along path (a * n + b) s = C.along path b (C.along path (a * n) s) := by
    induction b with
    | zero => rfl
    | succ b ih =>
      rw [← Nat.add_assoc, along_succ_apply, ih, along_succ_apply]
      simp only [path, Nat.mul_add_mod_self_right, Nat.add_assoc]
  have full (a : ℕ) : C.along path (a * n) s = (C.returnMap P)^[a] s := by
    induction a with
    | zero => simp
    | succ a ih => rw [Nat.succ_mul, shift, ih, iterate_succ_apply']; rfl
  exact (shift k j).trans (congrArg (C.along path j) (full k))

/-- An exact sheet period gives an exact simple cycle length. This also
works for an infinite sheet set with a finite return orbit. -/
theorem cycle_of_period (C : PermutationCover B S) (P : CycleSequence B.Adj n) (s : S)
    {m : ℕ} (hm : 0 < m) (he : minimalPeriod (C.returnMap P) s = m) :
    ∃ (v : V × S) (w : C.graph.Walk v v), w.IsCycle ∧ w.length = m * n := by
  subst m
  let T := C.returnMap P
  let m := minimalPeriod T s
  let path := fun i => P.vertex (i % n)
  let L := C.liftPath path s
  have hn : 0 < n := lt_of_lt_of_le (by decide : 0 < 3) P.length_ge
  have closed : L (m * n) = L 0 := by
    apply Prod.ext
    · simp [L, path]
    · have ht : T^[m] s = s := isPeriodicPt_minimalPeriod T s
      exact (C.laps P s m 0).trans ht
  have hinj {i j : ℕ} (hi : i < m * n) (hj : j < m * n) (h : L i = L j) : i = j := by
    have hr := P.vertex_injective (Nat.mod_lt i hn) (Nat.mod_lt j hn) (congrArg Prod.fst h)
    have hi' := C.laps P s (i / n) (i % n)
    have hj' := C.laps P s (j / n) (j % n)
    rw [Nat.div_add_mod', hr] at hi'
    rw [Nat.div_add_mod'] at hj'
    have ht := (C.along path (j % n)).injective
      (hi'.symm.trans ((congrArg Prod.snd h).trans hj'))
    have hq := (iterate_eq_iterate_iff_of_lt_minimalPeriod
      ((Nat.div_lt_iff_lt_mul hn).mpr hi) ((Nat.div_lt_iff_lt_mul hn).mpr hj)).mp ht
    have eq := Nat.div_add_mod' i n
    rw [hr, hq] at eq
    exact eq.symm.trans (Nat.div_add_mod' j n)
  have hadj (i : ℕ) (hi : i < m * n) : C.graph.Adj (L i) (L ((i + 1) % (m * n))) := by
    have h : C.graph.Adj (L i) (L (i + 1)) := by
      apply C.liftPath_adj
      simpa only [path, Nat.mod_add_mod] using P.adjacent (i % n) (Nat.mod_lt _ hn)
    rcases (Nat.succ_le_of_lt hi).eq_or_lt with heq | hlt
    · change i + 1 = m * n at heq
      rw [heq, Nat.mod_self]
      rwa [heq, closed] at h
    · rwa [Nat.mod_eq_of_lt hlt]
  have hsize : 3 ≤ m * n := P.length_ge.trans (Nat.le_mul_of_pos_left n hm)
  exact CycleSequence.exists_isCycle ⟨hsize, L, hinj, hadj⟩

/-- For a finite sheet set every starting sheet gives a simple lift with
length controlled by the minimal period of the actual return permutation. -/
theorem cycle_lifts [Finite S] (C : PermutationCover B S) {v : V} (p : B.Walk v v)
    (hp : p.IsCycle) (s : S) :
    ∃ (u : V × S) (w : C.graph.Walk u u), w.IsCycle ∧
      w.length = minimalPeriod (C.returnMap (CycleSequence.ofWalk p hp)) s * p.length :=
  C.cycle_of_period (CycleSequence.ofWalk p hp) s
    (minimalPeriod_pos_of_mem_periodicPts ((C.returnMap _).injective.mem_periodicPts s)) rfl

/-- It is enough for one sheet to return after a power of two laps of
one dyadic base cycle. The first return divides this power of two. -/
theorem hasDyadicCycle_of_return (C : PermutationCover B S) (P : CycleSequence B.Adj n)
    {k t : ℕ} (hk : 2 ≤ k) (hn : n = 2 ^ k) (s : S)
    (h : (C.returnMap P ^ (2 ^ t : ℕ)) s = s) : HasDyadicCycle C.graph := by
  have hp : IsPeriodicPt (C.returnMap P) (2 ^ t) s := h
  obtain ⟨j, _, hj⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hp.minimalPeriod_dvd
  obtain ⟨v, w, hw, hl⟩ := C.cycle_of_period P s (by positivity) hj
  exact ⟨j + k, v, w, by omega, hw, hl.trans (dyadic_mul rfl hn)⟩

/-- One need only test return permutations of dyadic simple cycles. -/
def DyadicReturns (C : PermutationCover B S) : Prop :=
  ∀ {n : ℕ} (P : CycleSequence B.Adj n), (∃ k : ℕ, 2 ≤ k ∧ n = 2 ^ k) →
    ∃ t : ℕ, C.returnMap P ^ (2 ^ t : ℕ) = 1

theorem hasDyadicCycle_of_dyadicReturns [Nonempty S] (C : PermutationCover B S)
    (hr : C.DyadicReturns) (hb : HasDyadicCycle B) : HasDyadicCycle C.graph := by
  obtain ⟨k, v, p, hk, hp, hl⟩ := hb
  obtain ⟨s⟩ := ‹Nonempty S›
  let P := CycleSequence.ofWalk p hp
  obtain ⟨t, ht⟩ := hr P ⟨k, hk, hl⟩
  exact C.hasDyadicCycle_of_return P (t := t) hk hl s (by rw [ht]; rfl)

/-- If every cycle return permutation has power-of-two order, every
dyadic cycle in the base yields a dyadic cycle upstairs. -/
theorem hasDyadicCycle_of_order [Nonempty S] (C : PermutationCover B S)
    (ho : ∀ {n : ℕ} (P : CycleSequence B.Adj n), ∃ t : ℕ, orderOf (C.returnMap P) = 2 ^ t)
    (hb : HasDyadicCycle B) : HasDyadicCycle C.graph := by
  apply C.hasDyadicCycle_of_dyadicReturns _ hb
  intro n P _
  obtain ⟨t, ht⟩ := ho P
  exact ⟨t, ht ▸ pow_orderOf_eq_one _⟩

/-- Every permutation of two sheets has square one. -/
theorem double_dyadicReturns (C : PermutationCover B (Fin 2)) : C.DyadicReturns := by
  intro n P _
  refine ⟨1, ?_⟩
  have h : C.returnMap P ^ Fintype.card (Equiv.Perm (Fin 2)) = 1 := pow_card_eq_one
  simpa [Fintype.card_perm] using h

theorem hasDyadicCycle_double (C : PermutationCover B (Fin 2)) (hb : HasDyadicCycle B) :
    HasDyadicCycle C.graph :=
  C.hasDyadicCycle_of_dyadicReturns C.double_dyadicReturns hb

/-- Projection preserves every degree and simple dyadic cycles lift.
Consequently a nontrivial cover satisfying this return condition cannot
be a globally smallest counterexample, even without regularity. -/
theorem not_counterexampleOrderMinimal {V S : Type} [Fintype V] [Nonempty V]
    [Fintype S] [Nontrivial S] [DecidableEq S] {B : SimpleGraph V} [DecidableRel B.Adj]
    (C : PermutationCover B S) (hr : C.DyadicReturns) (hd : 3 ≤ C.graph.minDegree)
    (hf : ¬HasDyadicCycle C.graph) : ¬ CounterexampleOrderMinimal C.graph := by
  intro hmin
  obtain ⟨s⟩ := (inferInstance : Nonempty S)
  have hbase : 3 ≤ B.minDegree := by
    apply B.le_minDegree_of_forall_le_degree
    intro v
    have h := hd.trans (C.graph.minDegree_le_degree (v, s))
    rwa [C.degree_eq_base] at h
  have hcard := hmin V B hbase (mt (C.hasDyadicCycle_of_dyadicReturns hr) hf)
  rw [Fintype.card_prod] at hcard
  have hlt := Nat.mul_lt_mul_of_pos_left (Fintype.one_lt_card (α := S)) (Fintype.card_pos (α := V))
  rw [Nat.mul_one] at hlt
  exact hlt.not_ge hcard

end Erdos64.PermutationCover
