module

public import Mathlib.Combinatorics.SimpleGraph.Connectivity.Connected
public import Mathlib.SetTheory.Cardinal.Finite

/-!
# Component counts for alternating rim matchings

Color the components of each of two graphs by bits. On a common
subgraph, retain just whether the two bits agree. One further bit
per component of the union suffices to recover every original bit.
-/

@[expose] public section
namespace Erdos64
open SimpleGraph

variable {V : Type*}

private theorem along_edges {G : SimpleGraph V} (P : V → Prop)
    (step : ∀ x y, G.Adj x y → P x → P y) {u v : V}
    (uv : G.Reachable u v) (start : P u) : P v := by
  obtain ⟨p⟩ := uv
  induction p with
  | nil => exact start
  | cons e _ ih => exact ih (step _ _ e start)

private theorem same_bit :
    ∀ a b c d : Bool, (a == b) = (c == d) → (a = c ↔ b = d) := by
  decide

/-- Component-count inequality for two arbitrary graphs on the same
finite vertex set, with any common spanning subgraph. -/
theorem rim_component_union [Finite V] {D A B : SimpleGraph V}
    (left : D ≤ A) (right : D ≤ B) :
    Nat.card A.ConnectedComponent + Nat.card B.ConnectedComponent ≤
      Nat.card D.ConnectedComponent + Nat.card (A ⊔ B).ConnectedComponent := by
  let encode : (A.ConnectedComponent → Bool) × (B.ConnectedComponent → Bool) →
      (D.ConnectedComponent → Bool) × ((A ⊔ B).ConnectedComponent → Bool) :=
    fun f => (fun c => f.1 (A.connectedComponentMk (Quot.out c)) ==
                         f.2 (B.connectedComponentMk (Quot.out c)),
              fun c => f.1 (A.connectedComponentMk (Quot.out c)))
  have inj : Function.Injective encode := by
    intro f g same
    let L := fun x => f.1 (A.connectedComponentMk x) = g.1 (A.connectedComponentMk x)
    let R := fun x => f.2 (B.connectedComponentMk x) = g.2 (B.connectedComponentMk x)
    have agree (x : V) : L x ↔ R x := by
      have h := congrFun (congrArg Prod.fst same) (D.connectedComponentMk x)
      let w := Quot.out (D.connectedComponentMk x)
      have wx : D.Reachable w x := ConnectedComponent.exact (Quot.out_eq _)
      have ha := ConnectedComponent.sound (wx.mono left)
      have hb := ConnectedComponent.sound (wx.mono right)
      change (f.1 (A.connectedComponentMk w) == f.2 (B.connectedComponentMk w)) =
        (g.1 (A.connectedComponentMk w) == g.2 (B.connectedComponentMk w)) at h
      rw [ha, hb] at h
      exact same_bit _ _ _ _ h
    have step (x y : V) (adj : (A ⊔ B).Adj x y) (hx : L x) : L y := by
      rcases (sup_adj A B x y).mp adj with h | h
      · unfold L at hx ⊢
        rwa [← ConnectedComponent.connectedComponentMk_eq_of_adj h]
      · apply (agree y).mpr
        unfold R
        rw [← ConnectedComponent.connectedComponentMk_eq_of_adj h]
        exact (agree x).mp hx
    have all (x : V) : L x := by
      let w := Quot.out ((A ⊔ B).connectedComponentMk x)
      have wx : (A ⊔ B).Reachable w x := ConnectedComponent.exact (Quot.out_eq _)
      exact along_edges L step wx (congrFun (congrArg Prod.snd same)
        ((A ⊔ B).connectedComponentMk x))
    apply Prod.ext
    · funext c
      exact c.ind all
    · funext c
      exact c.ind (fun i => (agree i).mp (all i))
  have count := Nat.card_le_card_of_injective encode inj
  rw [Nat.card_prod, Nat.card_prod, Nat.card_fun, Nat.card_fun,
    Nat.card_fun, Nat.card_fun, ← pow_add, ← pow_add] at count
  exact (Nat.pow_le_pow_iff_right (by simp [Nat.card_eq_fintype_card] : 1 < Nat.card Bool)).mp count


/-- Each component in a graph without isolated vertices contains
at least two vertices, even when a component is a single edge. -/
theorem rim_component_double [Finite V] (D : SimpleGraph V)
    (covered : ∀ v, ∃ w, D.Adj v w) :
    2 * Nat.card D.ConnectedComponent ≤ Nat.card V := by
  choose next edge using covered
  let pick : D.ConnectedComponent × Bool → V :=
    fun p => if p.2 then next (Quot.out p.1) else Quot.out p.1
  have back (p) : D.connectedComponentMk (pick p) = p.1 := by
    unfold pick
    split
    · rw [← ConnectedComponent.connectedComponentMk_eq_of_adj (edge _)]
      exact Quot.out_eq _
    · exact Quot.out_eq _
  have inj : Function.Injective pick := by
    rintro ⟨c, i⟩ ⟨d, j⟩ h
    have eq : c = d := (back (c, i)).symm.trans
      ((congrArg D.connectedComponentMk h).trans (back (d, j)))
    subst d
    have ne := (edge (Quot.out c)).ne
    cases i <;> cases j <;> simp [pick, ne, ne.symm] at h ⊢
  have count := Nat.card_le_card_of_injective pick inj
  rw [Nat.card_prod, Nat.mul_comm] at count
  simpa only [show Nat.card Bool = 2 by simp [Nat.card_eq_fintype_card]] using count

/-- Select either consecutive pairing around the sites in cyclic order
and retain every outside pair. Duplicate edges do not affect components. -/
def rimGraph {r : ℕ} (P : Fin (2 * r) → Fin (2 * r)) (phase : Fin 2) :
    SimpleGraph (Fin (2 * r)) :=
  SimpleGraph.fromRel fun x y =>
    (P x = y ∧ P y = x) ∨
      (x.val % 2 = phase.val ∧ y.val = (x.val + 1) % (2 * r))

variable {r : ℕ} (P : Fin (2 * r) → Fin (2 * r))

private theorem rim_joined (hr : 0 < r) :
    Nat.card (rimGraph P 0 ⊔ rimGraph P 1).ConnectedComponent = 1 := by
  let U := rimGraph P 0 ⊔ rimGraph P 1
  let z : Fin (2 * r) := ⟨0, by omega⟩
  have reach (k : ℕ) (hk : k < 2 * r) : U.Reachable z ⟨k, hk⟩ := by
    induction k with
    | zero => exact Reachable.rfl
    | succ k ih =>
      let i : Fin (2 * r) := ⟨k, by omega⟩
      let j : Fin (2 * r) := ⟨k + 1, hk⟩
      have edge (a : Fin 2) (e : k % 2 = a.val) : (rimGraph P a).Adj i j := by
        refine (SimpleGraph.fromRel_adj _ _ _).mpr ⟨?_, .inl (.inr ⟨e, ?_⟩)⟩
        · exact fun h => Nat.ne_of_lt (Nat.lt_succ_self k) (congrArg Fin.val h)
        · exact (Nat.mod_eq_of_lt hk).symm
      have link : U.Adj i j := by
        apply (sup_adj _ _ _ _).mpr
        rcases (show k % 2 = 0 ∨ k % 2 = 1 by omega) with h | h
        · exact .inl (edge 0 h)
        · exact .inr (edge 1 h)
      exact (ih i.isLt).trans link.reachable
  have conn : U.Preconnected := fun i j =>
    (reach i.val i.isLt).symm.trans (reach j.val j.isLt)
  let : Nonempty (Fin (2 * r)) := ⟨z⟩
  let : Subsingleton U.ConnectedComponent := conn.subsingleton_connectedComponent
  exact Nat.card_unique (α := U.ConnectedComponent)

/-- The two circuit counts for an arbitrary outside perfect matching
sum to at most one plus the number of matched pairs. -/
theorem rim_component_sum (hr : 0 < r) (inv : Function.Involutive P)
    (free : ∀ x, P x ≠ x) :
    Nat.card (rimGraph P 0).ConnectedComponent +
      Nat.card (rimGraph P 1).ConnectedComponent ≤ r + 1 := by
  let D := SimpleGraph.fromRel (fun x y => P x = y ∧ P y = x)
  have sub (a : Fin 2) : D ≤ rimGraph P a := by
    intro x y h
    obtain ⟨ne, h | h⟩ := (SimpleGraph.fromRel_adj _ _ _).mp h
    · exact (SimpleGraph.fromRel_adj _ _ _).mpr ⟨ne, .inl (.inl h)⟩
    · exact (SimpleGraph.fromRel_adj _ _ _).mpr ⟨ne, .inr (.inl h)⟩
  have pairs := rim_component_double D (fun x =>
    ⟨P x, (SimpleGraph.fromRel_adj _ _ _).mpr ⟨(free x).symm, .inl ⟨rfl, inv x⟩⟩⟩)
  rw [Nat.card_fin] at pairs
  have total := rim_component_union (sub 0) (sub 1)
  rw [rim_joined P hr] at total
  exact total.trans (by omega)


/-- One of the two alternating pairings realizes the local penalty bound. -/
theorem rim_component_choice (hr : 0 < r) (inv : Function.Involutive P)
    (free : ∀ x, P x ≠ x) :
    ∃ a : Fin 2, Nat.card (rimGraph P a).ConnectedComponent ≤ (r + 1) / 2 ∧
      Nat.card (rimGraph P a).ConnectedComponent ≤ 1 + (2 * r - 2) / 4 := by
  have h := rim_component_sum P hr inv free
  by_cases low : Nat.card (rimGraph P 0).ConnectedComponent ≤ (r + 1) / 2
  · exact ⟨0, low, by omega⟩
  · exact ⟨1, by omega, by omega⟩

/-- In particular a positive selection of at most four ends can be joined. -/
theorem rim_small_connected (hr : 0 < r) (small : r ≤ 2) (inv : Function.Involutive P)
    (free : ∀ x, P x ≠ x) : ∃ a : Fin 2, (rimGraph P a).Connected := by
  obtain ⟨a, bound, _⟩ := rim_component_choice P hr inv free
  let F := rimGraph P a
  let := Fintype.ofFinite F.ConnectedComponent
  have one : Nat.card F.ConnectedComponent ≤ 1 := bound.trans (by omega)
  rw [Nat.card_eq_fintype_card] at one
  let : Nonempty (Fin (2 * r)) := ⟨⟨0, by omega⟩⟩
  refine ⟨a, ⟨fun i j => ConnectedComponent.exact ?_⟩⟩
  exact Fintype.card_le_one_iff.mp one _ _

/-- Adaptive accounting for an arbitrary sequence of rim changes.
The outside matching can depend on all earlier choices via the state.
The step hypothesis charges each change with the new local circuits
and credits it with the removal of at least one old circuit. -/
theorem rim_adaptive_penalty {S : Type*} (start : S) (cost : S → ℕ)
    (pairs : ℕ → ℕ) (pos : ∀ i, 0 < pairs i)
    (step : ℕ → S → Fin 2 → S)
    (localCost : ∀ i z, ∃ Q : Fin (2 * pairs i) → Fin (2 * pairs i),
      Function.Involutive Q ∧ (∀ x, Q x ≠ x) ∧
      ∀ a, cost (step i z a) + 1 ≤ cost z + Nat.card (rimGraph Q a).ConnectedComponent) :
    ∃ (z : ℕ → S) (a : ℕ → Fin 2), z 0 = start ∧
      (∀ i, z (i + 1) = step i (z i) (a i)) ∧
      ∀ n, cost (z n) ≤ cost start + ∑ i ∈ Finset.range n, (2 * pairs i - 2) / 4 := by
  have pick (i : ℕ) (s : S) :
      ∃ a, cost (step i s a) ≤ cost s + (2 * pairs i - 2) / 4 := by
    obtain ⟨Q, inv, free, charge⟩ := localCost i s
    obtain ⟨a, _, low⟩ := rim_component_choice Q (pos i) inv free
    exact ⟨a, by have := charge a; omega⟩
  choose take cheap using pick
  let z := Nat.rec (motive := fun _ => S) start (fun i s => step i s (take i s))
  refine ⟨z, fun i => take i (z i), rfl, fun _ => rfl, ?_⟩
  intro n
  induction n with
  | zero => simp [z]
  | succ i ih =>
    rw [Finset.sum_range_succ, ← Nat.add_assoc]
    exact (cheap i (z i)).trans (Nat.add_le_add_right ih _)


/-- The sum bound is attained for every positive number of pairs.
Take the outside matching equal to the first alternating matching. -/
theorem rim_sum_sharp (r : ℕ) (hr : 0 < r) :
    ∃ Q : Fin (2 * r) → Fin (2 * r), Function.Involutive Q ∧
      (∀ x, Q x ≠ x) ∧ Nat.card (rimGraph Q 0).ConnectedComponent = r ∧
      Nat.card (rimGraph Q 1).ConnectedComponent = 1 := by
  let Q (i : Fin (2 * r)) : Fin (2 * r) :=
    ⟨if i.val % 2 = 0 then i.val + 1 else i.val - 1, by split <;> omega⟩
  have inv : Function.Involutive Q := by
    intro i
    apply Fin.ext
    simp only [Q]
    split_ifs <;> omega
  have free (i) : Q i ≠ i := by
    intro e
    have h := congrArg Fin.val e
    simp only [Q] at h
    split_ifs at h <;> omega
  have block (i j : Fin (2 * r))
      (h : (Q i = j ∧ Q j = i) ∨ (i.val % 2 = 0 ∧ j.val = (i.val + 1) % (2 * r))) :
      i.val / 2 = j.val / 2 := by
    rcases h with ⟨rfl, _⟩ | ⟨even, succ⟩
    · simp only [Q]
      split <;> omega
    rw [Nat.mod_eq_of_lt (by omega : i.val + 1 < 2 * r)] at succ
    omega
  have same (i j) (edge : (rimGraph Q 0).Adj i j) : i.val / 2 = j.val / 2 := by
    rcases (SimpleGraph.fromRel_adj _ _ _).mp edge with ⟨_, h | h⟩
    · exact block i j h
    · exact (block j i h).symm
  let rep (i : Fin r) : Fin (2 * r) := ⟨2 * i.val, by omega⟩
  let label := fun i => (rimGraph Q 0).connectedComponentMk (rep i)
  have inj : Function.Injective label := by
    intro i j h
    have path : (rimGraph Q 0).Reachable (rep i) (rep j) := ConnectedComponent.exact h
    have eq := along_edges (fun x => (rep i).val / 2 = x.val / 2)
      (fun u v e hu => hu.trans (same u v e)) path rfl
    simp only [rep] at eq
    omega
  have lower := Nat.card_le_card_of_injective label inj
  rw [Nat.card_fin] at lower
  have sum := rim_component_sum Q hr inv free
  let : Nonempty (Fin (2 * r)) := ⟨⟨0, by omega⟩⟩
  have one : 0 < Nat.card (rimGraph Q 1).ConnectedComponent := Nat.card_pos
  exact ⟨Q, inv, free, by omega, by omega⟩

end Erdos64
