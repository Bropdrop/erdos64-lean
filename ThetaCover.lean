module

public import K4Cover

@[expose] public section

/-!
# The contracted theta cover

The three lifted theta paths are three perfect matchings between two sheet
fibers.  Coincident matching edges are retained as the separate collision
case; after excluding them, the actual simple graph has degree three.
-/

namespace Erdos64.ThetaCover

abbrev Labels (d : ℕ) := Fin 3 → Equiv.Perm (Fin d)

/-- Follow a matching in either direction. -/
def step {d : ℕ} (T : Labels d) (e : Fin 3) (v : Fin 2 × Fin d) : Fin 2 × Fin d :=
  if v.1 = 0 then (1, T e v.2) else (0, (T e).symm v.2)

@[simp] theorem step_left {d : ℕ} (T : Labels d) (e : Fin 3) (s : Fin d) :
    step T e (0, s) = (1, T e s) := by simp [step]

@[simp] theorem step_right {d : ℕ} (T : Labels d) (e : Fin 3) (s : Fin d) :
    step T e (1, s) = (0, (T e).symm s) := by simp [step]

theorem step_involutive {d : ℕ} (T : Labels d) (e : Fin 3) :
    Function.Involutive (step T e) := by
  rintro ⟨a, s⟩
  fin_cases a <;> simp [step]

theorem step_ne_self {d : ℕ} (T : Labels d) (e : Fin 3) (v : Fin 2 × Fin d) :
    step T e v ≠ v := by
  rcases v with ⟨a, s⟩
  fin_cases a <;> simp [step]

/-- The simple graph obtained by suppressing theta-path interiors and then
forgetting edge multiplicities.  Under `Separated`, no multiplicities exist. -/
def graph {d : ℕ} (T : Labels d) : SimpleGraph (Fin 2 × Fin d) where
  Adj u v := ∃ e, step T e u = v
  symm := ⟨by
    intro u v h
    obtain ⟨e, he⟩ := h
    refine ⟨e, ?_⟩
    rw [← he]
    exact step_involutive T e u⟩
  loopless := ⟨by
    intro v h
    obtain ⟨e, he⟩ := h
    exact step_ne_self T e v he⟩

instance graphDecidable {d : ℕ} (T : Labels d) : DecidableRel (graph T).Adj :=
  fun u v => inferInstanceAs (Decidable (∃ e, step T e u = v))

@[simp] theorem graph_adj {d : ℕ} (T : Labels d) (u v : Fin 2 × Fin d) :
    (graph T).Adj u v ↔ ∃ e, step T e u = v := Iff.rfl

/-- No two matching edges have the same endpoints. -/
def Separated {d : ℕ} (T : Labels d) : Prop :=
  ∀ s, Function.Injective (fun e => T e s)

/-- Distinct matching labels give distinct neighbors on both sides. -/
theorem step_injective {d : ℕ} (T : Labels d) (hsep : Separated T)
    (v : Fin 2 × Fin d) : Function.Injective (fun e => step T e v) := by
  rcases v with ⟨a, s⟩
  fin_cases a
  · intro i j h
    apply hsep s
    exact congrArg Prod.snd h
  · intro i j h
    have hs : (T i).symm s = (T j).symm s := congrArg Prod.snd h
    apply hsep ((T i).symm s)
    calc
      T i ((T i).symm s) = s := (T i).apply_symm_apply s
      _ = T j ((T i).symm s) := by rw [hs]; simp

/-- Every actual neighbor has exactly one of the three matching labels. -/
noncomputable def neighborEquiv {d : ℕ} (T : Labels d) (hsep : Separated T)
    (v : Fin 2 × Fin d) : Fin 3 ≃ (graph T).neighborSet v :=
  Equiv.ofBijective (fun e => ⟨step T e v, ⟨e, rfl⟩⟩) (by
    constructor
    · intro i j h
      exact step_injective T hsep v (congrArg Subtype.val h)
    · intro w
      obtain ⟨e, he⟩ := w.property
      refine ⟨e, ?_⟩
      exact Subtype.ext he)

theorem degree_eq_three {d : ℕ} (T : Labels d) (hsep : Separated T)
    (v : Fin 2 × Fin d) : (graph T).degree v = 3 := by
  rw [← SimpleGraph.card_neighborSet_eq_degree,
    ← Fintype.card_congr (neighborEquiv T hsep v)]
  simp

theorem cubic {d : ℕ} (T : Labels d) (hsep : Separated T) :
    (graph T).IsRegularOfDegree 3 := degree_eq_three T hsep

@[simp] theorem card_vertices (d : ℕ) :
    Fintype.card (Fin 2 × Fin d) = 2 * d := by simp

/-- A collision supplies two distinct path labels with identical lifted endpoints. -/
theorem collision_of_not_separated {d : ℕ} (T : Labels d) (h : ¬ Separated T) :
    ∃ (s : Fin d) (i j : Fin 3), i ≠ j ∧ T i s = T j s := by
  classical
  simp only [Separated, Function.Injective] at h
  push Not at h
  obtain ⟨s, i, j, he, hne⟩ := h
  exact ⟨s, i, j, hne, he⟩

/-- Recover the matching path to expand an actual contracted edge. -/
noncomputable def chooseEdge {d : ℕ} (T : Labels d) {u v : Fin 2 × Fin d}
    (h : (graph T).Adj u v) : Fin 3 := Classical.choose h

theorem chooseEdge_spec {d : ℕ} (T : Labels d) {u v : Fin 2 × Fin d}
    (h : (graph T).Adj u v) : step T (chooseEdge T h) u = v :=
  Classical.choose_spec h

/-- The simple contracted theta graph has a dyadic cycle on at most `2*d`
vertices, conditional on the external finite cubic theorem. -/
theorem boundedCycleSequence_of_small (bound : Erdos64.CubicBound48) {d : ℕ}
    (hd : 1 ≤ d) (hd24 : d ≤ 24) (T : Labels d) (hsep : Separated T) :
    ∃ k, 2 ≤ k ∧ 2 ^ k ≤ 2 * d ∧
      Nonempty (Erdos64.CycleSequence (graph T).Adj (2 ^ k)) := by
  let : Nonempty (Fin 2 × Fin d) := ⟨(0, ⟨0, by omega⟩)⟩
  have hcard : Fintype.card (Fin 2 × Fin d) ≤ 48 := by
    rw [card_vertices]
    omega
  simpa only [card_vertices] using
    Erdos64.boundedSequence_of_cubic_bound bound (graph T) hcard (degree_eq_three T hsep)

end Erdos64.ThetaCover
