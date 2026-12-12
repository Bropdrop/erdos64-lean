module

public import Erdos64.LayerSelection
public import Erdos64.MatchingObstruction
public import Erdos64.MatchingBoundary
public import Erdos64.StarContraction

@[expose] public section

/-!
# A simultaneous obstruction from even cycles

Switches are nonempty cuts with a common matching as their union. The
conditions are local at each vertex and do not assume regularity. Taking
the XOR of any collection of the sides realizes precisely the chosen union.
-/

namespace Erdos64

variable {ι V : Type} {G : SimpleGraph V}

structure CutFamily (G : SimpleGraph V) (ι : Type) where
  side : ι → V → Bool
  crosses : ∀ i, ∃ x y, G.Adj x y ∧ side i x ≠ side i y
  exclusive : ∀ i j x y z, G.Adj x y → side i x ≠ side i y →
    G.Adj x z → side j x ≠ side j z → i = j ∧ y = z

namespace CutFamily

variable (A : CutFamily G ι)

/-- The symmetric difference is a union because no edge crosses twice. -/
theorem xor_side (s : Finset ι) :
    ∃ b : V → Bool, ∀ x y, G.Adj x y →
      (b x ≠ b y ↔ ∃ i ∈ s, A.side i x ≠ A.side i y) := by
  classical
  induction s using Finset.induction_on with
  | empty => exact ⟨fun _ => false, by simp⟩
  | @insert i s hi ih =>
    obtain ⟨b, hb⟩ := ih
    refine ⟨fun x => b x ^^ A.side i x, ?_⟩
    intro x y he
    simp only [Finset.exists_mem_insert, ← hb x y he]
    have h : b x ≠ b y → A.side i x = A.side i y := by
      intro hn
      obtain ⟨j, hj, hne⟩ := (hb x y he).mp hn
      by_contra hdiff
      exact hi ((A.exclusive i j x y y he hdiff he hne).1.symm ▸ hj)
    generalize b x = a, b y = c, A.side i x = d, A.side i y = e at *
    cases a <;> cases c <;> cases d <;> cases e <;> simp_all

theorem union_matching (s : Finset ι) (hne : s.Nonempty) :
    ∃ (f : V → V) (b : V → Bool), AdmissibleMatching G f ∧
      (∀ x y, G.Adj x y → (f x = y ↔ b x ≠ b y)) ∧
      (∀ x y, G.Adj x y → (f x = y ↔ ∃ i ∈ s, A.side i x ≠ A.side i y)) := by
  obtain ⟨b, hb⟩ := A.xor_side s
  have one : ∀ x y z, G.Adj x y → b x ≠ b y → G.Adj x z → b x ≠ b z → y = z := by
    intro x y z hxy hy hxz hz
    obtain ⟨i, _, hi⟩ := (hb _ _ hxy).mp hy
    obtain ⟨j, _, hj⟩ := (hb _ _ hxz).mp hz
    exact (A.exclusive i j x y z hxy hi hxz hj).2
  obtain ⟨i, hi⟩ := hne
  obtain ⟨x, y, hxy, hc⟩ := A.crosses i
  obtain ⟨f, M, hf⟩ := AdmissibleMatching.exists_of_side b one
    ⟨x, y, hxy, (hb _ _ hxy).mpr ⟨i, hi, hc⟩⟩
  exact ⟨f, b, M, hf, fun v w h => (hf v w h).trans (hb v w h)⟩

theorem mate_exists (i : ι) :
    ∃ f, AdmissibleMatching G f ∧ ∀ x y, G.Adj x y → (f x = y ↔ A.side i x ≠ A.side i y) :=
  AdmissibleMatching.exists_of_side _ (fun x y z h hy h' hz =>
    (A.exclusive i i x y z h hy h' hz).2) (A.crosses i)

noncomputable def mate (i : ι) : V → V := (A.mate_exists i).choose

/-- A row records a cycle's gap and all its intersection counts. The
witness must actually work on this selection and have no matching chord. -/
def Realized (s : Finset ι) (r : BlockingRow ι) : Prop :=
  ∃ (f : V → V) (n : ℕ) (C : CycleSequence G.Adj n),
    AdmissibleMatching G f ∧
    (∀ x y, G.Adj x y → (f x = y ↔ ∃ i ∈ s, A.side i x ≠ A.side i y)) ∧
    GapWitness f C ∧ Even n ∧ Even (dyadicGap n) ∧ 2 ≤ dyadicGap n ∧
    r = (dyadicGap n, fun i => selectedSteps (A.mate i) C)

theorem Realized.hits {A : CutFamily G ι} {s : Finset ι} {r : BlockingRow ι}
    (hr : A.Realized s r) : r.hits s := by
  obtain ⟨f, n, C, _, hsel, hg, _, _, _, rfl⟩ := hr
  refine ⟨hg.2.1, ?_⟩
  exact (selectedSteps_union C s A.side A.mate f
    (fun i => (A.mate_exists i).choose_spec.2)
    (fun i j x y he hi hj => (A.exclusive i j x y y he hi he hj).1) hsel).symm.trans hg.2.2.1

/-- One choice rules out all witnesses simultaneously when there is a
shortage on a collection of layers. The hypothesis needs to cover only
even cycles, since the constructed matching is itself a cut. -/
theorem escape (u : Finset ι) (J : Finset (Fin u.card)) (rows : Finset (BlockingRow ι))
    (few : rows.card < J.card)
    (complete : ∀ s ⊆ u, ∀ j ∈ J, s.card = j.val + 1 →
      ∀ r, A.Realized s r → r ∈ rows) :
    HasEscapingMatching G := by
  obtain ⟨s, hs, j, hj, he, hmiss⟩ := layer_escape u J rows few
  obtain ⟨f, b, M, hcut, hsel⟩ := A.union_matching s (Finset.card_pos.mp (by omega))
  refine ⟨f, M, ?_⟩
  intro n C hg
  have heven := hg.even_of_cut b hcut
  let r : BlockingRow ι := (dyadicGap n, fun i => selectedSteps (A.mate i) C)
  have hr : A.Realized s r := ⟨f, n, C, M, hsel, hg, heven.1, heven.2.1, heven.2.2, rfl⟩
  exact hmiss r (complete s hs j hj he r hr) hr.hits

/-- In a smallest counterexample d disjoint matching cuts require d
different even-cycle rows, assignable one to each size 1 through d. -/
theorem representatives [Fintype V] [Nonempty V] [DecidableRel G.Adj]
    (hd : 3 ≤ G.minDegree) (hfree : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) (u : Finset ι) :
    ∃ row : Fin u.card → BlockingRow ι, Function.Injective row ∧
      ∀ j, ∃ s ⊆ u, s.card = j.val + 1 ∧ A.Realized s (row j) ∧ (row j).hits s := by
  apply layer_representatives
  intro s _ hs
  obtain ⟨f, b, M, hcut, hsel⟩ := A.union_matching s hs
  obtain ⟨n, C, hg, hn, he, hl⟩ := M.even_gap hd hfree hmin b hcut
  let r : BlockingRow ι := (dyadicGap n, fun i => selectedSteps (A.mate i) C)
  have hr : A.Realized s r := ⟨f, n, C, M, hsel, hg, hn, he, hl, rfl⟩
  exact ⟨r, hr, hr.hits⟩

end CutFamily

/-- A cubic graph minimal against *all* competitors has an even positive
gap obstruction on the cut of a shortest cycle. -/
theorem cubic_even_witness [Fintype V] [Nonempty V] [DecidableRel G.Adj]
    (hcubic : ∀ x, G.degree x = 3) (hfree : ¬ HasDyadicCycle G)
    (hmin : CounterexampleOrderMinimal G) :
    ∃ (b : V → Bool) (f : V → V) (n : ℕ) (C : CycleSequence G.Adj n),
      AdmissibleMatching G f ∧ (∀ x y, G.Adj x y → (f x = y ↔ b x ≠ b y)) ∧
      GapWitness f C ∧ Even n ∧ Even (dyadicGap n) ∧ 2 ≤ dyadicGap n := by
  have hd := G.le_minDegree_of_forall_le_degree 3 (fun x => by rw [hcubic x])
  obtain ⟨_, p, _, hp, _⟩ := hmin.cycle_through_add_two hd hfree (Classical.arbitrary V)
  obtain ⟨b, f, M, hf⟩ := AdmissibleMatching.exists_of_cubic hcubic hfree
    ⟨p.length, ⟨CycleSequence.ofWalk p hp⟩⟩
  obtain ⟨n, C, h⟩ := M.even_gap hd hfree hmin b hf
  exact ⟨b, f, n, C, M, hf, h⟩

end Erdos64
