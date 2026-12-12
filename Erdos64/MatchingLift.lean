module

public import Erdos64.PairRing
public import Erdos64.MatchingQuotient
public import Erdos64.CycleCut

@[expose] public section

/-!
# Lifting cycles across simultaneous contractions

There is one non-matching step for each quotient edge. The other steps
are exactly the matched pairs traversed inside quotient vertices. A
selected chord is impossible, since the quotient cycle is simple.
-/

namespace Erdos64

variable {V W : Type} {G : SimpleGraph V} {π : V → W} {m : ℕ} {f : V → V}

/-- A selected edge with both endpoints on the cycle is a cycle edge.
We use linear indices here. The start of the enumeration is chosen so
that a selected edge never straddles the return. -/
def NoMatchingChord (f : V → V) {n : ℕ} (C : CycleSequence G.Adj n) : Prop :=
  ∀ i j, i < j → j < n → f (C.vertex i) = C.vertex j → j = i + 1

namespace PairRing

variable (R : PairRing G π m)

theorem noChord (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) :
    NoMatchingChord f R.expand := by
  intro i j hij hj h
  exact (R.same_block (hij.trans hj) hj ((hπ _ _).mpr (.inr h)) hij).1

/-- The last position in every block starts an external edge, and every
external edge starts in one of these positions, including the wrap edge. -/
theorem count (hπ : ∀ x y, π x = π y ↔ x = y ∨ f x = y) :
    selectedSteps f R.expand + m = R.offset m := by
  classical
  let P := fun x => f (R.vertex x) = R.vertex ((x+1) % R.offset m)
  have h : (Finset.range m).card = ((Finset.range (R.offset m)).filter (fun x => ¬ P x)).card := by
    apply Finset.card_bij (fun i _ => R.offset (i+1) - 1)
    · intro i hi
      have hi' := Finset.mem_range.mp hi
      have hle : R.offset (i+1) ≤ R.offset m := R.strict.monotone hi'
      have hlo := (R.bounds (i+1)).1
      refine Finset.mem_filter.mpr ⟨Finset.mem_range.mpr (by omega), ?_⟩
      intro hstep
      exact (R.last_edge hi' (show R.offset (i+1)-1+1 = R.offset (i+1) by omega)).2
        ((hπ _ _).mpr (.inr hstep))
    · intro i _ j _ he
      have hi := (R.bounds (i+1)).1
      have hj := (R.bounds (j+1)).1
      have heq := R.strict.injective (show R.offset (i+1) = R.offset (j+1) by omega)
      omega
    · intro x hx
      obtain ⟨hx, hn⟩ := Finset.mem_filter.mp hx
      obtain ⟨i, hi, ha, hb⟩ := R.locate (Finset.mem_range.mp hx)
      refine ⟨i, Finset.mem_range.mpr hi, ?_⟩
      by_contra hne
      obtain ⟨hadj, hp⟩ := R.first_edge hi ha (by omega)
      exact hn (((hπ _ _).mp hp).resolve_left hadj.ne)
  rw [Finset.card_range] at h
  have total := Finset.card_filter_add_card_filter_not (s := Finset.range (R.offset m)) P
  rw [Finset.card_range, ← h] at total
  exact total

/-- Choose one edge above each quotient edge. The incoming and outgoing
endpoints in each block are adjacent whenever they differ. -/
theorem ofQuotient {Q : SimpleGraph W} [Nonempty V]
    (C : CycleSequence Q.Adj m)
    (hinside : ∀ a b, π a = π b → a ≠ b → G.Adj a b)
    (hacross : ∀ u v, Q.Adj u v → ∃ a b, π a = u ∧ π b = v ∧ G.Adj a b) :
    Nonempty (PairRing G π m) := by
  classical
  have ex (i : ℕ) : ∃ a b, i < m →
      π a = C.vertex i ∧ π b = C.vertex ((i+1) % m) ∧ G.Adj a b := by
    by_cases hi : i < m
    · obtain ⟨a, b, h⟩ := hacross _ _ (C.adjacent i hi)
      exact ⟨a, b, fun _ => h⟩
    · exact ⟨Classical.arbitrary _, Classical.arbitrary _, fun h => False.elim (hi h)⟩
  choose a b hab using ex
  let prev := fun i : ℕ => if i = 0 then m-1 else i-1
  have hm := C.length_ge
  have back (i : ℕ) (hi : i < m) : prev i < m ∧ (prev i + 1) % m = i := by
    unfold prev
    split
    · subst i
      rw [show m-1+1 = m by omega, Nat.mod_self]
      exact ⟨by omega, rfl⟩
    · rw [show i-1+1 = i by omega, Nat.mod_eq_of_lt hi]
      exact ⟨by omega, rfl⟩
  have forth (i : ℕ) (hi : i < m) : prev ((i+1)%m) = i := by
    unfold prev
    by_cases h : i+1 = m
    · rw [h, Nat.mod_self, ite_eq_left rfl]; omega
    · rw [Nat.mod_eq_of_lt (show i+1 < m by omega), ite_eq_right (by omega)]
      omega
  have ent (i : ℕ) (hi : i < m) : π (b (prev i)) = C.vertex i :=
    (hab _ (back i hi).1).2.1.trans (congrArg C.vertex (back i hi).2)
  have within (i : ℕ) (hi : i < m) : π (b (prev i)) = π (a i) :=
    (ent i hi).trans (hab i hi).1.symm
  refine ⟨⟨C.length_ge, fun i => b (prev i), a, within, ?_,
    fun i hi => hinside _ _ (within i hi), ?_⟩⟩
  · intro i j hi hj he
    exact C.vertex_injective hi hj ((ent i hi).symm.trans (he.trans (ent j hj)))
  · intro i hi
    rw [forth i hi]
    exact (hab i hi).2.2

end PairRing
end Erdos64
