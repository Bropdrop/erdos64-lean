module

public import CycleTransfer
public import Mathlib.Tactic

@[expose] public section

/-!
# Short simple cycles in abelian translation covers of K₄

The vertex type is `Fin 4 × A`. Star edges preserve the second coordinate,
while the other three increasing edges add `a`, `b`, and `c`. The proof is
explicit and does not require that the additive commutative group be finite.
-/

namespace Erdos64.Translation

set_option maxRecDepth 4000
set_option maxHeartbeats 4000000

universe u

variable {A : Type u} [AddCommGroup A]

/-- Directed sheet increments; the star at color zero has zero increment. -/
def voltage (a b c : A) (i j : Fin 4) : A :=
  match i.val, j.val with
  | 1, 2 => a
  | 2, 1 => -a
  | 1, 3 => b
  | 3, 1 => -b
  | 2, 3 => c
  | 3, 2 => -c
  | _, _ => 0

theorem voltage_reverse (a b c : A) (i j : Fin 4) :
    voltage a b c j i = -voltage a b c i j := by
  fin_cases i <;> fin_cases j <;> simp [voltage]

/-- The normalized abelian translation cover. -/
def graph (a b c : A) : SimpleGraph (Fin 4 × A) where
  Adj x y := x.1 ≠ y.1 ∧ y.2 = x.2 + voltage a b c x.1 y.1
  symm := ⟨by
    intro x y h
    refine ⟨Ne.symm h.1, ?_⟩
    rw [voltage_reverse, h.2]
    abel⟩
  loopless := ⟨by intro x h; exact h.1 rfl⟩

@[simp] theorem graph_adj (a b c : A) (x y : Fin 4 × A) :
    (graph a b c).Adj x y ↔
      x.1 ≠ y.1 ∧ y.2 = x.2 + voltage a b c x.1 y.1 := Iff.rfl

/-- Turn a finite cyclic vertex table into the existing simple-cycle interface. -/
def sequenceOfFin {V : Type*} {E : V → V → Prop} {n : ℕ}
    (hn : 3 ≤ n) (v : Fin n → V) (hv : Function.Injective v)
    (he : ∀ i : Fin n, E (v i) (v ⟨(i.val + 1) % n, Nat.mod_lt _ (by omega)⟩)) :
    CycleSequence E n where
  length_ge := hn
  vertex k := v ⟨k % n, Nat.mod_lt _ (by omega)⟩
  vertex_injective := by
    intro i j hi hj hij
    have h := congrArg Fin.val (hv hij)
    simpa only [Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] using h
  adjacent := by
    intro i hi
    simpa only [Nat.mod_eq_of_lt hi, Nat.mod_mod] using he ⟨i, hi⟩

private def HasShortSequence {V : Type*} (G : SimpleGraph V) : Prop :=
  ∃ n, (n = 4 ∨ n = 8 ∨ n = 16) ∧ Nonempty (CycleSequence G.Adj n)

private theorem short_of_sequence {V : Type*} {G : SimpleGraph V} {n : ℕ}
    (hn : n = 4 ∨ n = 8 ∨ n = 16) (C : CycleSequence G.Adj n) :
    HasShortSequence G := ⟨n, hn, ⟨C⟩⟩

private theorem short_map {V W : Type*} {G : SimpleGraph V} {H : SimpleGraph W}
    (f : V → W) (hf : Function.Injective f)
    (he : ∀ x y, G.Adj x y → H.Adj (f x) (f y))
    (h : HasShortSequence G) : HasShortSequence H := by
  obtain ⟨n, hn, ⟨C⟩⟩ := h
  exact ⟨n, hn, ⟨{
    length_ge := C.length_ge
    vertex := fun i => f (C.vertex i)
    vertex_injective := fun hi hj hij => C.vertex_injective hi hj (hf hij)
    adjacent := fun i hi => he _ _ (C.adjacent i hi)
  }⟩⟩

/-- Relabel two outer colors, leaving every sheet coordinate unchanged. -/
def swapColors (i j : Fin 4) : (Fin 4 × A) ≃ (Fin 4 × A) :=
  Equiv.prodCongr (Equiv.swap i j) (Equiv.refl A)

private theorem swap12_adj (a b c : A) (x y : Fin 4 × A) :
    (graph (-a) c b).Adj x y ↔
      (graph a b c).Adj (swapColors 1 2 x) (swapColors 1 2 y) := by
  rcases x with ⟨i, x⟩
  rcases y with ⟨j, y⟩
  fin_cases i <;> fin_cases j <;>
    simp [graph, voltage, swapColors, Equiv.swap_apply_def]

private theorem swap13_adj (a b c : A) (x y : Fin 4 × A) :
    (graph (-c) (-b) (-a)).Adj x y ↔
      (graph a b c).Adj (swapColors 1 3 x) (swapColors 1 3 y) := by
  rcases x with ⟨i, x⟩
  rcases y with ⟨j, y⟩
  fin_cases i <;> fin_cases j <;>
    simp [graph, voltage, swapColors, Equiv.swap_apply_def]

private theorem swap23_adj (a b c : A) (x y : Fin 4 × A) :
    (graph b a (-c)).Adj x y ↔
      (graph a b c).Adj (swapColors 2 3 x) (swapColors 2 3 y) := by
  rcases x with ⟨i, x⟩
  rcases y with ⟨j, y⟩
  fin_cases i <;> fin_cases j <;>
    simp [graph, voltage, swapColors, Equiv.swap_apply_def]

private theorem short_swap12 (a b c : A)
    (h : HasShortSequence (graph (-a) c b)) : HasShortSequence (graph a b c) :=
  short_map (swapColors 1 2) (swapColors 1 2).injective
    (fun x y h => (swap12_adj a b c x y).mp h) h

private theorem short_swap13 (a b c : A)
    (h : HasShortSequence (graph (-c) (-b) (-a))) : HasShortSequence (graph a b c) :=
  short_map (swapColors 1 3) (swapColors 1 3).injective
    (fun x y h => (swap13_adj a b c x y).mp h) h

private theorem short_swap23 (a b c : A)
    (h : HasShortSequence (graph b a (-c))) : HasShortSequence (graph a b c) :=
  short_map (swapColors 2 3) (swapColors 2 3).injective
    (fun x y h => (swap23_adj a b c x y).mp h) h

private def square4 (a : A) : Fin 4 → Fin 4 × A :=
  ![(0, 0), (2, 0), (1, -a), (3, 0)]

private def square4Sequence (a c : A) : CycleSequence (graph a a c).Adj 4 :=
  sequenceOfFin (by decide) (square4 a)
    (by
      intro i j h
      have hc := congrArg Prod.fst h
      fin_cases i <;> fin_cases j <;> simp_all [square4])
    (by
      intro i
      fin_cases i <;> simp [square4, graph, voltage])

private theorem short_of_equal (a c : A) : HasShortSequence (graph a a c) :=
  short_of_sequence (Or.inl rfl) (square4Sequence a c)

private def square8 (a t : A) : Fin 8 → Fin 4 × A :=
  ![(0, 0), (2, 0), (1, -a), (3, t),
    (0, t), (2, t), (1, t - a), (3, 0)]

private theorem square8_injective (a t : A) (ht : t ≠ 0) :
    Function.Injective (square8 a t) := by
  have hnt : -t ≠ 0 := neg_ne_zero.mpr ht
  intro i j h
  have hc := congrArg Prod.fst h
  have hs := congrArg Prod.snd h
  fin_cases i <;> fin_cases j <;> simp [square8] at hc hs ⊢
  all_goals
    have hz := sub_eq_zero.mpr hs
    abel_nf at hz
    aesop

private def square8Sequence (a b c : A)
    (ht : b - a ≠ 0) (h2t : (b - a) + (b - a) = 0) :
    CycleSequence (graph a b c).Adj 8 :=
  sequenceOfFin (by decide) (square8 a (b - a)) (square8_injective _ _ ht)
    (by
      intro i
      fin_cases i <;> simp [square8, graph, voltage]
      all_goals
        first
        | abel1
        | abel_nf at h2t ⊢
          exact h2t.symm)

private theorem short_of_two_torsion (a b c : A)
    (ha : a + a = 0) (hb : b + b = 0) : HasShortSequence (graph a b c) := by
  by_cases h : b = a
  · subst b
    exact short_of_equal a c
  · have ht : b - a ≠ 0 := sub_ne_zero.mpr h
    have h2t : (b - a) + (b - a) = 0 := by
      calc
        _ = (b + b) - (a + a) := by abel
        _ = 0 := by rw [ha, hb]; simp
    exact short_of_sequence (Or.inr (Or.inl rfl)) (square8Sequence a b c ht h2t)

private def exceptional8 (a c : A) : Fin 8 → Fin 4 × A :=
  ![(0, 0), (1, 0), (2, a), (3, a + c),
    (0, a + c), (1, a + c), (3, c), (2, 0)]

private theorem exceptional8_injective (a c : A)
    (ha : a ≠ 0) (hac : a + c ≠ 0) : Function.Injective (exceptional8 a c) := by
  have hna : -a ≠ 0 := neg_ne_zero.mpr ha
  have hnac : -(a + c) ≠ 0 := neg_ne_zero.mpr hac
  intro i j h
  have hc := congrArg Prod.fst h
  have hs := congrArg Prod.snd h
  fin_cases i <;> fin_cases j <;> simp [exceptional8] at hc hs ⊢
  all_goals
    have hz := sub_eq_zero.mpr hs
    clear h hc
    abel_nf at *
    first
    | exact False.elim (ha hz)
    | exact False.elim (hna hz)
    | exact False.elim (hac hz)
    | exact False.elim (hnac hz)

private def exceptional8Sequence (a c : A)
    (ha : a ≠ 0) (hac : a + c ≠ 0) :
    CycleSequence (graph a (-a) c).Adj 8 :=
  sequenceOfFin (by decide) (exceptional8 a c) (exceptional8_injective a c ha hac)
    (by
      intro i
      fin_cases i <;> simp [exceptional8, graph, voltage])

private def neutral16 (a b : A) : Fin 16 → Fin 4 × A :=
  ![(0, 0), (1, 0), (2, a), (0, a),
    (1, a), (2, a + a), (0, a + a), (3, a + a),
    (1, a + a - b), (0, a + a - b), (2, a + a - b), (1, a - b),
    (0, a - b), (2, a - b), (1, -b), (3, 0)]

private theorem neutral16_injective (a b : A)
    (ha : a ≠ 0) (h2a : a + a ≠ 0) (hb : b ≠ 0)
    (hab : a - b ≠ 0) (hsum : a + b ≠ 0) (h2ab : a + a - b ≠ 0) :
    Function.Injective (neutral16 a b) := by
  have hna : -a ≠ 0 := neg_ne_zero.mpr ha
  have hn2a : -(a + a) ≠ 0 := neg_ne_zero.mpr h2a
  have hnb : -b ≠ 0 := neg_ne_zero.mpr hb
  have hnab : -(a - b) ≠ 0 := neg_ne_zero.mpr hab
  have hnsum : -(a + b) ≠ 0 := neg_ne_zero.mpr hsum
  have hn2ab : -(a + a - b) ≠ 0 := neg_ne_zero.mpr h2ab
  intro i j h
  have hc := congrArg Prod.fst h
  have hs := congrArg Prod.snd h
  fin_cases i <;> fin_cases j <;> simp [neutral16] at hc hs ⊢
  all_goals
    have hz := sub_eq_zero.mpr hs
    clear h hc
    abel_nf at *
    first
    | exact False.elim (ha hz)
    | exact False.elim (h2a hz)
    | exact False.elim (hb hz)
    | exact False.elim (hab hz)
    | exact False.elim (hsum hz)
    | exact False.elim (h2ab hz)
    | exact False.elim (hna hz)
    | exact False.elim (hn2a hz)
    | exact False.elim (hnab hz)
    | exact False.elim (hnsum hz)
    | exact False.elim (hn2ab hz)

private def neutral16Sequence (a b c : A)
    (ha : a ≠ 0) (h2a : a + a ≠ 0) (hb : b ≠ 0)
    (hab : a - b ≠ 0) (hsum : a + b ≠ 0) (h2ab : a + a - b ≠ 0) :
    CycleSequence (graph a b c).Adj 16 :=
  sequenceOfFin (by decide) (neutral16 a b)
    (neutral16_injective a b ha h2a hb hab hsum h2ab)
    (by
      intro i
      fin_cases i <;> simp [neutral16, graph, voltage] <;> abel)

private theorem short_of_two_good (a b c : A)
    (h2a : a + a ≠ 0) (h2b : b + b ≠ 0) : HasShortSequence (graph a b c) := by
  have ha : a ≠ 0 := by intro h; apply h2a; simp [h]
  have hb : b ≠ 0 := by intro h; apply h2b; simp [h]
  by_cases heq : b = a
  · subst b
    exact short_of_equal a c
  have hab : a - b ≠ 0 := sub_ne_zero.mpr (Ne.symm heq)
  by_cases hac : a + c = 0
  · have hc : c = -a := eq_neg_of_add_eq_zero_right hac
    apply short_swap12 a b c
    rw [hc]
    exact short_of_equal (-a) b
  by_cases hsum : a + b = 0
  · have hb' : b = -a := eq_neg_of_add_eq_zero_right hsum
    subst b
    exact short_of_sequence (Or.inr (Or.inl rfl)) (exceptional8Sequence a c ha hac)
  by_cases h2ab : a + a - b = 0
  · have h2ba : b + b - a ≠ 0 := by
      intro h
      apply hsum
      calc
        a + b = (a + a - b) + (b + b - a) := by abel
        _ = 0 := by rw [h2ab, h]; simp
    apply short_swap23 a b c
    exact short_of_sequence (Or.inr (Or.inr rfl))
      (neutral16Sequence b a (-c) hb h2b ha
        (sub_ne_zero.mpr heq) (by simpa [add_comm] using hsum) h2ba)
  · exact short_of_sequence (Or.inr (Or.inr rfl))
      (neutral16Sequence a b c ha h2a hb hab hsum h2ab)

private theorem short_sequence (a b c : A) : HasShortSequence (graph a b c) := by
  by_cases ha : a + a = 0
  · by_cases hb : b + b = 0
    · exact short_of_two_torsion a b c ha hb
    · by_cases hc : c + c = 0
      · apply short_swap12 a b c
        exact short_of_two_torsion (-a) c b (by simpa using congrArg Neg.neg ha) hc
      · apply short_swap13 a b c
        apply short_of_two_good
        · simpa only [← neg_add, neg_ne_zero] using hc
        · simpa only [← neg_add, neg_ne_zero] using hb
  · by_cases hb : b + b = 0
    · by_cases hc : c + c = 0
      · apply short_swap13 a b c
        exact short_of_two_torsion (-c) (-b) (-a)
          (by simpa using congrArg Neg.neg hc) (by simpa using congrArg Neg.neg hb)
      · apply short_swap12 a b c
        apply short_of_two_good
        · simpa only [← neg_add, neg_ne_zero] using ha
        · exact hc
    · exact short_of_two_good a b c ha hb

/-- Every abelian translation cover of K₄ has a genuine simple 4-, 8-, or
16-cycle. No finiteness, torsion, or connectedness assumption is needed. -/
theorem exists_short_cycle (a b c : A) :
    ∃ (v : Fin 4 × A) (p : (graph a b c).Walk v v),
      p.IsCycle ∧ (p.length = 4 ∨ p.length = 8 ∨ p.length = 16) := by
  obtain ⟨n, hn, ⟨C⟩⟩ := short_sequence a b c
  obtain ⟨v, p, hp, hlen⟩ := C.exists_isCycle
  exact ⟨v, p, hp, by simpa only [hlen] using hn⟩

end Erdos64.Translation
