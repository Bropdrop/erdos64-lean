module

public import K4Cover
public import Mathlib.Data.Nat.Log

/-!
# Integer passage intervals on circuits of four kinds of pieces

The first coordinate of a turn is the index of its piece in the order
1, 3, 7, 15. The second says whether it uses the distinguished singleton
incidence. For the first two kinds this bit does not matter. Lengths are
vertex counts within each piece. One link per turn makes their sum the
edge length of the lifted cycle.

The graph implications assume that the allowed choices lift to simple
cycles. The results here do not assume any specific decomposition of
the ambient graph, and do not construct the pieces.
-/

@[expose] public section
namespace Erdos64

/-- Lower passage count, with the distinguished turn discount. -/
def circuitLower (t : Fin 4 × Bool) : ℕ :=
  if t.1 = 0 then 1 else if t.1 = 1 then 2 else
    if t.1 = 2 then (if t.2 then 3 else 4) else (if t.2 then 4 else 6)

/-- Upper count, the order of the piece. -/
def circuitUpper (t : Fin 4 × Bool) : ℕ :=
  if t.1 = 0 then 1 else if t.1 = 1 then 3 else if t.1 = 2 then 7 else 15

/-- Signed turn cost. Count one for its outgoing link, subtract two
when using the special incidence of a 7, or subtract four for a 15
and a further four when using its special incidence. -/
def circuitCharge (t : Fin 4 × Bool) : ℤ :=
  if t.1 = 3 then (if t.2 then -7 else -3) else
    if t.1 = 2 ∧ t.2 then -1 else 1

private theorem circuit_entry (t : Fin 4 × Bool) :
    circuitLower t ≤ circuitUpper t ∧
    circuitCharge t = 2 * (circuitLower t : ℤ) - (circuitUpper t : ℤ) := by
  rcases t with ⟨i, b⟩
  fin_cases i <;> cases b <;> decide

private theorem circuit_order (ts : List (Fin 4 × Bool)) :
    (ts.map circuitLower).sum ≤ (ts.map circuitUpper).sum := by
  induction ts with
  | nil => exact le_rfl
  | cons t ts ih =>
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (circuit_entry t).1 ih

/-- Exact attainment. A separate choice is made at each occurrence of
a turn, including repeated occurrences of the same kind. -/
theorem circuit_reaches (ts : List (Fin 4 × Bool)) (m : ℕ) :
    (∃ ns : List ℕ, List.Forall₂ (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t)
      ts ns ∧ ns.sum = m) ↔
    (ts.map circuitLower).sum ≤ m ∧ m ≤ (ts.map circuitUpper).sum := by
  constructor
  · rintro ⟨ns, h, rfl⟩
    induction h with
    | nil => exact ⟨le_rfl, le_rfl⟩
    | cons h _ ih =>
      simp only [List.map_cons, List.sum_cons]
      exact ⟨Nat.add_le_add h.1 ih.1, Nat.add_le_add h.2 ih.2⟩
  · induction ts generalizing m with
    | nil =>
      rintro ⟨_, hi⟩
      exact ⟨[], .nil, (Nat.eq_zero_of_le_zero hi).symm⟩
    | cons t ts ih =>
      simp only [List.map_cons, List.sum_cons]
      rintro ⟨lo, hi⟩
      have ht := (circuit_entry t).1
      have hs := circuit_order ts
      let n := min (circuitUpper t) (m - (ts.map circuitLower).sum)
      obtain ⟨ns, choices, size⟩ := ih (m - n) (by unfold n; omega)
      refine ⟨n :: ns, .cons (by unfold n; omega) choices, ?_⟩
      rw [List.sum_cons, size]
      unfold n
      omega

/-- The charge is twice the lower endpoint minus the upper endpoint. -/
theorem circuit_costs (ts : List (Fin 4 × Bool)) :
    (ts.map circuitCharge).sum =
      2 * ((ts.map circuitLower).sum : ℤ) - ((ts.map circuitUpper).sum : ℤ) := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    simp only [List.map_cons, List.sum_cons, (circuit_entry t).2, ih]
    omega

/-- Cost at most two forces an actual simple dyadic cycle whenever
every independent list of choices can be realized. -/
theorem circuit_dyadic {V : Type*} (G : SimpleGraph V) (ts : List (Fin 4 × Bool))
    (cycles : ∀ ns : List ℕ, List.Forall₂ (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t)
      ts ns → ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ns.sum)
    (cheap : (ts.map circuitCharge).sum ≤ 2) : HasDyadicCycle G := by
  let a := (ts.map circuitLower).sum
  let b := (ts.map circuitUpper).sum
  have base : 3 ≤ a := by
    obtain ⟨ns, choices, total⟩ := (circuit_reaches ts a).mpr ⟨le_rfl, circuit_order ts⟩
    obtain ⟨v, p, simple, len⟩ := cycles ns choices
    rw [← total, ← len]
    exact simple.three_le_length
  rw [circuit_costs] at cheap
  have upper : 2 * a ≤ b + 2 := by unfold a b; omega
  let j := Nat.log 2 (a - 1)
  have hj : 1 ≤ j := Nat.le_log_of_pow_le (by decide) (by omega)
  have next : a - 1 < 2 ^ (j + 1) := Nat.lt_pow_succ_log_self (by decide) _
  have left : a ≤ 2 ^ (j + 1) := by omega
  have right : 2 ^ (j + 1) ≤ b := by
    have prev : 2 ^ j ≤ a - 1 := Nat.pow_log_le_self 2 (by omega)
    rw [pow_succ]
    omega
  obtain ⟨ns, choices, total⟩ := (circuit_reaches ts _).mpr ⟨left, right⟩
  obtain ⟨v, p, simple, len⟩ := cycles ns choices
  exact ⟨j + 1, v, p, by omega, simple, len.trans total⟩

/-- The necessary signed cost bound in a dyadic-free graph. -/
theorem circuit_cost_ge_three {V : Type*} (G : SimpleGraph V) (ts : List (Fin 4 × Bool))
    (cycles : ∀ ns : List ℕ, List.Forall₂ (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t)
      ts ns → ∃ (v : V) (p : G.Walk v v), p.IsCycle ∧ p.length = ns.sum)
    (free : ¬ HasDyadicCycle G) : 3 ≤ (ts.map circuitCharge).sum := by
  by_contra! h
  exact free (circuit_dyadic G ts cycles (by omega))

set_option synthInstance.maxSize 4000 in
/-- Precisely the surviving triples at a tetrahedral join, sorted by
order index. Joining two sevens requires avoiding the distinguished
incidence on both. -/
theorem circuit_joins (a b c : Fin 4 × Bool) (ab : a.1 ≤ b.1) (bc : b.1 ≤ c.1) :
    (∀ m ∈ ([4, 8, 16, 32] : List ℕ), ¬ ∃ ns : List ℕ, List.Forall₂
      (fun t n => circuitLower t ≤ n ∧ n ≤ circuitUpper t) [a,b,c] ns ∧ ns.sum = m) ↔
    a.1 = 0 ∧ ((b.1 = 0 ∧ c.1 = 0) ∨ (b.1 = 1 ∧ c.1 = 1) ∨
      (b = (2, false) ∧ c = (2, false))) := by
  simp only [circuit_reaches]
  revert a b c
  simp only [Prod.forall, List.forall_mem_cons, List.not_mem_nil, false_implies,
    forall_const, and_true]
  decide +kernel

end Erdos64
