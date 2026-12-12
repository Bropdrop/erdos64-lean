module

public import Erdos64.MatchingLift

@[expose] public section

/-!
# The matching obstruction for the full minimum-degree problem

The quantifier on the matching comes before that on the cycle. No bound on
the order, maximum degree, or possible quotient power is assumed.
-/

namespace Erdos64

/-- Distance above the largest power of two at most n, for n positive. -/
def dyadicGap (n : ℕ) : ℕ := n - 2 ^ Nat.log 2 n

variable {V : Type} {G : SimpleGraph V} {f : V → V}

/-- A matching obstruction in the actual graph, with an enumeration that
also certifies that no matched pair is a chord. -/
def GapWitness (f : V → V) {n : ℕ} (C : CycleSequence G.Adj n) : Prop :=
  4 ≤ n ∧ 0 < dyadicGap n ∧ selectedSteps f C = dyadicGap n ∧ NoMatchingChord f C

theorem GapWitness.even_of_cut {n : ℕ} {C : CycleSequence G.Adj n} (hC : GapWitness f C)
    (side : V → Bool) (hcut : ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y)) :
    Even n ∧ Even (dyadicGap n) ∧ 2 ≤ dyadicGap n := by
  have h4 := hC.1
  have hpos := hC.2.1
  have he := hC.2.2.1
  have heven : Even (dyadicGap n) := he ▸ selectedSteps_even C side hcut
  have hbase : 2 ^ Nat.log 2 n ≤ n := Nat.pow_log_le_self 2 (by omega)
  have hlog : 1 ≤ Nat.log 2 n := (Nat.le_log_iff_pow_le (by decide) (by omega)).2 (by omega)
  have hb : Even (2 ^ Nat.log 2 n) := (show Even 2 from ⟨1, rfl⟩).pow_of_ne_zero (by omega)
  refine ⟨?_, heven, ?_⟩
  · have hsum := heven.add hb
    rwa [dyadicGap, Nat.sub_add_cancel hbase] at hsum
  · obtain ⟨r, hr⟩ := heven
    omega

namespace AdmissibleMatching

/-- A dyadic quotient cycle lifts to a simple cycle meeting the matching
exactly in the excess above its lower power of two. The endpoints of the
range are excluded separately by dyadic freeness in the original graph. -/
theorem lift_gap [Nonempty V] (M : AdmissibleMatching G f)
    (hfree : ¬ HasDyadicCycle G) {W : Type} {π : V → W} {Q : SimpleGraph W}
    (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y)
    (hedge : ∀ u v, Q.Adj u v → ∃ x y, π x = u ∧ π y = v ∧ G.Adj x y)
    {m k : ℕ} (C : CycleSequence Q.Adj m) (hk : 2 ≤ k) (hm : m = 2^k) :
    ∃ n, ∃ D : CycleSequence G.Adj n, GapWitness f D ∧ Nat.log 2 n = k := by
  have hinside (x y : V) (he : π x = π y) (hne : x ≠ y) : G.Adj x y := by
    have heq := ((hπ x y).mp he).resolve_left hne
    rw [← heq] at hne ⊢
    exact M.edge x hne.symm
  obtain ⟨R⟩ := PairRing.ofQuotient C hinside hedge
  have hbound := R.bounds m
  have hno (j : ℕ) (hj : 2 ≤ j) (he : R.offset m = 2^j) : False := by
    obtain ⟨v, p, hp, hl⟩ := R.expand.exists_isCycle
    exact hfree ⟨j, v, p, hj, hp, hl.trans he⟩
  have lo : m < R.offset m := lt_of_le_of_ne hbound.1 (fun h => hno k hk (h.symm.trans hm))
  have hpow : 2^(k+1) = m + m := by rw [pow_succ, ← hm]; omega
  have hi : R.offset m < 2^(k+1) :=
    lt_of_le_of_ne (hbound.2.trans_eq hpow.symm) (hno _ (by omega))
  have hlog := Nat.log_eq_of_pow_le_of_lt_pow (hm ▸ lo.le : 2^k ≤ R.offset m) hi
  have he := R.count hπ
  refine ⟨R.offset m, R.expand, ⟨?_, ?_, ?_, R.noChord hπ⟩, hlog⟩
  · have := C.length_ge; omega
  · unfold dyadicGap
    rw [hlog, ← hm]
    omega
  · unfold dyadicGap
    rw [hlog, ← hm]
    omega

variable [Fintype V] [Nonempty V] [DecidableRel G.Adj]

/-- Every single admissible matching of a globally smallest counterexample
has a positive gap witness. This includes matchings at high-degree vertices. -/
theorem gap (M : AdmissibleMatching G f) (hd : 3 ≤ G.minDegree)
    (hfree : ¬ HasDyadicCycle G) (hmin : CounterexampleOrderMinimal G) :
    ∃ n, ∃ C : CycleSequence G.Adj n, GapWitness f C := by
  obtain ⟨W, π, Q, hπ, hedge, k, v, p, hk, hp, hl⟩ := M.quotient_cycle hd hfree hmin
  obtain ⟨n, D, hD, _⟩ := M.lift_gap hfree hπ hedge (CycleSequence.ofWalk p hp) hk hl
  exact ⟨n, D, hD⟩

/-- The intersection is a finite set of undirected edges of a genuine
Mathlib simple cycle, with each edge counted once. -/
theorem cycle_gap (M : AdmissibleMatching G f) (hd : 3 ≤ G.minDegree)
    (hfree : ¬ HasDyadicCycle G) (hmin : CounterexampleOrderMinimal G) :
    ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ 4 ≤ p.length ∧
      0 < dyadicGap p.length ∧ (matchedEdges f p).card = dyadicGap p.length := by
  obtain ⟨n, C, h4, hpos, he, _⟩ := M.gap hd hfree hmin
  obtain ⟨v, p, hp, hl, hc⟩ := selectedSteps_exists_isCycle C M.inv
  exact ⟨v, p, hp, hl.symm ▸ h4, hl.symm ▸ hpos, (hc.trans he).trans (congrArg _ hl.symm)⟩

theorem even_gap (M : AdmissibleMatching G f) (hd : 3 ≤ G.minDegree)
    (hfree : ¬ HasDyadicCycle G) (hmin : CounterexampleOrderMinimal G)
    (side : V → Bool) (hcut : ∀ x y, G.Adj x y → (f x = y ↔ side x ≠ side y)) :
    ∃ n, ∃ C : CycleSequence G.Adj n,
      GapWitness f C ∧ Even n ∧ Even (dyadicGap n) ∧ 2 ≤ dyadicGap n := by
  obtain ⟨n, C, hC⟩ := M.gap hd hfree hmin
  exact ⟨n, C, hC, hC.even_of_cut side hcut⟩

end AdmissibleMatching

/-- The outstanding selection condition. A single matching must work for
all lengths and all cyclic enumerations simultaneously. -/
def HasEscapingMatching (G : SimpleGraph V) : Prop :=
  ∃ f, AdmissibleMatching G f ∧ ∀ n, ∀ C : CycleSequence G.Adj n, ¬ GapWitness f C

theorem no_escapingMatching [Fintype V] [Nonempty V] [DecidableRel G.Adj]
    (hd : 3 ≤ G.minDegree) (hfree : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) : ¬ HasEscapingMatching G := by
  rintro ⟨f, M, hall⟩
  obtain ⟨n, C, hc⟩ := M.gap hd hfree hmin
  exact hall n C hc

end Erdos64
